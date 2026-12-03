---
title: 'Idempotency Lab'
kind: 'Payment API race · TLA+ formal verification'
description: 'A zero-dependency payment API that double-charges when retries race, two TLA+ specs that prove the bug and the fix with everystate, and the counterexample trace that pinpoints the interleaving'
image: 'idempotency-race.svg'
tech:
  ['Node.js', 'TLA+', 'everystate', 'node:test', 'node:http']
year: '2026'
role: 'Personal project'
metrics:
  - { value: '5 → 1', label: 'charges per key under 8 concurrent requests' }
  - { value: '7/7', label: 'states checked clean after the fix' }
  - { value: '11', label: 'states in the buggy counterexample' }
  - { value: '0', label: 'npm dependencies' }
---

## The Problem

Payment clients retry. The network drops the response, the client sends the request again, and the server sees two POSTs for the same order. The standard defense is an idempotency key: client sends `Idempotency-Key: order_42`, server promises to charge at most once per key.

The promise breaks in the gap between checking the key and recording it. Most implementations read the record, call the payment provider, then write the record. Three steps, two awaits between them. Two retries landing in that window both read an empty record, both call the provider, and the customer pays twice.

Unit tests rarely catch this. The interleaving needs two requests in flight at the same millisecond, and CI machines are either too slow to hit it or too fast to notice.

I built the smallest API that exhibits the race, proved the race with a model checker, then proved the fix the same way.

## What I Built

One repo, four pieces:

- `src/store.mjs`: the naive handler (check, await, write) and the fixed handler (atomic claim, then await). About 80 lines total, which is the whole bug and the whole fix.
- `src/server.mjs`: a `node:http` server exposing `POST /charges` and `GET /stats`. Zero npm dependencies.
- `test/race.test.mjs`: three `node:test` cases. One asserts the bug exists: 8 concurrent requests, same key, more than one charge. One asserts the fix holds: exactly one charge, every caller gets the same charge id.
- `formal/`: two TLA+ specs, one per handler, each around 35 lines.

```mermaid
flowchart TB
    C["POST /charges<br/>Idempotency-Key: order_42"] --> S["server.mjs<br/>node:http, 0 dependencies"]
    S --> ST{"store.mjs"}
    ST -->|"CHARGE_MODE=naive"| N["check → await PSP → write<br/>the race window"]
    ST -->|"CHARGE_MODE=fixed"| F["atomic claim → await PSP → done<br/>the fix"]
    N --> P["charge counter"]
    F --> P
    T["test/race.test.mjs<br/>3 cases"] -.-> N
    T -.-> F
    M1["formal/NaiveCharge.tla"] -.-> V["everystate<br/>exit 12, invariant violated"]
    M2["formal/FixedCharge.tla"] -.-> W["everystate<br/>exit 0, no error"]
```

![Two request lanes racing between check and write, with the race window marked](/projects/idempotency-race.svg)

## The Race

The naive handler:

```js
const existing = records.get(key)
if (existing) return { status: 200, body: existing }

await delay(5)          // simulated PSP call: the race window

chargeCount += 1
records.set(key, result)
```

An `await` sits between `records.get` and `records.set`. Node runs the event loop single-threaded, but `await` yields, and the other request's `records.get` runs in that yield. Both see nothing, both charge.

```mermaid
sequenceDiagram
    participant A as Request A
    participant S as Store
    participant P as PSP
    A->>S: get(order_42) → empty
    Note over A,P: A awaits PSP
    S-->>B: get(order_42) → empty (B races in)
    B->>P: charge #2
    A->>P: charge #1
    A->>S: set(order_42, ch_1)
    B->>S: set(order_42, ch_2)
    Note over S: one record, two charges
```

## Live Evidence

Eight parallel `curl` requests, one key, against the running server:

```text
# CHARGE_MODE=naive
{"id":"ch_1",...} {"id":"ch_2",...} {"id":"ch_3",...} {"id":"ch_2",...}
{"id":"ch_4",...} {"id":"ch_5",...} {"id":"ch_5",...} {"id":"ch_5",...}
{"mode":"naive","charges":5,"keys":1}
```

Five charges for one key, and callers received four different charge ids. The record kept only the last writer, so `ch_1` through `ch_4` exist at the PSP with nothing pointing at them.

Same eight requests against the fixed handler:

```text
# CHARGE_MODE=fixed
{"id":"ch_1",...} (×8)
{"mode":"fixed","charges":1,"keys":1}
```

One charge, all eight callers holding `ch_1`.

## The Spec

Tests show the bug happens. They cannot prove it happens at every timing, and they cannot rule out a second interleaving that breaks the invariant. The TLA+ model does both. It enumerates every reachable ordering of the handler's steps.

`formal/NaiveCharge.tla` models two requests over five booleans: `p` (record written), `ck1`/`ck2` (each request's check), `ch1`/`ch2` (each request's charge). The charge step only requires that the check happened, never that the record is still empty, because that is what the code does:

```tla
Charge1 ==
  ck1 /\ ~ch1 /\ ch1' = TRUE /\ UNCHANGED <<p, ck1, ck2, ch2>>

NoDoubleCharge == ~(ch1 /\ ch2)
```

`everystate formal/NaiveCharge.tla` explores the model and stops at the first violation:

```text
Error: Invariant NoDoubleCharge is violated.
State 2: <Read1>   ck1 = TRUE
State 3: <Read2>   ck1 = TRUE, ck2 = TRUE
State 4: <Charge1> ch1 = TRUE
State 5: <Charge2> ch1 = TRUE, ch2 = TRUE

14 states generated, 11 distinct states found, 3 states left on queue.
```

Exit code 12, the same code Java TLC uses. The trace is four steps long: both checks pass before either charge. That is the interleaving the curl run hit five times.

`formal/FixedCharge.tla` models the claim protocol instead. The record moves through three states (`none → charging → done`), one step takes the claim, and only the owner of the claim can reach `Charge`:

```tla
Claim1 ==
  st = 0 /\ st' = 1 /\ owner' = 1 /\ UNCHANGED <<ch1, ch2>>

Charge1 ==
  st = 1 /\ owner = 1 /\ ~ch1 /\ ch1' = TRUE /\ UNCHANGED <<st, owner, ch2>>
```

```text
$ everystate formal/FixedCharge.tla
Model checking completed. No error has been found.
7 states generated, 7 distinct states found, 0 states left on queue.
```

All 7 reachable states satisfy `NoDoubleCharge`. The fix holds for every ordering the model allows, not just the timing we happened to hit in testing.

## The Fix

In the handler, the check and the record write become one synchronous step that runs before any `await`:

```js
let claimed = false
if (!records.has(key)) {
  records.set(key, { state: 'charging' }) // no await before this line
  claimed = true
}

if (!claimed) {
  // wait for the claim holder's result, return it unchanged
  ...
}
```

```mermaid
stateDiagram-v2
    [*] --> none: no record yet
    none --> charging: request claims key in one sync step
    charging --> done: claim owner finishes PSP charge
    done --> [*]: later requests read ch_1
    charging --> charging: losing request polls until done
```

Node's single thread makes the `has`/`set` pair atomic as long as nothing yields between them. The loser request waits on the record and returns the winner's charge id, so all eight callers see `ch_1`. Against a real database the same move is a unique constraint on the key or a conditional `INSERT ... ON CONFLICT DO NOTHING`. The database claims the key, and the application waits for the result.

## Results

| Check | Naive | Fixed |
|---|---|---|
| 8 concurrent requests, live server | 5 charges | 1 charge |
| `node:test` suite (3 cases) | bug reproduced | 1 charge, 1 shared id |
| everystate, `NoDoubleCharge` | violated, exit 12 | holds, exit 0 |
| Reachable states explored | 11 distinct | 7 distinct |

Total model size: two specs of 35 lines each, checked in under a second, no Java install.

## Limits

The model covers two requests and one key against an in-memory store. It skips crashes between the charge and the record write, which need a different invariant: reconciliation instead of deduplication. It also skips the database-backed version, where the atomic step moves from JavaScript into SQL. The specs assume the PSP call eventually returns. A timeout that leaves the record stuck in `charging` needs a takeover rule the fixed model does not have.

## Run It

```sh
git clone <local repo>/idempotency-lab && cd idempotency-lab
npm test
npm run verify:naive   # expect exit 12
npm run verify:fixed   # expect exit 0
CHARGE_MODE=naive npm start
```

Requires Node 20+ and `npx everystate` (or a global install of [everystate](https://github.com/mattzcarey/everystate)).
