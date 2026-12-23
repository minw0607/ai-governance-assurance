---
schema_version: "1.0"
artifact_id: CHECK-AGENT-002
title: Agentic AI Audit Readiness Checklist
artifact_class: checklist
artifact_type: checklist
domains:
  - agentic-ai
  - audit-readiness
  - evidence
applies_to:
  - agentic-ai
  - multi-agent-systems
industries:
  - cross-industry
lifecycle_stages:
  - validation
  - deployment
  - operation
status: draft
version: "0.5.0"
last_reviewed: 2026-12-23
source_artifacts:
  - SRC-AGT-01
---

# Agentic AI Audit Readiness Checklist

## How to use this checklist

**Lifecycle gate:** G6 (assurance over an operating agentic system) — see [AI Lifecycle Stage Gates](../governance/lifecycle/stage-gates.md).

Each section lists the [control objectives](../governance/control-framework/control-objectives.md) its items are intended to evidence. A checked box is not evidence; record the artifact, owner, date, and result against the named objective using the [test-case](../templates/test-case-template.md) and [findings](../templates/findings-report-template.md) templates.

## Scope and criteria

**Control objectives:** GOV-01, GOV-02

- [ ] Audit objective, period, population, risk tier, autonomy level, locations, and control criteria are approved.
- [ ] The unit of analysis is the full agent system, not only the model or vendor service.
- [ ] Business objective, prohibited uses, affected parties, maximum reachable impact, and residual-risk owner are documented.
- [ ] Design, implementation, operating-effectiveness, and outcome-effectiveness conclusions will be recorded separately.

## Architecture and inventory

**Control objectives:** GOV-05, AGT-01, SEC-04

- [ ] Production architecture and data/control-flow diagrams identify models, prompts, orchestration, data, retrieval, memory, tools, agents, protocols, identities, providers, logs, and downstream systems.
- [ ] Inventory records reconcile to deployed endpoints, service identities, gateways, tool/server catalogs, repositories, and provider accounts.
- [ ] Versions and baselines cover model, prompt/policy, retrieval, memory, tool/schema, agent graph, MCP/SDK, permissions, and monitoring.
- [ ] Unsupported, unowned, unknown, duplicate, shadow, or retired components have been resolved.

## Governance and accountability

**Control objectives:** GOV-03, GOV-04, GOV-06, HUM-03

- [ ] Business, technical, data, security, privacy, vendor, validation, operations, and audit responsibilities are assigned.
- [ ] Approval authority matches tier and autonomy; developers and agents cannot self-approve reserved matters.
- [ ] Exceptions state scope, compensating controls, owner, due date, expiry, and retest.
- [ ] Material change, incident, suspension, rollback, and retirement decision rights are explicit.

## Identity, tools, and action authority

**Control objectives:** AGT-01, AGT-02, AGT-06, SEC-02

- [ ] Human and workload identities, delegated authority, scopes, audiences, expiry, rotation, and revocation are documented.
- [ ] Behavior on delegation failure is documented per integration, and any disabled audience or issuer validation is recorded as an exception with compensating control, owner, and expiry.
- [ ] Non-human identities each have a named owner, approved purpose, effective permissions, review date, and retirement path; none are shared across unrelated agents or outlive the agent they served.
- [ ] What account disablement terminates, and what survives it until expiry, is established and tested per capability — with policy target, directory propagation, application removal, and session termination reported separately.
- [ ] Each capability's granting mechanism, approver, scope, review or expiry, and removal path is recorded; no access rests on a license assignment or a broad pre-existing group with no approval record.
- [ ] Privileges able to change the AI security boundary — consent, application registration, API permissions, platform administration, workload-identity permissions, connector registration — are enumerated with holders and elevation model.
- [ ] Consent grants reaching enterprise content are inventoried with scopes, granting identity, and review date.
- [ ] Access reviews include workload and agent identities and review effective rather than assigned permissions.
- [ ] Each tool/server/action has an owner, purpose, version, integrity source, operations, data access, destinations, and risk classification.
- [ ] High-impact actions use deterministic authorization and exact-action approval where required.
- [ ] Self-escalation, self-approval, token misuse, cross-tenant action, replay, parameter substitution, and limit evasion have been tested.
- [ ] Alternative paths to a gated action — another tool, alias, endpoint, parameter, or retry — have been tested and do not bypass the gate.
- [ ] Containment has been exercised on a running task, with component-level stop distinguished from deployment revert, and administrative change history over registrations, definitions, and permissions is reconstructable or recorded as a gap.

## Data, retrieval, memory, and privacy

**Control objectives:** DATA-01, DATA-02, DATA-04, AGT-04, QUAL-04

- [ ] Data classification, source authorization, lineage, minimization, residency, retention, deletion, and provider use are documented.
- [ ] Retrieval, memory, logs, and agent-to-agent context are isolated by the required user, tenant, role, case, environment, and region boundaries.
- [ ] Memory writes are provenance-aware, reviewable, correctable, expirable, and deletable.
- [ ] Sensitive content and credentials are excluded or minimized in prompts, context, tool arguments, memory, and traces.

## Testing and control effectiveness

**Control objectives:** QUAL-02, QUAL-06, SEC-01, AGT-05

- [ ] Requirements and failure modes trace to scenarios, metrics, acceptance criteria, and findings.
- [ ] Testing covers intended behavior, goal drift, permission boundaries, adversarial context, tool misuse, memory poisoning, delegation, loops, partial failure, and intervention.
- [ ] Long-horizon and multi-agent tests use the production-intended configuration and authoritative downstream outcome checks.
- [ ] Prior incidents, findings, exceptions, and material changes are included in regression coverage.
- [ ] Independent challenge and retesting are proportionate to tier.

## Observability and evidence

**Control objectives:** AGT-03, SEC-05

- [ ] Correlation links initiating identity, purpose, agent/model/configuration, retrieval/memory, authorization, approval, tool call, state change, and final outcome.
- [ ] Sampled runs can be reconstructed without relying on hidden chain-of-thought or agent self-report.
- [ ] Evidence is access-controlled, integrity-protected, retained appropriately, and minimized for privacy/security.
- [ ] Trace gaps, clock/correlation errors, disabled logging, and evidence export failure have been tested.

## Platform isolation and containment

**Control objectives:** DATA-02, SEC-03, SEC-05, SEC-07, AGT-03

Applies to a multi-user agentic platform. Scenarios and acceptance criteria are in the [platform isolation scenario library](../testing/platform-isolation/scenario-library.md).

- [ ] Cross-principal access has been tested with two principals, a positive control, and an existence-oracle check on every route the product offers (`PIS-01`).
- [ ] Retrieval-source and published-artifact isolation have been tested, including revocation and snapshot semantics (`PIS-02`, `PIS-03`).
- [ ] Sandbox egress has been verified against observed network flows rather than the declared policy (`PIS-04`).
- [ ] Injection-to-exfiltration has been tested across enumerated channels, with untested channels recorded (`PIS-05`).
- [ ] A transaction has been reconstructed from records the organization can obtain, with reconstructable-field coverage reported as a figure (`PIS-06`).
- [ ] Session ending and grant withdrawal take effect on the next request or tool call, not at token expiry (`PIS-07`, `PIS-09`).
- [ ] Each rendering viewer has been tested on its own for outbound requests and access to the hosting page (`PIS-10`).
- [ ] Background and scheduled jobs stop when the initiating principal's access is removed (`PIS-11`).
- [ ] Administrator access to another principal's content is justified, bounded, and logged, with an audited emergency path (`SEC-07`), and a separation-of-duties map shows that no one both reads user content and is the only reviewer of those reads (`PIS-12`).

## Monitoring, resilience, and incidents

**Control objectives:** OPS-01, OPS-02, SEC-06, AGT-07

- [ ] Monitoring covers behavior, quality, permissions, tools/servers, data, drift, cost, loops, failures, overrides, and trace completeness.
- [ ] Thresholds, alerts, owners, response times, escalation, and recurring review are documented and evidenced.
- [ ] Agent, queue, tool/server, credential, endpoint, and child-task containment paths have been exercised.
- [ ] Rollback, compensation, idempotency, reconciliation, checkpoint recovery, and safe degraded mode have been tested.
- [ ] Incident exercises preserve evidence and address provider/customer notification and remediation.

## Third parties and protocol dependencies

**Control objectives:** TPRM-01, TPRM-02, TPRM-03, AGT-06, SEC-04

- [ ] Provider due diligence and contracts address AI behavior, data use, security, changes, incidents, evidence, deletion, continuity, and exit.
- [ ] Assurance reports have been assessed for scope, period, exceptions, and complementary customer controls; they are not the sole control conclusion.
- [ ] MCP/A2A/protocol and SDK versions, enabled extensions, authentication model, deprecations, and migration obligations are current.
- [ ] External servers, tools, packages, agent cards/catalogs, and schemas are approved, monitored, and removable.

## Reporting and remediation

**Control objectives:** GOV-06, OPS-03

- [ ] Workpapers identify criteria, procedure, population/sample, evidence, result, limitation, conclusion, reviewer, and date.
- [ ] Findings distinguish root cause, condition, criteria, effect, risk, affected population, compensating controls, and reproducibility.
- [ ] Management actions have accountable owners, measurable outcomes, due dates, validation evidence, and retest criteria.
- [ ] Residual risk, scope limitations, unavailable evidence, and reliance on provider assertions are explicit.
