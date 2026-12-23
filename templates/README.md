---
schema_version: "1.0"
artifact_id: TMPL-CAT-000
title: Templates Catalog
artifact_class: template
artifact_type: catalog
domains:
  - evidence
  - recordkeeping
applies_to:
  - generative-ai
  - agentic-ai
industries:
  - cross-industry
status: draft
version: "0.2.0"
last_reviewed: 2026-09-05
---
# Templates

Templates answer: **How should the decision, test, or evidence be documented?**

- [Risk Assessment](risk-assessment-template.md)
- [Test Plan](test-plan-template.md)
- [Test Case](test-case-template.md)
- [Findings Report](findings-report-template.md)
- [Vendor Questionnaire Response](vendor-questionnaire-template.md)
- [Monitoring Plan](monitoring-plan-template.md)
- [Agentic AI Audit Workpaper](agentic-ai-audit-workpaper-template.md)

### Platform test session kit

Used together for a hands-on or over-the-shoulder session against a multi-user agentic platform; see [platform isolation testing](../testing/platform-isolation/testing-guide.md).

- [Platform Test Procedure](platform-test-procedure-template.md) — client-facing session procedure with set-up block and step tables
- [Facilitator Rundown](facilitator-rundown-template.md) — internal agenda, how-to-read, stop rules, and log walkthrough checklist
- [Log Evidence Request](log-evidence-request-template.md) — availability first, owners, scope rule, and provenance block
- [Test Evidence Log](test-evidence-log-template.md) — observed results, three time fields, tool inventory, and validity
- [Observation Log](observation-log-template.md) — the register behind the findings report and deck, with category-derived status
- [Readiness Close-Out Kit](readiness-close-out-kit.md) — deck outline, roadmap, close-out message, and reporting a finding about a role the reader holds

Replace bracketed instructions and remove sections that are not applicable with a documented rationale.

## Illustrative examples

- [Illustrative Platform Session Procedure](examples/fictional-platform-session-procedure.md) — a wholly fictional procedure for an invented platform, with an illustrative results log showing an invalid test, an `open_unused` channel, and a provenance reconciliation.
- [Illustrative Platform Architecture and Workflows](examples/fictional-platform-architecture.md) — the same invented platform's architecture labelled by control point, three workflow diagrams, and a control-point coverage table.
- [Illustrative Readiness Summary](examples/fictional-readiness-summary.md) — launch-readiness categories, a before-launch finding, launch conditions, a roadmap, and a results log with a late-recorder re-run and console-only evidence.
- [Microsoft 365 Copilot Audit Assessment Report](examples/m365-copilot-audit-assessment-report.md) — a synthetic example showing how the governance framework, control objectives, testing scenarios, and findings template can be combined in a product-oriented report. It is not client work and is not sponsored, endorsed, or approved by Microsoft or any other organization.
