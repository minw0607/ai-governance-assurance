---
schema_version: "1.0"
artifact_id: TMPL-PLAT-006
title: Readiness Close-Out Kit
artifact_class: template
artifact_type: template
domains:
  - platform-security
  - reporting
  - readiness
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

# Readiness Close-Out Kit

## Purpose

How to close out a launch-readiness assessment: the deck that presents it, the roadmap that follows from it, the message that sends it, and how to report a finding about a role the reader holds. It works from the [observation log](observation-log-template.md) and the [findings report](findings-report-template.md), and uses the [launch-readiness categories](../assessments/readiness-assessment/launch-readiness-categories.md) throughout.

## 1. Readiness deck outline

| # | Slide | What it carries |
|---|---|---|
| 1 | Cover | Title, date, and three chips: N before launch, M launch conditions, K improvements |
| 2 | Executive summary | What was tested, what is holding, what needs action; a one-line overall recommendation; a footnote with every category count |
| 3 | How readiness is rated | The six categories, what the owner does for each, the four sorting questions, and the count in each category |
| 4 | Control-point map | The ten [control points](../testing/platform-isolation/testing-guide.md#control-point-model), each coloured by its most urgent category |
| 5 | Testing scope | Tests by tier, each with a one-line result and its category; sessions run with the owner's team and sessions run independently |
| 6 | Divider | Testing results summary |
| 7 | Results at a glance | A theme × category matrix, with totals |
| 8+ | One slide per before-launch item | A diagram, what was seen, what was not seen, why before launch, and what closes it |
| next | Launch conditions | A table: ID, finding, why it matters, **why not before launch**, control point, interim measure |
| next | Acknowledged and additional gaps | Gap, what was found, observation IDs, category, and conclusion — with the reason, for launch conditions |
| next | Recommended roadmap | Swimlanes, as in section 2 |
| last | Closing | |

**Writing rules**

- No internal workstream codes, session codes, or test-script step numbers. The reader was not in the room and does not have the numbering.
- Name the owner's organization or platform team, not "the client".
- Roles, not people.
- Every number traces to the observation log, and every observation ID cited exists there with the same category.
- A *draft for discussion* footer on every slide until the deck is final.

## 2. Recommended roadmap

```mermaid
gantt
    title Recommended roadmap (illustrative)
    dateFormat  X
    axisFormat  W%s
    section Before launch
    Show the fix with evidence        :0, 2
    Remove dormant admin accounts     :0, 1
    Name an independent reviewer      :1, 3
    section Launch conditions
    Block outside calls from previews :0, 2
    Interim measures for the rest     :0, 3
    Agree fix dates                   :2, 3
    section Improvements
    Quick tidy-ups                    :0, 1
    Prioritise into a roadmap         :1, 3
    section Verify and decide
    Optional independent check        :1, 3
    Risk acceptances and go/no-go     :2, 3
```

Weeks are relative, not dates. The owner decides what to do and when; independent verification is optional and scoped separately.

## 3. Close-out communication

The cover message that sends the deck and the log:

1. **Thank the team** for the collaboration.
2. **Attachments**, with one line saying that observation IDs in the deck match the log.
3. **A one-line headline**: the core control that held, and the category counts.
4. **Point to the before-launch slides by number, with a one-line label each, rather than explaining them.** A sensitive item — above all one about people's roles — reads better with the slide's framing than compressed into a short message.
5. **Say the results reflect the platform as it stood during testing**, where the owner was fixing in parallel.
6. **Propose a walkthrough date.**

### Illustrative message

> **Wholly fictional.** *Marrowfield Workspace* is the invented platform used throughout this library's examples. The message, figures, and dates are synthetic.

> **Subject:** Marrowfield Workspace — launch-readiness results
>
> Thank you to the Marrowfield platform team for the time and openness over the last three weeks.
>
> Attached are the readiness deck and the observation log. Observation IDs in the deck match the log.
>
> In short: the core isolation between users held in every test of the main routes. Of 61 observations, one is before launch, six are launch conditions, and 27 are improvements; 15 controls held as tested, three items are accepted by design, and nine areas are disclosed as not tested or inconclusive.
>
> The before-launch item is on **slide 8 — search suggestions: side-route ownership check**. The launch conditions are on **slide 9**, each with its interim measure.
>
> The results reflect the platform as it stood during testing; several items were being fixed in parallel, and the log records where a fix is claimed but not yet verified.
>
> Could we walk through the deck on Thursday 4 February? Happy to fit the team's calendar.
>
> — Assessment lead

## 4. Reporting a finding about a role the reader holds

Where the person in an over-concentrated role will read the report:

- **Describe the design, not the person.** The finding is that the system lets one role do several things without a second check, not that someone did something.
- **Say explicitly that no misuse was seen**, if that is true.
- **Credit what they disclosed** and what they are already changing.
- **Use neutral labels.** *"Administrator reads not independently reviewed"*, not *"sole administrator reads everything"*.

Administrative access is tested in [`PIS-12`](../testing/platform-isolation/scenario-library.md), which records the design itself rather than anyone's conduct.

## Related artifacts

- [Launch-Readiness Categories](../assessments/readiness-assessment/launch-readiness-categories.md)
- [Observation Log](observation-log-template.md)
- [Findings Report Template](findings-report-template.md)
- [Platform Isolation and Containment Testing Guide](../testing/platform-isolation/testing-guide.md)
