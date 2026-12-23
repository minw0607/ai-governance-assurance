---
schema_version: "1.0"
artifact_id: TMPL-FIND-001
title: AI Assurance Findings Report Template
artifact_class: template
artifact_type: template
domains:
  - findings
  - remediation
  - assurance-reporting
applies_to:
  - generative-ai
  - agentic-ai
industries:
  - cross-industry
lifecycle_stages:
  - validation
  - operation
status: draft
version: "0.2.1"
last_reviewed: 2026-12-23
---

# AI Assurance Findings Report

## Executive conclusion

[State scope, overall conclusion, material limitations, release recommendation, and residual risk.]

State the overall recommendation in **one sentence tied to the readiness categories** — for example: *"Ready to launch once the N before-launch items are resolved and the M launch conditions have interim measures and agreed fix dates."* A reader who stops here should know what has to happen before launch.

## Scope and methodology

[Identify system versions, workflows, data, methods, sample basis, evaluator, exclusions, and independence.]

## Results summary

| Dimension | Control objective(s) | Coverage | Result | Material observations |
|---|---|---:|---|---|

Name the [control objectives](../governance/control-framework/control-objectives.md) each dimension was tested against so the reader can trace scope to the control framework.

### Readiness summary

| Category | Count | Examples |
|---|---:|---|
| Before launch | | |
| Launch condition | | |
| Improvement | | |
| Held | | |
| Accepted | | |
| Not tested or inconclusive | | |

Categories are defined in [launch-readiness categories](../assessments/readiness-assessment/launch-readiness-categories.md). Report *held* and *accepted* separately even when the text summarises them together.

## Findings

### [Finding ID and title]

- Readiness category: *(see [launch-readiness categories](../assessments/readiness-assessment/launch-readiness-categories.md))*
- Why this category (and why not the next one up):
- What the evidence shows / what we did not see:
- Status: *(derived from the category, never set by hand — see the [observation log](observation-log-template.md#derivation-rules))*
- Control objective(s) not achieved:
- Affected component/use case:
- Condition and demonstrated impact:
- Expected control or criterion:
- Evidence and reproducibility:
- Root cause:
- Recommendation:
- Management response / owner / due date:
- Interim control:
- Closure evidence and retest: *(an owner's fix is "fix claimed, not verified" until there is evidence)*

Where the engagement is **not a launch decision** — for example an examination of a system already in production — record `Severity:` in place of the readiness category, and omit the readiness summary.

## Recommended roadmap

*Recommendation only; the platform owner decides what to do and when. Any independent verification or retest is optional and scoped separately.*

| Lane | Week 1 — quick wins | Week 2 — fixes and interim measures | Week 3 — verify and decide | After launch |
|---|---|---|---|---|
| Before launch | | | | |
| Launch conditions | | | | |
| Improvements | | | | |
| Not tested or inconclusive | | | | |

Weeks are relative, not dates. *Held* and *accepted* items need no lane.

## Limitations

[Describe uncertainty, inaccessible evidence, sample limits, evaluator limits, environment differences, and conclusions that cannot be generalized.]

## Decision and approvals

[Record approve, conditional, restrict, defer, or reject; conditions; expiration; and accountable approvals.]

## Related artifacts

- [Launch-Readiness Categories](../assessments/readiness-assessment/launch-readiness-categories.md)
- [Observation Log](observation-log-template.md) — where every count in this report should trace
- [Readiness Close-Out Kit](readiness-close-out-kit.md)
- [Illustrative Readiness Summary](examples/fictional-readiness-summary.md) — a filled-in example
- [Test Evidence Log](test-evidence-log-template.md)
