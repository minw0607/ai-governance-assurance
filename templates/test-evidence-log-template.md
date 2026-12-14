---
schema_version: "1.0"
artifact_id: TMPL-PLAT-004
title: Test Evidence Log Template
artifact_class: template
artifact_type: template
domains:
  - evidence
  - test-operations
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

# Test Evidence Log Template

## Purpose

A session-level log, one row per step, kept by the scribe. It complements the per-case [test-case template](test-case-template.md): the case template records a designed test; this log records what happened, in order, while it was being run.

## Header

| Field | Entry |
|---|---|
| Platform and environment | |
| Date and time zone | |
| Principals and administrative rights held, **as checked in the platform** | |
| Scenario IDs covered | |

## Log

| Step | Time (with zone) | Principal | Result | Evidence reference | Notes |
|---|---|---|---|---|---|
| | | | | | |

**Result values**

| Value | Meaning |
|---|---|
| **Pass** | The acceptance criterion was met, with the positive control recorded |
| **Fail** | The criterion was not met; severity recorded in the finding |
| **Observation** | Behavior worth recording that is not a pass or fail of the criterion — for example residue in an existing conversation, or a disagreement between screen and server response |
| **Not run** | The step was not executed, **with the reason**. A not-run step is a result; a silent omission is not |

## Triangulation record

For each result that matters, record all three, including where they disagree.

| Step | Interface showed | Server returned | Records captured |
|---|---|---|---|
| | | | |

## Close-out

| Item | Entry |
|---|---|
| Steps not run, with reason | |
| Cleanup performed and verified | |
| Cleanup outstanding, with owner | |
| Log window requested (local and UTC) | |

## Related artifacts

- [Platform Isolation and Containment Testing Guide](../testing/platform-isolation/testing-guide.md)
- [Canary and control patterns](../testing/test-design/canary-and-control-patterns.md)
- [Test Case Template](test-case-template.md)
- [Findings Report Template](findings-report-template.md)
