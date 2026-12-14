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
version: "0.1.0"
last_reviewed: 2026-12-14
---

# Log Evidence Request Template

## Purpose

Reconstruction (`PIS-06`, `SEC-05`, `AGT-03`) can only be assessed against records the organization can actually obtain. Send this request **before** a testing session, not after: retention windows are often shorter than the time needed to approve a retrospective request.

## Principle: metadata, not content

Request the fields that establish *who did what, to which object, with what outcome* — not the content of prompts, files, or outputs. Content requests widen the privacy exposure of the assessment itself and are rarely needed to reconstruct a transaction. Where content is genuinely required, request a hash, a classification, or a length instead, and justify the exception.

## Per-event fields

| Field | Why it is needed | Obtainable? | Source |
|---|---|---|---|
| Timestamp with time zone | Joining records across components | | |
| Effective user — the principal the action ran as | Attribution | | |
| Acting administrator, where a different person acted | Separating delegated from direct action | | |
| Initiating human, where a workload identity performed the call | Attribution when only a service identity is recorded (`AGT-06`) | | |
| Resource identifiers — conversation, file, source, artifact | Establishing what was reached | | |
| Correlation identifier spanning the chain | Joining without timestamp guesswork | | |
| Operation and outcome, **including denials and failures** | A log of successes cannot show a control held | | |
| Model and version that served the request | Behavior attribution | | |
| Tool or action invoked, with scope | Establishing what the agent did | | |
| Authorization decision and its basis | Whether the decision used current restrictions | | |
| Human approval or override, with approver | Establishing oversight | | |
| Source address and access path | Distinguishing channels | | |

## Per-component sources

Record, for each component in the transaction, whether it produces records, whether the organization can obtain them, retention, and delivery method.

| Component | Produces records? | Customer-obtainable? | Retention | Export / SIEM integration | Needs vendor? |
|---|---|---|---|---|---|
| Sign-in and session | | | | | |
| Application / interface | | | | | |
| Agent runtime and orchestration | | | | | |
| Tool or connector gateway | | | | | |
| Sandbox / execution environment | | | | | |
| Model endpoint | | | | | |
| Administrative console | | | | | |
| Network / egress | | | | | |

## Reporting the result

Report **reconstructable-field coverage** as a figure: fields present in obtainable records as a share of fields defined above. A field available only with vendor assistance is recorded as a dependency with a service level, never as coverage.

## Related artifacts

- [Platform isolation scenario library](../testing/platform-isolation/scenario-library.md) — `PIS-06`
- [AI Security Detection Catalog](../governance/ai-security/detection-catalog.md)
- [Over-the-shoulder testing](../testing/operating-model/over-the-shoulder-testing.md)
- [Platform test procedure](platform-test-procedure-template.md)
