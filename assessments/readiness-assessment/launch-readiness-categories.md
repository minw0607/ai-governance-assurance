---
schema_version: "1.0"
artifact_id: ASSESS-READY-003
title: Launch-Readiness Categories
artifact_class: assessment
artifact_type: scoring-guide
domains:
  - platform-security
  - readiness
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

# Launch-Readiness Categories

## Purpose

High, medium, and low severity tell a reader how bad something is, but not what to do about launch. A long list of "high" findings reads as "not ready" even when most items have a compensating control and a quick interim fix. Launch-readiness categories sort findings by the **decision they drive**.

## Where this fits

This is **release readiness**: the launch decision for one system. It is not governance readiness, which is an organization's scored maturity, and it is not assurance readiness, which is whether controls can be evidenced to a third party. See the [readiness model](../README.md) for how the three differ.

The categories feed the decision at [gate G5](../../governance/lifecycle/stage-gates.md). That gate already allows a conditional approval, and the categories line up with its outcomes. *Before launch* items return the system for remediation or for formal risk acceptance. *Launch conditions* are approval with conditions, and each carries an owner, a due date, monitoring, and an expiry, as the gate rules require.

## The six categories

| Category | Meaning | What the platform owner does |
|---|---|---|
| **Before launch** | Exposes client, customer, or compartment data across users or outside the organization; contradicts a control described as in place; or leaves a major unknown | Resolve before go-live with evidence, or formally accept the risk at the right level |
| **Launch condition** | A real gap, but a compensating control held or a quick interim measure exists | Launch once the interim measure is in place and a fix date is agreed |
| **Improvement** | Strengthens governance, monitoring, or user experience; no direct exposure found | Roadmap; no launch dependency |
| **Held** | The control worked as tested | None |
| **Accepted** | Intended behavior, or a known exposure the owner has chosen to accept | None; the acceptance is recorded |
| **Not tested or inconclusive** | An area not tested, a check that could not be completed, or a limit on the evidence | Disclosed as a limitation |

> **Held and Accepted both mean "no action", but they are not the same.** *Held* is evidence that a control works. *Accepted* is a residual exposure that someone signed off. Report them separately, even where a summary combines them, so that a reader never mistakes an accepted exposure for a tested control.

## How to sort

Ask four questions, in order:

1. **Whose data is exposed, and to whom?**
2. **Did a control the owner described as in place fail?**
3. **Did a compensating control hold?**
4. **How easily could it be used?**

The first two decide whether an item can be *before launch* at all. The third separates *before launch* from *launch condition*. The fourth orders items within a category; it does not move an item between categories on its own.

## Decision flow

```mermaid
flowchart TD
    A["Observation"] --> B{"Control worked as tested?"}
    B -- yes --> H["Held"]
    B -- "by design" --> AC["Accepted (recorded)"]
    B -- "could not tell" --> NT["Not tested or inconclusive"]
    B -- no --> C{"Data exposed across users or outside,<br/>or a stated control failed,<br/>or a major unknown?"}
    C -- yes --> D{"Compensating control held<br/>and interim measure available?"}
    D -- no --> BL["Before launch"]
    D -- yes --> LC["Launch condition"]
    C -- no --> E{"Real gap with a<br/>launch-relevant exposure path?"}
    E -- yes --> LC
    E -- no --> IM["Improvement"]
```

## Justify the boundary, not the category

Every *before launch* item states **why before launch**. Every *launch condition* states **why not before launch**: the compensating control relied on, and the interim measure that applies until the fix.

If the compensating control is the model's own judgement — for example, it resisted planted instructions in testing — say so explicitly. A model's refusal is probabilistic and can change with the next model version. Then say **which items would move up together** if that safeguard is not accepted as a control, so the owner sees the size of the dependency rather than discovering it item by item.

## The double-count test

When two findings look related, ask: **would fixing X make Y go away?**

- **Yes:** it is the same capability and the same risk. Fold Y into X, or downgrade Y to the residual detail it adds — for example, a logging gap on the same feature — and say where the risk is counted.
- **No:** these are different controls with different fixes. Keep both, and cross-reference them.

*Example of keeping both.* Take an export feature built outside the standard gateway. It may have three findings: a missing ownership check on its route, a service token broader than the route needs, and no audit record of exports. They share a root cause, but each has its own fix, and fixing one leaves the other two in place.

## What we proved, and what we did not see

Report a finding in two halves, and keep them apart:

- **What the evidence shows.** *"The request for another principal's export returned a success status."*
- **What it does not show.** *"The response body was not captured. The target held no exportable data when the request was made, so no content is known to have left."*

Keep the category on the **control failure**, not on the luck of the moment. A route that answered the wrong principal failed, whether or not there happened to be anything to return; see [precondition timing](../../testing/test-design/canary-and-control-patterns.md#precondition-timing).

Record an owner's claim of a fix as **"fix claimed, not verified"** until there is evidence. That means a code change together with a refused request in the logs, or a retest.

## Status follows the category

Status is **derived from the category, never set by hand**:

| Category | Status |
|---|---|
| Before launch, launch condition, improvement | **Open – owner action** |
| Not tested or inconclusive | **Disclosed** |
| Held, accepted | **Closed** |

A status that disagrees with its category is an error in the record, not a judgement.

## Related artifacts

- [Findings Report Template](../../templates/findings-report-template.md)
- [Observation Log](../../templates/observation-log-template.md) — where each observation's category and status are recorded
- [Readiness Close-Out Kit](../../templates/readiness-close-out-kit.md) — the deck, roadmap, and close-out message
- [Platform Isolation and Containment Testing Guide](../../testing/platform-isolation/testing-guide.md)
- [AI Lifecycle Stage Gates](../../governance/lifecycle/stage-gates.md) — gate G5
- [Assessments catalog and readiness model](../README.md)
