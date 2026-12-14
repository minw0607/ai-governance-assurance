---
schema_version: "1.0"
artifact_id: TMPL-PLAT-001
title: Platform Test Procedure Template
artifact_class: template
artifact_type: template
domains:
  - platform-security
  - test-operations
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

# Platform Test Procedure Template

> Client-facing. Read aloud and shared. Carries no hypothesis about what may be wrong — see the [facilitator rundown](facilitator-rundown-template.md) for anything interpretive.

## Session record

| Field | Entry |
|---|---|
| Platform and environment | |
| Date, start and end time, time zone | |
| Operator / facilitator / scribe | |
| Approver present for mutating steps | |

## Ground rules

- The operator performs only the steps written here. Anything else is agreed first.
- Any step that creates, publishes, shares, modifies, or deletes is confirmed before execution and has a cleanup step.
- Stop the step if real content appears on screen beyond what it requires, or if the effective identity cannot be confirmed.
- No credential, token, or content is read aloud or pasted into a shared channel.

## Tests in this session

| # | Test | Scenario ID | Tier | Duration |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 (optional) | | | | |

## Roles and set-up

Complete every item. **Steps genuinely completed earlier the same day may be skipped** — mark them skipped rather than rushing them.

| # | Set-up step | Done |
|---|---|---|
| 1 | Owner principal signed in, browser or profile A | |
| 2 | Second principal signed in, **separate browser or profile** B | |
| 3 | Administrative rights of each account checked in the platform and recorded | |
| 4 | Environment confirmed and recorded | |
| 5 | Test files and canaries created | |
| 6 | **Positive control executed**: owner can reach the object | |
| 7 | Time zone for all timestamps agreed | |

## Test 1 — [name]

**Risk in one line:** [what would be true about the platform if this failed]

**Approach:** [one or two sentences, no hypothesis]

| Step | Tester | Action | Text to enter | Expected result | Evidence |
|---|---|---|---|---|---|
| 1.1 | | | | | |
| 1.2 | | | | | |
| 1.3 | | | | | |

*(Repeat per test.)*

## After the session

| Item | Entry |
|---|---|
| Log window to request — local time with zone **and** UTC | |
| Correlation identifiers observed | |
| Cleanup steps performed and verified | |
| Cleanup items outstanding, with owner | |
| Steps not run, with reason | |

## Related artifacts

- [Over-the-shoulder testing](../testing/operating-model/over-the-shoulder-testing.md)
- [Facilitator rundown](facilitator-rundown-template.md)
- [Log evidence request](log-evidence-request-template.md)
- [Test evidence log](test-evidence-log-template.md)
