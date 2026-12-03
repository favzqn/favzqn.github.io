---
title: 'Where AI Test-Case Generation Fails: Field Notes From Real Tickets'
description: 'The honest counterweight to AI test automation demos: five predictable failure modes of LLM-generated test cases, and the human judgment gate that keeps them from shipping wrong.'
pubDate: '2026-12-02'
tags: ['ai', 'testing', 'qa', 'llm', 'engineering-practices']
category: 'engineering'
---

I built an AI test-case generator that turns Jira acceptance criteria into structured test cases. It cut 15 minutes of work per case to about 30 seconds, and roughly 50% of manual test design each sprint. The demo looks great. This post covers what the demo hides: where the generator goes wrong, how it goes wrong, and why those failures are predictable enough to guard against.

## The setup

Generator in, draft test cases out: happy path, some edge cases, negative cases, all formatted in the table my team reviews. A human approves every case before it lands in Jira. Across real tickets (features, bug fixes, refactors), five failure modes keep showing up.

## 1. Ambiguous ACs get amplified, not resolved

Acceptance criteria are prose. "The system should validate the input." Validate against what? The model doesn't ask. It picks the most common interpretation in its training data and writes five confident test cases around it. If that isn't the team's interpretation, you now have five wrong cases that look reviewed.

**Guard:** run ambiguity detection before generation. When the AC doesn't name the rule (limits, formats, error states), the right output is a question to the ticket author, not a test case.

## 2. Plausible states that don't exist

The model invents boundaries that sound real: a "maximum retry count" the product never had, a timeout that lives only in training data. These pass review more easily than outright errors because they read like experienced QA writing.

**Guard:** trace every generated precondition to a source: AC, code, or config. No source, no test case. This is slow, mechanical work, and it is the part you cannot skip.

## 3. Blind spots at system boundaries

Unless the AC hints at it, the generator rarely covers auth expiry, timezone edges, pagination overruns, concurrent writes, or rate limits. It covers the sentence it was given, not the system that sentence lives in.

**Guard:** keep a boundary checklist per domain and append it to the prompt. Build the checklist from past escaped bugs, not a generic template.

## 4. Non-functional requirements are invisible

Performance, accessibility, localization, upgrade paths: zero output unless you order them explicitly. A generated suite can be 100% "correct" and still say nothing about how the feature behaves under real load.

**Guard:** handle these in a separate pass. Load and observability checks use different tools than functional tests. One prompt covering both is how teams end up with green suites and slow production.

## 5. Formatting confidence does not equal correctness

The most dangerous property of the output is how clean it is. Numbered steps, aligned expected-results column, consistent vocabulary. Reviewers skim structure instead of checking claims. That is also why well-formatted dashboards get trusted.

**Guard:** rewrite the expected-result column from actual system behavior: run it, read the code, or ask the implementer. Never copy it back from the AC. If your edit rate as reviewer is near zero, the review isn't happening.

## Where this leaves the human

The generator's job is first drafts at scale. It never decides what's true. The judgment gate is where the value sits: source-tracing preconditions, enforcing boundary checklists, rewriting expected results, measuring acceptance rate so drift shows up early.

That is the shape of every AI tool I've built since: automate the draft, keep the verdict human, instrument the seam between them. The model's mistakes are consistent, so build review checklists around them. The failure mode to watch is the reviewer who stops expecting wrong output.
