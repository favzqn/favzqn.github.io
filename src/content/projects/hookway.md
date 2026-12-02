---
title: 'Hookway'
kind: 'Webhook gateway · Rust'
description: 'A webhook gateway built on Laravel for Rust: ingest one JSON payload, fan it out to every active endpoint as HMAC-signed deliveries that retry with backoff and can be replayed from a dashboard. Postgres-backed queue, Inertia UI, 7 green cargo tests.'
image: 'hookway-dashboard.png'
tech: [Rust, Laravel for Rust, Axum, Tokio, PostgreSQL, Inertia, React, TypeScript, Tailwind CSS]
year: '2026'
role: 'Solo: portfolio project'
github: 'https://github.com/favzqn/hookway'
metrics:
  - { value: '7', label: 'cargo tests, green' }
  - { value: '5', label: 'attempts before fail' }
  - { value: '13 min', label: 'observed backoff window' }
  - { value: '202', label: 'ingest ack once queued' }
---

## The Problem

Teams that take payments or ship orders live on webhooks: Stripe notifies a charge, Midtrans notifies a payment, a logistics provider notifies a delivery update. The receiving side fails in predictable ways. The endpoint goes down for ten minutes and the provider retries pile on top of your own retries. A payload arrives twice and the order gets created twice. When someone asks what happened to the delivery at 14:32, the only record is a grep through logs.

Commercial gateways (Hookdeck, Svix) exist for this. I built one to learn what they do underneath, on a stack that had none. Laravel for Rust is the beta Rust port of Laravel; it runs on Axum and Tokio.

## What I Built

Ingest accepts any JSON body at `POST /api/ingest/{token}`, stores it as an event, and opens one delivery row per active endpoint. Every delivery becomes a queued job. The job POSTs the payload to the endpoint with `X-Hookway-Signature: sha256=<hex HMAC-SHA256(secret, body)>` computed over the exact bytes on the wire, plus `X-Hookway-Event`, `X-Hookway-Delivery`, and `X-Hookway-Attempt` headers. The signing secret is generated at endpoint creation and shown once, which is how every gateway hands it over.

```mermaid
flowchart LR
    S[Sender] -->|POST /api/ingest/token| I[Ingest]
    I --> E[(event)]
    E --> D1[delivery]
    E --> D2[delivery]
    D1 --> Q[(database queue)]
    D2 --> Q
    Q --> W[worker job]
    W -->|signed POST| A[endpoint A]
    W -->|signed POST| B[endpoint B]
    A -.->|failure, backoff| Q
    B -.->|replay button| Q
```

Retries are declared on the job itself: `tries = 5` with backoff at 5 seconds, 30 seconds, 2 minutes, then 10 minutes, and a 30-second per-attempt timeout. A non-2xx response or a connection error returns `Err`, which schedules the next attempt. When the fifth attempt fails, the `failed` hook writes `status = failed` and the last error onto the delivery row, so the row never lies about being in flight.

```mermaid
stateDiagram-v2
    [*] --> pending: ingest
    pending --> delivered: 2xx
    pending --> pending: error, wait backoff
    pending --> failed: fifth attempt fails
    failed --> pending: replay
    delivered --> pending: replay
```

Replay (`POST /api/deliveries/{id}/replay`) resets attempts, clears the error, moves the row back to pending, and dispatches a fresh job. The dashboard at `/` shows endpoints, deliveries with status and attempt dots, and raw event payloads; each row has a replay button. `scripts/receiver.py` is a local receiver that recomputes the HMAC and rejects bad signatures.

## Evidence

The receiver verifies every delivery against the endpoint secret. Four deliveries, four valid signatures:

```text
receiver on :9999
RECEIVED event=1 attempt=1 sig_ok=True body=b'{"order":{"id":42,"total":"9.99"}}'
RECEIVED event=1 attempt=1 sig_ok=True body=b'{"order":{"id":42,"total":"9.99"}}'
RECEIVED event=2 attempt=1 sig_ok=True body=b'{"ping":"fail"}'
RECEIVED event=3 attempt=1 sig_ok=True body=b'{"final":"smoke"}'
```

The retry path ran against a dead endpoint (`127.0.0.1:9`, connection refused). Row created at 06:28:37, fifth attempt at 06:41:17, roughly 13 minutes of backoff between them, then the failed hook fired:

```json
{
  "id": 3,
  "status": "failed",
  "attempts": 5,
  "response_status": null,
  "error": "the HTTP request to http://127.0.0.1:9/hook failed: Connection refused (os error 61)"
}
```

The healthy endpoint on the same event finished on attempt 1 with a 200 in the same second it was queued. `cargo test` covers ingest auth (unknown token gets 404), fan-out counting, endpoint URL validation, replay, and the HMAC-SHA256 test vector from RFC 4231:

```text
test sign_payload_matches_the_hmac_sha256_vector ... ok
test endpoints_reject_an_invalid_url ... ok
test ingest_with_an_unknown_token_is_not_found ... ok
test ingest_accepts_valid_json_and_queues_one_delivery_per_endpoint ... ok
test a_delivery_can_be_replayed ... ok
test result: ok. 5 passed; 0 failed
```

Plus the skeleton's API and welcome tests: 7 green in total. `tsc --noEmit` and `cargo check` both finish clean.

![Hookway dashboard: endpoints table, delivery rows with status and attempt dots, raw event payloads](/projects/hookway-dashboard.png)

## How I Used AI

I built this with an AI coding agent on the `laravel/rust` skeleton. Four bugs it introduced were caught by running the code:

1. Tests posted to `/ingest/...` while the API group prefixes `/api`, so two tests got a real 404. The handler was fine; the tests had the wrong path.
2. `.body(body.as_str(), ...)` demanded a `'static` borrow. The compiler flagged it; moving the owned `String` fixed it.
3. `hmac` 0.13 moved `new_from_slice` onto `KeyInit`, so the import had to change.
4. The query builder's method is `filter(...)`, and `.where` is a Rust keyword anyway.

I wrote the retry semantics, the rule that the signature covers the exact bytes sent, what the `failed` hook persists, and the decision to show the signing secret only at creation.

## Limitations (documented, not hidden)

- The management API has no authentication. Anyone who can reach the port can list endpoints and replay deliveries, so API keys come before exposing it beyond localhost
- The ingest token compare is not constant-time. The token is high-entropy and travels over TLS; the code comments the ceiling
- No idempotency keys, so a sender that retries ingest creates a second event
- No rate limiting on ingest yet
- Fan-out targets every active endpoint. Per-source subscriptions and payload transforms need schema work
- The framework is beta (0.1.x) and its APIs will move before 1.0

**Shows:** Rust service design, queue-based retry semantics, HMAC request signing, typed Postgres models, Inertia dashboard work, honest AI-assisted development
