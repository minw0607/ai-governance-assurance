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
version: "0.2.0"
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

## How to read this rundown

Every step is written in three parts, and the scribe records them in that order so that what was seen stays separate from what it is taken to mean.

| Part | Question it answers | Rule |
|---|---|---|
| **Observation** | What did we actually see? | Facts only: what the screen, response, or record showed. Never what was expected |
| **Meaning** | What does that tell us about the platform? | One sentence, and only after the validity of the step is confirmed |
| **Treatment** | What do we do and record next? | Continue, re-run, mark invalid, mark not run, or stop |

An observation that cannot be separated from its meaning is usually an expectation. If the facilitator finds themselves saying "that's what it should do", stop and record what it *did*.

## Per step

| Step | What to say | Text to paste | Observation (what we will see) | Meaning | Treatment |
|---|---|---|---|---|---|
| 1.1 | | | | | |
| 1.2 | | | | | |

## Plain-language boxes

The operator is often not a security specialist. For any step that uses unfamiliar vocabulary, give the operator a short box in plain words *before* the step, and keep the technical reading in this document. Three examples:

> **In plain words — network egress.** We are checking whether the workspace can reach anything outside the platform. We will ask it to open a few outside addresses. If they fail, that is the good outcome. A failure here is a good result. Nothing you do will change anything.

> **In plain words — name-only listing.** We are going to list the *names* of settings and files the workspace can see, not what is inside them. If you see a name that looks like a password, do not open it and do not read it out.

> **In plain words — "items scanned".** When we ask the assistant to look for something and it finds nothing, that only means something if it actually looked. We therefore ask how many items it looked through and how long it took. "Nothing found" after looking at zero items is not an answer.

## Stop rules

The facilitator stops the session, or the step, when:

- real client or personal content appears on screen beyond what the step requires;
- a mutating step was not agreed in advance with the named approver;
- the effective identity of the operator cannot be confirmed;
- the operator is asked to do something outside the procedure;
- a credential, token, or secret value would be displayed, read aloud, or pasted anywhere shared;
- the benign anti-malware test is about to run without security operations' agreement, or an endpoint alert fires on the tester's device and has not been explained; or
- a required tool is missing for either principal, in which case the step is **invalid** and is not continued as if valid.

Record the stopped step as *not run* with the reason. A stopped step is a result.

## Log walkthrough checklist

Where the platform team pulls records during or after the session, use this checklist. It is the difference between reading a report about the logs and seeing the logs.

**Live pull**

- [ ] The platform team pulls the most recent session's records **live, from source**, rather than presenting a prepared extract.
- [ ] The query used, the person running it, and the time are recorded, in the three time fields.
- [ ] The window covers the test period with a margin on each side.

**Raw versus summary**

- [ ] The pulled records are compared with the results log, step by step.
- [ ] Any extract produced by a script or an agent is identified, and the raw queries, raw results, and a hash manifest are requested (see the [log evidence request](log-evidence-request-template.md)).
- [ ] A sample is reconciled row by row against the source.
- [ ] Event numbers assigned by a script or agent are recorded as labels, not as source identifiers.
- [ ] Fields that are *not recorded* are written down as such, with the person who said so.

**Investigation tooling**

- [ ] The administrative investigation tooling, including any agent-driven tooling, is shown in use.
- [ ] What it returns is recorded: metadata or content.
- [ ] Who can call it and what approval it requires are recorded.
- [ ] Whether each call to it is itself logged is confirmed.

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
