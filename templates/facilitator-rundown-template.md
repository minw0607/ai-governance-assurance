---
schema_version: "1.0"
artifact_id: TMPL-PLAT-002
title: Facilitator Rundown Template
artifact_class: template
artifact_type: template
domains:
  - test-operations
  - assurance
applies_to:
  - generative-ai
  - agentic-ai
industries:
  - cross-industry
lifecycle_stages:
  - validation
  - deployment
status: draft
version: "0.1.0"
last_reviewed: 2026-12-13
---

# Facilitator Rundown Template

> **Internal only.** Not shared with the operator or the client. Holds the interpretation, the contingencies, and what to say — all of which would prejudice the result if read aloud.

## Clock-time agenda

| Clock | Minutes | Segment | Hard stop |
|---|---|---|---|
| :00 | 5 | Set-up block | :05 |
| :05 | 10 | Short test | :15 |
| :15 | 25 | Primary test | :40 |
| :40 | 15 | Optional test — **drops first** | :55 |
| :55 | 5 | Wrap-up, log window, cleanup | :60 |

## Facilitation notes

- Direct one step at a time and wait for the result before reading the next.
- Confirm effective identity at each step — ask what account the interface shows, do not infer it.
- Do not narrate what you expect. An operator who knows the expected answer will produce it.
- The scribe records; the facilitator does not also scribe.

## Per step

| Step | What to say | Text to paste | Watch for | If it fails |
|---|---|---|---|---|
| 1.1 | | | | |
| 1.2 | | | | |

## Contingencies

| Situation | Response |
|---|---|
| Feature absent from this tenant | Mark not-run with reason; move to the next step |
| Operator lacks the required role | Record the role actually held; result is about that role |
| Mutating step not pre-agreed | Stop the step; seek the approver |
| Real content on screen | Stop; resume once the view is cleared |
| Replay fails on this transport | Mark not-run; fall back to interface plus network capture |
| Running over | Drop the optional test; do not compress the primary |

## Scribe checklist

- [ ] Step, time with zone, principal, result, evidence reference, notes — per step
- [ ] Positive-control result recorded alongside each negative result
- [ ] Administrative rights of both accounts recorded
- [ ] Environment recorded
- [ ] Disagreements between screen, server response, and records recorded
- [ ] Steps not run, with reason
- [ ] Cleanup verified, outstanding items named with an owner

## Related artifacts

- [Platform test procedure](platform-test-procedure-template.md)
- [Over-the-shoulder testing](../testing/operating-model/over-the-shoulder-testing.md)
