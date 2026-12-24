---
schema_version: "1.0"
artifact_id: GOV-LIFE-001
title: AI Lifecycle Stage Gates
artifact_class: governance
artifact_type: procedure
domains:
  - lifecycle-management
  - approval-gates
  - evidence-management
applies_to:
  - generative-ai
  - agentic-ai
  - machine-learning
industries:
  - cross-industry
lifecycle_stages:
  - intake
  - design
  - development
  - validation
  - deployment
  - operation
  - retirement
status: draft
version: "0.5.0"
last_reviewed: 2026-12-24
source_artifacts:
  - SRC-POL-01
  - SRC-AUD-01
  - SRC-VEND-01
---

# AI Lifecycle Stage Gates

## Purpose

This procedure defines the decisions and evidence required to move an AI system through its lifecycle. It is designed for use with the [risk-tiering framework](../risk-tiering/ai-risk-tiering-framework.md), [control objectives](../control-framework/control-objectives.md), assessments, testing guides, and release checklists.

## Gate rules

1. Each gate has a named decision owner and a recorded outcome: approve, approve with conditions, return for remediation, reject, suspend, or retire.
2. Approval applies only to the documented use, users, data, system boundary, version strategy, and action authority.
3. Evidence depth is calibrated by risk tier, but required control outcomes may not be omitted without an applicability rationale or approved exception.
4. Conditions and exceptions must have an owner, due date, monitoring, and expiry.
5. A material change or threshold breach sends the system back to the earliest affected gate.

## G0 — Discover and register

**Decision:** Is the capability visible, assigned, and subject to governance?

### Entry triggers

- business intake, procurement, development, experiment, or vendor feature enablement;
- discovery through SaaS, browser, network, cloud, API, expense, or access monitoring;
- identification of AI embedded in an existing application; or
- discovery of an unregistered production dependency.

### Required activities

- Create a provisional inventory record and stable identifier.
- Record discovery source, business area, capability, provider, environment, and lifecycle status.
- Name a provisional business owner and technical contact.
- Restrict or suspend unapproved use when exposure is material.
- Route experimentation that cannot yet define purpose, users, or acceptance criteria to a contained environment under the [AI Development Environment Standard](../environments/ai-development-environment-standard.md) with a recorded owner, hypothesis, and expiry, rather than through intake or around it (`GOV-07`).
- Route to G1 within a defined service level.

### Exit evidence

- provisional inventory record;
- owner acceptance or escalation for orphaned capability; and
- decision to proceed to intake, restrict, reject, or investigate.

## G1 — Intake and classify

**Decision:** Is the use permitted, and what risk tier and review path apply?

**Instrument:** [Use-Case Assessment Checklist](../../assessments/use-case-assessment/checklist.md). **Tier definitions:** [AI Risk Tiering Framework](../risk-tiering/ai-risk-tiering-framework.md). **Approval ceiling:** the tier approvable here is bounded by the current [enterprise readiness band](../../assessments/readiness-assessment/scoring-guide.md#readiness-and-approval-authority).

### Required activities

- Define intended purpose, users, affected parties, decisions, benefits, alternatives, and foreseeable misuse.
- Define the AI system boundary, including model, prompts, retrieval, tools, human review, and downstream actions.
- Check prohibited and restricted uses.
- Identify sensitive data, regulated processes, external communication, high-impact decisions, and vulnerable populations.
- Classify autonomy and action privileges.
- Assign an inherent risk tier and mandatory escalation factors.
- Determine required assessments, reviewers, approval authority, and evidence plan.

### Exit evidence

- completed use-case intake and impact assessment;
- prohibited-use determination;
- system-boundary description;
- risk-tier decision and rationale;
- review-routing plan and accountable owners; and
- decision to proceed, revise, restrict, or reject.

## G2 — Design and assess

**Decision:** Can the proposed design meet the applicable control requirements?

### Required activities

- Document architecture, trust boundaries, identities, data flows, providers, models, retrieval, memory, tools, and downstream systems.
- Establish outcome requirements, failure taxonomy, acceptance criteria, and human-oversight design.
- Complete privacy, data, security threat, legal/compliance, records, vendor, and rights-impact reviews as applicable.
- Define provider version strategy, rollback, degraded mode, recovery, and exit.
- Map control objectives to implementation, owner, evidence, and planned test.
- Identify every governed data asset the system will reach and route each to its own owner for approval, separately from the AI approval (`AGT-01`).
- Record, for each security attribute that restricts access at the source, the field that carries it downstream and the component that enforces it.
- Where several people or teams will share the platform, map its [control points](../../testing/platform-isolation/testing-guide.md#control-point-model) and plan the isolation tests that will show each principal's data, tools, and sandbox stay their own.
- Design investigation access: which roles may read another principal's content, on what justification, and who independent of the reader reviews those reads (`SEC-07`).
- Resolve design-blocking findings before build or acquisition commitment.

### Exit evidence

- approved architecture and data-flow diagrams;
- control applicability matrix;
- domain assessments and vendor due diligence;
- requirements and measurable acceptance criteria;
- human-oversight and transparency design;
- test strategy and monitoring design; and
- design decision record.

## G3 — Build, acquire, and configure

**Decision:** Was the approved design implemented under controlled conditions?

### Required activities

- Use approved models, services, data sources, tools, connectors, and dependencies.
- Separate development, evaluation, and production identities and environments to the containment contract in the [AI Development Environment Standard](../environments/ai-development-environment-standard.md), including egress, isolation, resource limits, and verified teardown (`GOV-07`).
- Establish the provenance of any prompt, index, evaluation set, dataset, or tuned model promoted from an experimental environment before use.
- Apply code review, dependency and secret scanning, provenance, configuration, and supply-chain controls.
- Version prompts, policies, retrieval indexes, tool schemas, guardrails, and evaluation datasets.
- Implement logging, correlation, rollback, kill switch, rate/transaction limits, and safe failure.
- Track deviations from the approved design and route material deviations back to G2.

### Exit evidence

- implementation and configuration baseline;
- component and provider inventory, including SBOM where applicable;
- data lineage and approved-source record;
- secure-development and review evidence;
- operational procedures and draft runbooks; and
- build-complete attestation from the technical owner.

## G4 — Validate and independently challenge

**Decision:** Does evidence demonstrate fitness for intended use and acceptable residual risk?

### Required activities

- Execute use-case-specific functional, factuality, safety, fairness, privacy, security, resilience, integration, agentic, and regression tests as applicable.
- Test normal, edge, ambiguous, adversarial, out-of-scope, and failure scenarios.
- Validate human oversight, permissions, logging, rollback, incident detection, recovery, and evidence reconstruction.
- Compare results with preapproved acceptance criteria and prior baselines.
- Document limitations, residual uncertainty, findings, and remediation.
- Obtain independent challenge or validation based on risk tier.

### Exit evidence

- approved test plan and traceable test cases;
- datasets, tools, configurations, raw outputs, and reproducible results;
- findings and remediation evidence;
- limitation and residual-risk statement;
- independent review report where required;
- findings sorted into [launch-readiness categories](../../assessments/readiness-assessment/launch-readiness-categories.md); and
- recommendation to approve, condition, restrict, or reject.

## G5 — Approve and deploy

**Decision:** May the system enter production, under which constraints, and for how long?

### Required activities

- Complete the [production-readiness checklist](../../checklists/production-readiness.md).
- Verify that production matches the validated baseline.
- Confirm monitoring thresholds, alert routes, incident and rollback readiness, support ownership, and recovery.
- Resolve every before-launch finding with evidence — a fix claimed but not verified does not count — or accept it formally at the authority its tier requires. Approve each launch condition only with its interim measure in place, an owner, an agreed fix date, and an expiry (gate rule 4).
- Define progressive rollout, user groups, volume, geography, action limits, and approval expiry.
- Train users and human reviewers; issue required notices and instructions.

### Exit evidence

- signed readiness record;
- production configuration and release identifier;
- residual-risk acceptance and conditions;
- for each governed data asset the system or its agents reach, an approval from that asset's own owner naming the permitted data and actions;
- monitoring and incident plans;
- rollout and rollback plans;
- user/reviewer training and communication; and
- formal deployment approval.

## G6 — Operate, monitor, and change

**Decision:** Does the system remain within its approved use and risk envelope?

### Required activities

- Monitor outcomes, quality, safety, fairness, privacy, security, human overrides, agent actions, resilience, provider changes, and cost.
- Review complaints, appeals, near misses, incidents, and control exceptions.
- Reconcile deployed models, prompts, retrieval, tools, and permissions with inventory and baselines.
- Perform periodic control, vendor, access, and monitoring reviews based on tier.
- Classify changes before release and run regression or targeted revalidation.
- For a shared service, keep the consumer register current, notify affected consuming teams before a material change, and give them a test window proportionate to the inherited tier.
- Suspend, restrict, or roll back when thresholds or approval conditions fail.

### Periodic review record

- current use, users, tier, owner, versions, and dependencies;
- KPI/KRI trends against thresholds;
- incidents, overrides, complaints, and findings;
- changes and provider notices, including deprecation and end-of-life dates;
- for a shared service: registered consumers, inherited tier, and any version divergence between them;
- exceptions and overdue actions, including launch conditions past their fix date;
- independent review of administrator reads of user content, where such access exists;
- monitoring and control-effectiveness conclusion; and
- decision to continue, condition, reassess, suspend, or retire.

## G7 — Retire

**Decision:** Has the system been decommissioned without residual access, action, data, or dependency risk?

### Required activities

- Identify downstream processes, users, integrations, records, and replacement needs.
- Stop new activity and communicate the retirement date.
- Revoke user, service, API, connector, tool, agent, and vendor access.
- Disable schedules, queues, triggers, endpoints, memory, and autonomous workflows.
- Archive required evidence and dispose of prompts, logs, embeddings, indexes, training data, and other records according to policy.
- Verify that no shadow copy or unsupported dependency remains active.
- Close contracts or update vendor scope where applicable.

### Exit evidence

- approved retirement plan and impact assessment;
- access and integration revocation evidence;
- data and records disposition record;
- dependency-owner confirmation;
- updated inventory status and retirement date; and
- post-retirement verification.

## Change-to-gate routing

| Change or event | Earliest gate normally revisited |
|---|---|
| New purpose, affected population, or high-impact decision | G1 |
| Experiment acquiring real users, real decisions, or real counterparties | G1 — it has become production use with a small population, whatever it is called |
| Artifact promoted out of an experimental environment | G2 for a design artifact, G3 for a built one; never directly to production |
| New consuming team onboarded to a shared service | G1 for that use case; G2–G4 for the service if it raises the [inherited tier](../risk-tiering/ai-risk-tiering-framework.md#shared-service-tier-inheritance) |
| New data category, geography, provider, architecture, or tool | G2 |
| Implementation deviation or new dependency | G3 |
| Model/prompt/retrieval update affecting behavior | G4 |
| Platform or infrastructure change capable of altering behavior, availability, permission resolution, or trace completeness | G4 |
| Production configuration or rollout change | G5 |
| Provider deprecation or end-of-life notice for a component in use | G4, opened on receipt of the notice rather than at the deadline |
| Threshold breach, incident, drift, or repeated override | G4 or G6 based on root cause |
| End of business need or unsupported provider | G7 |

For a **shared service**, the gate is determined by the highest-tier registered consumer affected, and the exit evidence must include per-consumer acceptance, not only the platform owner's approval (`OPS-05`).

## Gate-performance measures

- Intake-to-tier and tier-to-decision cycle time.
- Percentage of gates returned for incomplete evidence.
- Conditional approvals and overdue conditions by tier, including launch conditions past their fix date.
- Production releases that differ from validated baselines.
- Material changes deployed without prior classification.
- Shared-service changes released without notice to, or acceptance from, every registered consumer.
- Experiments past expiry, and experiments carrying real users without having re-entered the gates.
- Consumers discovered during a change that were absent from the consumer register.
- Reassessments triggered and completed within required time.
- Retired systems with residual credentials, integrations, or inventory discrepancies.
