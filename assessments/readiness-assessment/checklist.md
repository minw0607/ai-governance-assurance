---
schema_version: "1.0"
artifact_id: ASSESS-READY-001
title: AI Governance Readiness Assessment
artifact_class: assessment
artifact_type: checklist
domains:
  - governance-readiness
  - model-risk
  - operational-readiness
applies_to:
  - generative-ai
  - agentic-ai
industries:
  - financial-services
  - cross-industry
lifecycle_stages:
  - intake
  - operation
status: draft
version: "0.2.0"
last_reviewed: 2026-12-23
source_artifacts:
  - SRC-MRM-01
---

# AI Governance Readiness Assessment

Rate each scored item using the [scoring guide](scoring-guide.md) and retain evidence. Inventory questions provide context but do not receive maturity scores. Each section contributes to one weighted category; the scoring guide gives the [mapping](scoring-guide.md#checklist-sections-and-categories).

This is **governance readiness** — the organization's maturity — not the readiness of one system to launch; see the [readiness model](../README.md). Control objectives: `GOV-03`, `GOV-04`, `GOV-05`.

## A. Inventory and scope

- How many AI systems and use cases are documented, and how many are internal, vendor-provided, embedded, experimental, or retired?
- [ ] Inventory includes models, prompts, agents, retrieval, tools, owners, versions, data, risk tier, and lifecycle status.
- [ ] Embedded AI features and shadow-AI discovery are included.
- [ ] Non-human identities used by AI systems — agents, service accounts, connectors — are inventoried with an owner (`SEC-02`).

## B. Use and autonomy

- Where is AI used and which processes or decisions depend on it?
- [ ] Autonomous or semi-autonomous actions are identified and bounded.
- [ ] Human oversight is defined based on impact and reversibility.
- [ ] Kill-switch and emergency-override mechanisms exist for agentic systems.
- [ ] Agent and workload identities are scoped to least privilege and can be revoked quickly (`SEC-02`).

## C. Risk classification

- [ ] A common risk taxonomy and tiering method includes data, impact, autonomy, exposure, reversibility, and external obligations.
- [ ] Tier decisions are linked to minimum approval, testing, and monitoring requirements — see [minimum assurance by tier](../../governance/risk-tiering/ai-risk-tiering-framework.md#minimum-assurance-by-tier) and the [readiness ceiling](scoring-guide.md#readiness-and-approval-authority) that band applies to them.
- [ ] A shared AI service takes the highest tier among its consumers and keeps a consumer register ([shared-service tier inheritance](../../governance/risk-tiering/ai-risk-tiering-framework.md#shared-service-tier-inheritance)).

## D. Data, privacy, and intellectual property

- [ ] Regulated, sensitive, confidential, and licensed data use is identified.
- [ ] Provider training/reuse, retention, and deletion terms are controlled.
- [ ] Leakage prevention, data minimization, permission boundaries, and privacy rights are tested.

## E. Performance and validation

- [ ] Use-case-specific quality, factuality, safety, robustness, and task-success measures exist.
- [ ] Edge cases, ambiguity, adversarial input, and unanswerable cases are tested.
- [ ] Validation or independent challenge is proportionate to risk.

## F. Hallucination, fairness, and harm

- [ ] Grounding, citation, uncertainty, and human-review controls address unsupported output.
- [ ] Fairness and harmful-impact evaluation is performed where people or protected interests may be affected.
- [ ] Findings are linked to remediation, release decisions, and monitoring.

## G. Explainability and auditability

- [ ] The organization can reconstruct material inputs, model/provider version, retrieved sources, tool calls, approvals, and outputs.
- [ ] Records are understandable to reviewers and retained according to applicable requirements.
- [ ] AI-specific misuse — prompt injection, data exfiltration through outputs or tools — is detectable, and an incident playbook can contain one model, agent, tool, or connector without shutting down unrelated services (`SEC-05`, `OPS-02`).

## H. Third-party and vendor governance

- [ ] Vendor assessment covers changes, data use, security, quality, incidents, dependencies, and exit.
- [ ] Contracts address material AI risks and provide necessary evidence and cooperation.
- [ ] Models, packages, plugins, and connectors come from approved sources and are tracked by version (`SEC-04`).

## I. Governance and accountability

- [ ] A designated executive owner, governance forum, and risk appetite exist.
- [ ] First-line ownership, second-line challenge, and independent assurance responsibilities are clear.
- [ ] Prohibited uses, exceptions, and escalation paths are formally defined.
- [ ] Experimentation and prototyping happen in contained environments, with synthetic or approved data (`GOV-07`).

## J. AI used within assurance functions

- [ ] When AI assists risk, compliance, validation, or audit, outputs receive effective human challenge.
- [ ] Assurance teams retain accountability and can reproduce their conclusions without relying on opaque AI assertions.

## Related artifacts

- [Readiness Scoring Guide](scoring-guide.md)
- [Assessments catalog and readiness model](../README.md)
- [Use-Case Assessment](../use-case-assessment/checklist.md) — the per-system intake this assessment constrains
- [AI security overlay](../../governance/ai-security/README.md)
- [Control Objectives](../../governance/control-framework/control-objectives.md)
