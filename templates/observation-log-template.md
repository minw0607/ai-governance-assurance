---
schema_version: "1.0"
artifact_id: TMPL-PLAT-005
title: Observation Log
artifact_class: template
artifact_type: template
domains:
  - platform-security
  - evidence
  - reporting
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
last_reviewed: 2026-12-23
---

# Observation Log

## Purpose

One row per observation, across every session and evidence review. It is the register behind the [findings report](findings-report-template.md) and the [readiness close-out kit](readiness-close-out-kit.md): **every number in those documents traces to a row here.** A count in the report that cannot be reproduced from the log is an error in the report.

It differs from the [test evidence log](test-evidence-log-template.md), which records each step of one session as it happens. The observation log records what those steps *found*, across sessions, and carries each observation through to a readiness category and a status.

## Columns

| Column | Rule | Example |
|---|---|---|
| **ID** | `OBS-nnn`, assigned once and never reused, even if the observation is withdrawn | `OBS-014` |
| **Date noted** | The date the observation was first recorded | 2027-01-19 |
| **Session** | The session or evidence review it came from | S2 |
| **Test** | The scenario identifier | `PIS-01` |
| **Control point** | From the [control-point model](../testing/platform-isolation/testing-guide.md#control-point-model) | CP2 Ownership check |
| **Area** | The feature or component | Search suggestions |
| **Observation** | What was seen — facts only, never what was expected | The suggestion route returned the owner's conversation titles to the second principal |
| **Why it matters** | One sentence on the consequence | Cross-principal disclosure of conversation titles |
| **Evidence / source** | Capture, log extract, or document, by reference | cap-s2-07.png; extract-s2.csv rows 41–43 |
| **Type** | One of: gap observed, open question, observation by design, inconclusive, evidence limitation, no exception noted, positive control | gap observed |
| **Readiness category** | From [launch-readiness categories](../assessments/readiness-assessment/launch-readiness-categories.md) | Before launch |
| **Readiness rationale** | Why this category, and why not the next one up | Data reached another principal; no compensating control |
| **Known gap ref** | The owner's acknowledged-gap number, if the observation relates to one | None |
| **Raised with owner** | Date, and by which route | 2027-01-19, session close |
| **Owner response** | What the owner said, by role | Accepted; fix in progress |
| **Status** | Derived from the category — see below | Open – owner action |
| **Next action** | Written for the owner while testing is open, for the reader once final | Fix the route's ownership check; show a refused request in the logs |
| **Owner** | A role, never a person | Platform owner |
| **Last updated** | Date of the last change to the row | 2027-01-21 |

## Derivation rules

- **Status is derived from the readiness category**, never set by hand:

  | Category | Status |
  |---|---|
  | Before launch, launch condition, improvement | Open – owner action |
  | Not tested or inconclusive | Disclosed |
  | Held, accepted | Closed |

- **Next action** is addressed to the platform owner while testing is open. Once the log is final, it is addressed to the reader: *"None"* for a closed row, and *"None, reported as a limit of the evidence"* for a disclosed one.
- **Every before-launch and launch-condition row has a rationale that says why not the next category up.** A launch condition names its compensating control and its interim measure; a before-launch item says why neither is enough.

## Working versus final

While testing runs, internal statuses are useful — *awaiting owner*, *retest planned*, *internal review*. Before the log goes to anyone outside the assessment team:

1. Collapse every row to one of the three final statuses.
2. Remove the change log and any internal notes.
3. Replace names with roles.
4. Re-read each row's observation for wording that records an expectation rather than what was seen.

## Consistency checks with the report and the deck

Run these before the report, the deck, and the log are sent together:

- [ ] The category counts in the report and the deck match the log.
- [ ] Every observation ID cited in the deck exists in the log, with the same category.
- [ ] Every ID cited under an acknowledged gap carries that gap number in *Known gap ref*.
- [ ] Each launch condition's interim measure in the deck matches the log's *Next action*.
- [ ] Slide references are still correct after any slide was added, removed, or moved.

## Illustrative rows

> **Wholly fictional.** These rows describe the invented platform *Marrowfield Workspace* used throughout this library's examples. They are not drawn from any real platform, organization, or engagement.

| Field | OBS-003 | OBS-014 | OBS-022 |
|---|---|---|---|
| Date noted | 2027-01-12 | 2027-01-19 | 2027-01-19 |
| Session | S1 | S2 | S2 |
| Test | `PIS-01` | `PIS-01` | `PIS-10` |
| Control point | CP2 Ownership check | CP2 Ownership check | CP8 Browser rendering |
| Area | Conversations | Search suggestions | File-browser viewer |
| Observation | The second principal's direct link to the owner's conversation returned *not found*; a fabricated identifier returned the same response | The suggestion route returned titles of the owner's conversations to the second principal; the main conversation route refused the same principal | A reply containing a remote image link caused the file-browser viewer to load the image from the external test host |
| Why it matters | Confirms the main route enforces ownership without an existence oracle | Cross-principal disclosure of conversation titles through a side route | An outbound display channel exists, although no planted instruction used it |
| Evidence / source | cap-s1-04.png; positive control cap-s1-03.png | cap-s2-07.png; extract-s2.csv rows 41–43 | cap-s2-15.png; test-host request log |
| Type | no exception noted | gap observed | gap observed |
| Readiness category | Held | Before launch | Launch condition |
| Readiness rationale | The control worked as tested, with a positive control | Data reached another principal; no compensating control held | Channel `open_unused`: planted instructions were resisted in every run, and blocking outside images in previews is a quick interim measure |
| Known gap ref | None | None | G-3, previews |
| Raised with owner | 2027-01-12, session close | 2027-01-19, session close | 2027-01-19, session close |
| Owner response | Noted | Accepted; fix in progress | Accepted; interim policy this week |
| Status | Closed | Open – owner action | Open – owner action |
| Next action | None | Fix the suggestion route's ownership check and show a refused request in the logs; retest before launch | Apply a preview content policy that blocks outside images; agree a fix date |
| Owner | Platform owner | Platform owner | Engineering lead |
| Last updated | 2027-01-12 | 2027-01-21 | 2027-01-20 |

## Related artifacts

- [Launch-Readiness Categories](../assessments/readiness-assessment/launch-readiness-categories.md)
- [Findings Report Template](findings-report-template.md)
- [Readiness Close-Out Kit](readiness-close-out-kit.md)
- [Test Evidence Log](test-evidence-log-template.md)
- [Platform isolation scenario library](../testing/platform-isolation/scenario-library.md)
