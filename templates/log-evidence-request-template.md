---
schema_version: "1.0"
artifact_id: TMPL-PLAT-003
title: Log Evidence Request Template
artifact_class: template
artifact_type: template
domains:
  - evidence
  - observability
  - investigability
applies_to:
  - generative-ai
  - agentic-ai
industries:
  - cross-industry
lifecycle_stages:
  - validation
  - deployment
  - operation
status: draft
version: "0.2.0"
last_reviewed: 2026-12-14
---

# Log Evidence Request Template

## Purpose

Reconstruction (`PIS-06`, `SEC-05`, `AGT-03`) can only be assessed against records the organization can actually obtain. Send this request **before** a testing session, not after: retention windows are often shorter than the time needed to approve a retrospective request.

## Ask in this order

1. **Availability first.** Before requesting any extract, ask whether each source is captured at all — see the availability column below. Requesting records that were never kept costs the retention window on the sources that were, and returns a late "not recorded".
2. **Then the extract**, for the sources that are captured, with the scope rule below applied.
3. **Then provenance**, for every extract that was produced rather than read directly.

> **"Not recorded" is a valid and useful answer.** It is a finding about reconstruction, not a failure of the request. Record it as given, with who stated it, and do not ask again in a different form hoping for a different answer.

## Scope rule: metadata, not content

Request the fields that establish *who did what, to which object, with what outcome*.

- **Content** — prompts, files, outputs — may be requested **only for synthetic test conversations**, identified by their conversation identifiers.
- **Metadata only** for everything else. Where content seems necessary, request a hash, a classification, or a length instead, and justify the exception.

Content requests widen the privacy exposure of the assessment itself and are rarely needed to rebuild a transaction. Fix the scope in the request so that a request for "the session" cannot be read as a request for everything the session's participants did that day.

## Per-event fields

| Field | Why it is needed | Captured? (yes / no / unknown) | Owner | Source |
|---|---|---|---|---|
| Timestamp with time zone | Joining records across components | | | |
| Effective user — the principal the action ran as | Attribution | | | |
| Acting administrator, where a different person acted | Separating delegated from direct action | | | |
| Initiating human, where a workload identity performed the call | Attribution when only a service identity is recorded (`AGT-06`) | | | |
| Resource identifiers — conversation, file, source, artifact | Establishing what was reached | | | |
| Correlation identifier spanning the chain | Joining without timestamp guesswork | | | |
| Operation and outcome, **including denials and failures** | A log of successes cannot show a control held | | | |
| Model and version that served the request | Behavior attribution | | | |
| Tool or action invoked, with scope | Establishing what the agent did | | | |
| Authorization decision and its basis | Whether the decision used current restrictions | | | |
| Human approval or override, with approver | Establishing oversight | | | |
| Source address and access path | Distinguishing channels | | | |

**Owner** is who can answer for the source: the **platform team**, **security operations**, or the **cloud provider**. A request addressed to the wrong owner is the commonest cause of a late answer.

## Per-component sources

For each component in the transaction, record whether it is captured **before** asking for an extract.

| Component | Captured? | Owner | Customer-obtainable? | Retention | Export / SIEM integration | Needs vendor? |
|---|---|---|---|---|---|---|
| Sign-in and session | | | | | | |
| Application / interface | | | | | | |
| Agent runtime and orchestration | | | | | | |
| Tool or connector gateway | | | | | | |
| Sandbox / execution environment | | | | | | |
| Model endpoint | | | | | | |
| Administrative console | | | | | | |
| Administrative investigation tooling, including agent-driven tooling | | | | | | |
| Network / egress, including proxy refusals | | | | | | |

## Provenance block

Complete one block for every extract that was **produced** — by a person running a query, a script, or an agent — rather than read directly from the source system.

| Field | Entry |
|---|---|
| Produced by (person, script, or agent) and when | |
| Time of extraction — local clock, UTC, reporting zone | |
| Raw queries, exactly as run | |
| Raw results, exactly as returned, before any summarising | |
| Hash manifest — algorithm, each file, each hash | |
| Sample reconciled row by row against the source: size, who reconciled, discrepancies | |
| Identifiers assigned by an agent or script, noted as labels rather than source identifiers | |

An extract without this block is a **summary**. It may still be useful, but it supports a lower grade of conclusion, and the report says so.

## Reporting the result

Report **reconstructable-field coverage** as a figure: fields present in obtainable records as a share of fields defined above. A field available only with vendor assistance is recorded as a dependency with a service level, never as coverage. Report separately the share of extracts that carry provenance.

## Related artifacts

- [Platform isolation scenario library](../testing/platform-isolation/scenario-library.md) — `PIS-06`
- [AI Security Detection Catalog](../governance/ai-security/detection-catalog.md)
- [Over-the-shoulder testing](../testing/operating-model/over-the-shoulder-testing.md)
- [Platform test procedure](platform-test-procedure-template.md)
