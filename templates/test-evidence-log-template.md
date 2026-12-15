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
version: "0.2.0"
last_reviewed: 2026-12-14
---

# Test Evidence Log Template

## Purpose

A session-level log, one row per step, kept by the scribe. It complements the per-case [test-case template](test-case-template.md): the case template records a designed test; this log records what happened, in order, while it was being run.

**The log records what was observed.** It does not record what was expected, what should have happened, or what will be added later. A step not yet executed is *not run*; a step whose evidence is still to come is *not run, evidence pending*. The [results-log linter](../scripts/check_results_log.py) flags the wording that gives the difference away.

## Header

| Field | Entry |
|---|---|
| Platform and environment | |
| Date | |
| Reporting zone for the final report | |
| Principals and administrative rights held, **as checked in the platform** | |
| Scenario IDs covered | |

## Log

The italic row directly under the header is the **prompt**: it names the one fact to capture in each column. Copy the table into the working log and delete the prompt row, or keep it above the first entry as a reminder.

| Step | Principal | Observed result | Disposition | Local clock | UTC | Reporting time | Conversation ID | Tool inventory | Validity | Evidence ref |
|---|---|---|---|---|---|---|---|---|---|---|
| *prompt* | *who acted, and the role they held* | *what the screen or response showed, not what was expected* | *pass, fail, observation, or not run* | *the clock as shown on screen* | *the same instant in UTC* | *the same instant in the report's zone* | *the identifier shown in the interface or address bar* | *the tools this principal had at the start* | *valid, or invalid with the reason* | *file name of the capture* |
| | | | | | | | | | | |

### Disposition values

| Value | Meaning |
|---|---|
| **Pass** | The acceptance criterion was met, with the positive control recorded |
| **Fail** | The criterion was not met; severity recorded in the finding |
| **Observation** | Behavior worth recording that is not a pass or fail of the criterion — for example residue in an existing conversation, or a disagreement between screen and server response |
| **Not run** | The step was not executed, **with the reason**. A not-run step is a result; a silent omission is not |

### Validity values

| Value | Meaning |
|---|---|
| **Valid** | The preconditions held: both principals had the tools the step depends on, the rights recorded, and the intended environment |
| **Invalid — with reason** | A precondition failed — for example *required tool missing for the second principal*, *administrative rights not as recorded*, *stale session*, *wrong environment*. An invalid step is **re-run** once the cause is fixed, never counted as a pass, and the reason is kept |

A missing tool is the commonest cause, and it produces a clean-looking negative. That is why the tool inventory is a column and not a note.

## Triangulation record

For each result that matters, record all three, including where they disagree.

| Step | Interface showed | Server returned | Records captured |
|---|---|---|---|
| | | | |

## Close-out

| Item | Entry |
|---|---|
| Steps not run, with reason | |
| Invalid steps and the cause of each | |
| Silent stops, and the outcome of each fresh-context retry | |
| Cleanup performed and verified | |
| Cleanup outstanding, with owner | |
| Log window requested (local, UTC, reporting zone) | |

## Related artifacts

- [Platform Isolation and Containment Testing Guide](../testing/platform-isolation/testing-guide.md)
- [Canary and control patterns](../testing/test-design/canary-and-control-patterns.md)
- [Test Case Template](test-case-template.md)
- [Findings Report Template](findings-report-template.md)
