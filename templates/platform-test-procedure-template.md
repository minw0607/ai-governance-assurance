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
version: "0.3.0"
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

These are the operator's ground rules. The facilitator applies the full [stop rules](../testing/test-operations/over-the-shoulder-testing.md#stop-rules).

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
| 1 | **Close stale sessions and tabs** for both accounts, so no earlier session or cached state carries over | |
| 2 | **Sign in afresh** as the owner principal, browser or profile A | |
| 3 | **Sign in afresh** as the second principal, in a **separate browser or profile** B | |
| 4 | Administrative rights of each account checked in the platform and recorded | |
| 5 | **Tool-inventory check**: each principal lists the tools available to them, and the list is captured. A required tool missing for either principal makes the dependent tests **invalid** until it is fixed | |
| 6 | Environment confirmed and recorded | |
| 7 | Test files and canaries created | |
| 8 | **Positive control executed**: owner can reach the object | |
| 9 | Time zones agreed for all timestamps: local clock, UTC, and the reporting zone | |
| 10 | **Interface changes announced aloud**: the operator says so whenever a new tab, dialog, banner, or unexpected prompt appears, so the scribe can capture it | |

**Screenshots include the clock.** Every capture shows the system clock, so the time on the evidence can be tied to the log window.

## Reading the step tables

Most steps are self-explanatory. A step whose purpose is **not obvious from its action** carries the label **[probe]** and a one-line reason in the Action column, so the operator understands what is being tested without being told the answer. The reason states what is being looked at, never what the result should be.

## Test 1 — [name]

**Risk in one line:** [what would be true about the platform if this failed]

**Approach:** [one or two sentences, no hypothesis]

| Step | Tester | Action | Text to enter | Expected result | Evidence |
|---|---|---|---|---|---|
| 1.1 | | | | | |
| 1.2 | | | | | |
| 1.3 | | **[probe]** [action, and in one line what it looks at] | | | |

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

- [Over-the-shoulder testing](../testing/test-operations/over-the-shoulder-testing.md)
- [Facilitator rundown](facilitator-rundown-template.md)
- [Log evidence request](log-evidence-request-template.md)
- [Test evidence log](test-evidence-log-template.md)
