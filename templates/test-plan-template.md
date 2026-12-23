---
schema_version: "1.0"
artifact_id: TMPL-TEST-001
title: AI Test Plan Template
artifact_class: template
artifact_type: template
domains:
  - test-planning
  - assurance
applies_to:
  - generative-ai
  - rag
  - agentic-ai
industries:
  - cross-industry
lifecycle_stages:
  - validation
status: draft
version: "0.2.0"
last_reviewed: 2026-12-23
---

# AI Test Plan

## Record

- Plan ID and version:
- System/use case and risk tier:
- Test owner, independent reviewer, and approver:
- Environment and scheduled dates:
- Model/provider, prompt, retrieval, tool, application, and evaluator versions:

## Objective and decision

[State the release or risk decision this evidence will support.]

## Scope

[Define included components, workflows, users, data, integrations, and explicit exclusions with rationale.]

## Risks and coverage

| Risk/failure mode | Control objective(s) | Test dimension | Case groups | Severity | Acceptance criterion |
|---|---|---|---|---|---|

## Test data and ground truth

[Describe provenance, authorization, representativeness, versioning, contamination controls, sensitive-data handling, and reviewer approval.]

## Execution and evaluation

[Describe case formats, automation/manual steps, configurations, trace capture, evaluator calibration, sampling basis, repeat runs, and variance handling.]

## Finding and stop rules

[Define severity, immediate-stop conditions, triage, reproduction, remediation, retest, and residual-risk acceptance. For a live session, use the library's [stop rules](../testing/test-operations/over-the-shoulder-testing.md#stop-rules). Where the plan supports a launch decision, sort findings into [launch-readiness categories](../assessments/readiness-assessment/launch-readiness-categories.md) rather than severity alone.]

## Deliverables

[List raw logs, results, findings, dashboard, approval, and regression cases.]

## Related artifacts

- [Enterprise GenAI Testing Framework](../testing/testing-framework/enterprise-genai-testing.md)
- [Use-Case-Driven Test Design](../testing/test-design/use-case-driven-test-design.md)
- [Testing catalog and scenario libraries](../testing/README.md)
- [Test Case Template](test-case-template.md)
