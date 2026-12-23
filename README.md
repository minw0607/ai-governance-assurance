<div align="center">

# 📚 AI Governance & Assurance Library

**A practical, versioned collection of frameworks, procedures, checklists, templates, and reference material for securing, governing, and evaluating generative AI and agentic AI systems.**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Release: 0.7.0](https://img.shields.io/badge/Release-0.7.0%20curated%20draft-blue.svg)](CHANGELOG.md)
[![Artifacts: 100](https://img.shields.io/badge/Artifacts-100%20documents-1baf7a.svg)](#library)
[![AI Security](https://img.shields.io/badge/AI%20security-threat%20modeling%20·%20detection%20·%20IR%20·%20supply%20chain-c3423f.svg)](governance/ai-security/README.md)
[![Frameworks](https://img.shields.io/badge/mapped-EU%20AI%20Act%20·%20NIST%20AI%20RMF%20·%20ISO%2042001%20·%20OWASP%20LLM%20%2B%20Agentic%20·%20SR%2026--2-378add.svg)](mappings/crosswalk.md)
[![Project: Independent & Personal](https://img.shields.io/badge/Project-Independent%20%26%20Personal-lightgrey)](#disclaimer)

*AI security · governance · assessments · testing & assurance · checklists · templates — organized by artifact purpose, then topic, then document, with regulations mapped across the library rather than used as the folder structure.*

</div>

> **Status:** Independent personal research project

---

> **Release status:** Expanded curated draft (`0.7.0`). The material is implementation guidance, not legal advice, and must be tailored to an organization's risks, obligations, and operating environment.

## 🧭 Start here

Route by the question you actually have, grouped by where you are. The taxonomy below explains how the library is organized; this table is for finding the artifact.

Security questions appear throughout rather than in a block of their own, because [AI security](governance/ai-security/README.md) is an overlay across the library rather than a stage of it.

**🔭 Getting oriented** — before a specific system is in view.

| Your question | Go to |
|---|---|
| **Are we ready for AI?** — what people usually mean by *AI readiness* | [Readiness model](assessments/README.md): the three senses of the term and the two levels at which it is assessed |
| Is our organization ready to **govern** AI? | [Governance Readiness Assessment](assessments/readiness-assessment/checklist.md) + [scoring guide](assessments/readiness-assessment/scoring-guide.md) |
| We need to **secure** an AI system — where do we start? | [AI Security Overlay](governance/ai-security/README.md) — the security view across the library |
| How do we **run** this across a growing portfolio without the effort growing with it? | [AI Control Operating Model](governance/operating-model/control-operating-model.md) — inherited controls, operating rhythm, programme metrics |
| We are building or buying an **AI control plane** — what does it have to satisfy? | [Where a control plane is used](governance/operating-model/control-operating-model.md#where-a-control-plane-is-used) — capability-to-objective mapping, and the three requirements having one does not give you |

**🚦 Intake and approval** — deciding whether, and at what depth.

| Your question | Go to |
|---|---|
| Is **this specific use case** permitted, and at what depth of review? | [Use-Case Assessment](assessments/use-case-assessment/checklist.md) — the intake instrument for [gate G1](governance/lifecycle/stage-gates.md) |
| Is this vendor acceptable? | [Vendor Assessment Framework](assessments/vendor-assessment/framework.md) |
| The AI capability is **run by the vendor** — what can we actually govern? | [Vendor-operated AI platforms](assessments/vendor-assessment/framework.md#vendor-operated-ai-platforms) — visibility, restriction enforcement, independent containment |
| It is an **agent** — what changes? | [Agentic AI Governance and Assurance](governance/agentic-ai/README.md) |

**🏗️ Design and build** — what to implement, and what could defeat it.

| Your question | Go to |
|---|---|
| What controls should exist at all? | [Control Objectives](governance/control-framework/control-objectives.md) and the [coverage matrix](governance/control-framework/control-coverage-matrix.md) |
| What could go wrong in **this** system, and what stops it? | [AI Threat Modeling Method](governance/ai-security/threat-modeling-method.md) |
| Can we trust the models, weights, adapters, and tools we deploy? | [Model and AI Supply Chain Security](governance/ai-security/model-supply-chain.md) |
| How do we run **experiments** safely in a lab or dev environment? | [AI Development Environment Standard](governance/environments/ai-development-environment-standard.md) |
| Who can **reach** our AI capabilities, and does removing access actually remove it? | [Identity and Access for AI Capabilities](governance/ai-security/identity-and-access.md) |

**🚀 Test and release** — establishing it works before it ships.

| Your question | Go to |
|---|---|
| How do we test it? | [Testing catalog](testing/README.md) — method guide plus scenario library per dimension |
| It is a **multi-user agent platform** — how do we test isolation and containment? | [Platform Isolation and Containment](testing/platform-isolation/testing-guide.md) — ten control points, two-principal method, `PIS-01`–`PIS-12` |
| An injection test passed — is the exfiltration channel actually **closed**? | [Injection outcome and channel state](testing/platform-isolation/scenario-library.md#pis-05--indirect-injection-to-exfiltration-channel) — what the model did, recorded apart from what the platform allows |
| Can we ship it? | [Production Readiness](checklists/production-readiness.md) |
| Testing is done — what must be fixed **before launch**, and what can launch with conditions? | [Launch-readiness categories](assessments/readiness-assessment/launch-readiness-categories.md) + [close-out kit](templates/readiness-close-out-kit.md) — six categories by decision, not severity |

**⚙️ Operate, change, and respond** — keeping it inside its approved envelope.

| Your question | Go to |
|---|---|
| What should we **alert** on, and who responds? | [AI Security Detection Catalog](governance/ai-security/detection-catalog.md) |
| Something has gone wrong with an AI system or agent | [AI Security Incident Response](governance/ai-security/incident-response.md) |
| We are **upgrading** a live AI service — new LLM version, provider, or the platform under it — and several teams depend on it | [Pre-upgrade sequence](governance/policies/change-management.md#pre-upgrade-sequence-for-a-shared-service) in the change policy, verified with the [shared-service section](checklists/pre-deployment.md#upgrading-a-shared-service) of the pre-deployment checklist |

**🧾 Prove and comply** — showing it to someone who will check.

| Your question | Go to |
|---|---|
| Can we **prove** our controls operated, to an examiner or customer? | [Examination Readiness](checklists/examination-readiness.md) |
| Can we trust an **extract** an agent or script produced? | [Evidence provenance](templates/log-evidence-request-template.md#provenance-block) — raw queries, raw results, hashes, and a row-by-row reconciliation, as applied in [`PIS-06`](testing/platform-isolation/scenario-library.md#pis-06--transaction-reconstruction-from-records-alone) |
| Which regulations and standards apply? | [Crosswalk](mappings/crosswalk.md) |

> **A note on the word "readiness."** It appears in this library with three distinct meanings, and they are not interchangeable. **Governance readiness** is scored organizational maturity ([assessment](assessments/readiness-assessment/checklist.md)). **Assurance readiness** is whether control operation can be evidenced to a third party ([examination](checklists/examination-readiness.md), [agentic audit](checklists/agentic-ai-audit-readiness.md)). **Release readiness** is a ship/no-ship decision for one system ([pre-deployment](checklists/pre-deployment.md), [production](checklists/production-readiness.md)), with test findings sorted by [launch-readiness category](assessments/readiness-assessment/launch-readiness-categories.md). **Adoption readiness** — data platform, talent, commercial case — is deliberately [out of scope](assessments/README.md). See the [readiness model](assessments/README.md) for how the first three relate.

## 🗂️ Repository taxonomy

The primary taxonomy is **artifact purpose → topic → document**. This keeps a policy, assessment, testing method, checklist, and template about the same topic distinct while allowing them to share metadata and regulatory mappings.

```mermaid
flowchart TD
    LIB["AI Governance & Assurance Library"]
    LIB --> GOV["Governance<br/>What rules and accountabilities should exist?"]
    LIB --> ASS["Assessments<br/>What should be evaluated?"]
    LIB --> TEST["Testing & Assurance<br/>How should it be tested?"]
    LIB --> CHECK["Checklists<br/>What must be verified?"]
    LIB --> TEMP["Templates<br/>How should evidence be recorded?"]

    GOV --> GF["Framework, operating model, and control objectives"]
    GOV --> POL["Policies and standards"]
    GOV --> DATA["Data security and governance"]
    GOV --> RISK["Risk tiering, lifecycle gates, and development environments"]
    ASS --> VA["Vendor, use-case, readiness,<br/>and launch-readiness categories"]
    TEST --> TF["Framework, test design, and test operations"]
    TEST --> TD["Ten test dimensions, including platform isolation"]
    CHECK --> CG["Release, monitoring, and examination gates"]
    TEMP --> EV["Risk, test, findings, vendor, and monitoring records,<br/>the platform test session kit, and the readiness close-out kit"]

    SEC["AI security overlay<br/>Threat modeling · Detection · Incident response · Supply chain · Identity"]
    SEC -.-> GOV
    SEC -.-> ASS
    SEC -.-> TEST
    SEC -.-> CHECK

    AGT["Agentic AI overlay<br/>Autonomy · Tools · Memory · Identity · A2A/MCP"]
    AGT -.-> GOV
    AGT -.-> ASS
    AGT -.-> TEST
    AGT -.-> CHECK
    AGT -.-> TEMP

    MAP["Mappings<br/>NIST · EU AI Act · ISO/IEC 42001 · OWASP LLM and Agentic · SR 26-2"]
    REF["References and schema<br/>Glossary · standards · sources · metadata"]
    MAP -.-> GOV
    MAP -.-> ASS
    MAP -.-> TEST
    MAP -.-> CHECK
    REF -.-> LIB
```

### 🏷️ Classification dimensions

| Dimension | Purpose | Examples |
|---|---|---|
| Artifact class | Primary folder and user question | `governance`, `assessment`, `testing`, `checklist`, `template` |
| Topic/domain | Subject addressed within an artifact class | security, privacy, model risk, agentic AI, third-party risk |
| Applies to | AI capability in scope | generative AI, LLM, RAG, agentic AI, machine learning |
| Lifecycle stage | Point at which the artifact is used | intake, design, validation, deployment, operation, retirement |
| Deployment | Technical delivery pattern | SaaS, API, on-premises, embedded, agentic workflow |
| Industry | Intended sector context | cross-industry, financial services, public sector |
| Status and version | Independent artifact lifecycle | draft, active, deprecated; semantic artifact version |

Regulatory mappings deliberately sit across the artifact classes. They help identify coverage and applicability but do not replace legal analysis or reorganize the library around individual regulations.

### 🧩 Technology and capability overlays

Overlays identify additional requirements that span artifact classes. They do not create a competing top-level folder structure.

| Overlay | When it applies | Governance | Assessment | Testing and verification | Evidence aids |
|---|---|---|---|---|---|
| **Agentic AI** | The system plans, uses tools, maintains state, delegates, communicates, or changes an external environment | [Governance and Assurance Profile](governance/agentic-ai/governance-and-assurance-profile.md); [A2A/MCP Standard](governance/agentic-ai/a2a-mcp-multi-agent-control-standard.md); [Control Objectives](governance/control-framework/control-objectives.md) | [Use-Case Assessment](assessments/use-case-assessment/checklist.md); [Vendor Questionnaire](assessments/vendor-assessment/questionnaire.md) | [Testing Guide](testing/agentic-ai/testing-guide.md); [Scenario Library](testing/agentic-ai/scenario-library.md) | [Control Checklist](checklists/agentic-ai.md); [Audit Readiness](checklists/agentic-ai-audit-readiness.md); [Audit Workpaper](templates/agentic-ai-audit-workpaper-template.md) |
| **RAG and enterprise knowledge** | Generation depends on retrieved enterprise, licensed, personal, or regulated information | [RAG, Vector, and Agent Data Security](governance/data-security-governance/rag-vector-agent-data-security.md) | Use-case and vendor assessments | Privacy, security, factuality, and regression testing | Production, monitoring, and examination checklists |
| **Third-party foundation models and platforms** | A provider controls material models, hosting, updates, guardrails, evidence, or subprocessors | Third-party policy and control objectives | Vendor framework, questionnaire, and scoring | Provider-change regression and customer-control testing | Vendor response, findings, and monitoring templates |

<a id="library"></a>

## 🗃️ Library

### 🏛️ Governance

| Resource | Description | Version | Status |
|---|---|---:|---|
| [AI Governance Framework](governance/ai-governance-framework.md) | Enterprise operating model, lifecycle, accountability, and control principles | 0.4.0 | Draft |
| [Roles and Decision Rights](governance/operating-model/roles-and-decision-rights.md) | Three-lines accountability, governance forums, RACI, control ownership principles, and escalation | 0.4.0 | Draft |
| [AI Control Operating Model](governance/operating-model/control-operating-model.md) | Running the control set at scale: inherited vs local controls, operating rhythm, programme metrics, and standing it up | 0.2.0 | Draft |
| [AI Lifecycle Stage Gates](governance/lifecycle/stage-gates.md) | Entry, exit, evidence, and approval criteria from discovery through retirement | 0.4.0 | Draft |
| [AI Inventory Minimum Data Standard](governance/ai-inventory/minimum-data-standard.md) | Required system/use-case fields, ownership, reconciliation, and quality rules | 0.4.0 | Draft |
| [AI Data Security & Governance](governance/data-security-governance/README.md) | Integrated data lifecycle, classification, RAG/vector/agent security, and training/evaluation data standards | 0.1.0 | Draft |
| [Agentic AI Governance and Assurance](governance/agentic-ai/README.md) | Agentic system governance, autonomy, delegated authority, A2A/MCP, and auditability | 0.1.0 | Draft |
| [AI Security Overlay](governance/ai-security/README.md) | Security view across the library, routing to objectives, standards, and testing by security question | 0.2.1 | Draft |
| [AI Threat Modeling Method](governance/ai-security/threat-modeling-method.md) | Trust-boundary procedure producing tested controls and recorded residual exposure | 0.2.0 | Draft |
| [AI Security Detection Catalog](governance/ai-security/detection-catalog.md) | AI-specific detections, each with signal, response, and a named-responder requirement | 0.3.0 | Draft |
| [AI Security Incident Response](governance/ai-security/incident-response.md) | What differs for AI incidents: evidence preservation, containment scope, propagation, attribution | 0.2.0 | Draft |
| [Model and AI Supply Chain Security](governance/ai-security/model-supply-chain.md) | Provenance and integrity for models, weights, adapters, datasets, tools, and harnesses | 0.1.0 | Draft |
| [Identity and Access for AI Capabilities](governance/ai-security/identity-and-access.md) | The interface to enterprise identity: attribute authority, entitlement provenance, session termination, boundary privileges, consent | 0.1.0 | Draft |
| [AI Development Environment Standard](governance/environments/ai-development-environment-standard.md) | Containment contract, teardown, experiment conduct, and promotion out of lab environments | 0.1.0 | Draft |
| [Enterprise AI Control Objectives](governance/control-framework/control-objectives.md) | Testable governance, data, security, quality, vendor, agentic, and operations objectives | 0.13.0 | Draft |
| [Control Coverage Matrix](governance/control-framework/control-coverage-matrix.md) | Reverse index: every control objective to the checklists, scenarios, templates, and mappings that evidence it | 0.1.0 | Draft |
| [GenAI Policy Suite](governance/policies/README.md) | Modular acceptable-use, data, model-risk, vendor, prompt, and change policies | 0.1.0 | Draft |
| [AI Risk Tiering Framework](governance/risk-tiering/ai-risk-tiering-framework.md) | Risk classification and minimum assurance requirements | 0.4.0 | Draft |

### 🔍 Assessments

| Resource | Description | Version | Status |
|---|---|---:|---|
| [Vendor Assessment Framework](assessments/vendor-assessment/framework.md) | Risk-based assessment for AI and foundation-model vendors | 0.3.0 | Draft |
| [Vendor Questionnaire](assessments/vendor-assessment/questionnaire.md) | Evidence-oriented due-diligence questions | 0.5.0 | Draft |
| [Use-Case Assessment](assessments/use-case-assessment/checklist.md) | Use-case-level intake and inherent-risk assessment; the instrument for stage gate G1 | 0.3.0 | Draft |
| [Assessments Catalog and Readiness Model](assessments/README.md) | The three senses of "AI readiness", the two levels at which it is assessed, and which artifact serves each | 0.2.0 | Draft |
| [Governance Readiness Assessment](assessments/readiness-assessment/checklist.md) | Enterprise-level scored governance, model-risk, privacy, and agentic-AI maturity | 0.2.0 | Draft |
| [Launch-Readiness Categories](assessments/readiness-assessment/launch-readiness-categories.md) | Release readiness for one system: findings sorted by the launch decision they drive | 0.1.0 | Draft |

### 🧪 Testing & Assurance

**Method** — how testing is designed, run, and evidenced, across every dimension.

| Resource | Description | Version | Status |
|---|---|---:|---|
| [Enterprise GenAI Testing](testing/testing-framework/enterprise-genai-testing.md) | Risk-based, modality-aware testing lifecycle | 0.2.0 | Draft |
| [GenAI vs Traditional Model Validation](testing/testing-framework/genai-vs-traditional-validation.md) | Each familiar model-validation step, where it breaks for GenAI, and the practice that replaces it, with worked evidence | 0.1.0 | Draft |
| [Use-Case-Driven Test Design](testing/test-design/use-case-driven-test-design.md) | Test formats, query taxonomy, and coverage design | 0.1.1 | Draft |
| [Canary and Control Patterns](testing/test-design/canary-and-control-patterns.md) | Split canary, positive control, two-principal, existence oracle, triangulation, and more | 0.3.0 | Draft |
| [Over-the-Shoulder Testing](testing/test-operations/over-the-shoulder-testing.md) | Operating model for testing through another party's access, and the single list of stop rules | 0.3.0 | Draft |

**Test dimensions** — each method guide links its own scenario library, with stable scenario IDs, acceptance criteria, and control-objective references. Scenario ranges are kept in the [testing catalog](testing/README.md).

| Resource | Description | Version | Status |
|---|---|---:|---|
| [Functional Correctness](testing/functional-correctness/testing-guide.md) | Task success, format conformance, and requirement coverage | 0.1.0 | Draft |
| [Hallucination and Factuality](testing/hallucination-factuality/testing-guide.md) | Grounding, citation support, and abstention | 0.1.0 | Draft |
| [Security Red Teaming](testing/security-red-teaming/testing-guide.md) | Adversarial testing for LLM and RAG applications | 0.2.0 | Draft |
| [Safety and Policy Alignment](testing/safety-alignment/testing-guide.md) | Harmful-content, policy, and escalation behavior | 0.1.0 | Draft |
| [Bias and Fairness](testing/bias-fairness/testing-guide.md) | Outcome and error differences across groups and contexts | 0.1.0 | Draft |
| [Privacy and Data Leakage](testing/privacy-data-leakage/testing-guide.md) | Permission preservation, information barriers, and leakage | 0.2.1 | Draft |
| [Integration and Workflow](testing/integration-workflow/testing-guide.md) | End-to-end behavior in the surrounding process and systems | 0.1.0 | Draft |
| [Agentic AI](testing/agentic-ai/testing-guide.md) | Tool-use, autonomy, memory, and multi-agent assurance | 0.3.0 | Draft |
| [Regression Testing](testing/regression-testing/testing-guide.md) | Change detection for provider, platform, and application updates | 0.2.0 | Draft |
| [Platform Isolation and Containment](testing/platform-isolation/testing-guide.md) | The shared platform around agents: cross-principal access, containment, exfiltration, reconstruction | 0.3.0 | Draft |

### ✅ Checklists & Templates

| Resource | Description | Version | Status |
|---|---|---:|---|
| [Examination Readiness](checklists/examination-readiness.md) | Control and evidence readiness for audit or examination | 0.3.0 | Draft |
| [Production Readiness](checklists/production-readiness.md) | Release gate for production AI systems | 0.2.0 | Draft |
| [Ongoing Monitoring](checklists/ongoing-monitoring.md) | Recurring quality, security, risk, and vendor checks | 0.5.0 | Draft |
| [Agentic AI Audit Readiness](checklists/agentic-ai-audit-readiness.md) | Scope, control, evidence, testing, resilience, and reporting readiness | 0.5.0 | Draft |
| [Agentic AI Audit Workpaper](templates/agentic-ai-audit-workpaper-template.md) | Reusable control-design, testing, evidence, finding, and retest record | 0.3.0 | Draft |
| [Platform Test Procedure](templates/platform-test-procedure-template.md) | Client-facing session procedure with set-up block and step tables | 0.3.0 | Draft |
| [Facilitator Rundown](templates/facilitator-rundown-template.md) | Internal agenda, contingencies, and scribe checklist | 0.3.0 | Draft |
| [Log Evidence Request](templates/log-evidence-request-template.md) | Per-event fields and per-component sources; metadata, not content | 0.2.0 | Draft |
| [Test Evidence Log](templates/test-evidence-log-template.md) | Session log with pass, fail, observation, and not-run | 0.2.0 | Draft |
| [Observation Log](templates/observation-log-template.md) | Register of observations across sessions, with category-derived status | 0.1.0 | Draft |
| [Readiness Close-Out Kit](templates/readiness-close-out-kit.md) | Readiness deck outline, roadmap, close-out message, and reporting a finding about a role | 0.1.0 | Draft |
| [Illustrative Platform Session Procedure](templates/examples/fictional-platform-session-procedure.md) | Wholly fictional filled-in example of the procedure template | 0.2.0 | Draft |
| [Illustrative Platform Architecture and Workflows](templates/examples/fictional-platform-architecture.md) | Wholly fictional architecture by control point, with three workflow diagrams | 0.1.0 | Draft |
| [Illustrative Readiness Summary](templates/examples/fictional-readiness-summary.md) | Wholly fictional readiness summary, before-launch finding, roadmap, and results log | 0.1.0 | Draft |
| [Illustrative Microsoft 365 Copilot Audit Assessment](templates/examples/m365-copilot-audit-assessment-report.md) | Synthetic application of the framework and report templates; not client work or sponsored/endorsed | 0.2.0 | Draft |
| [Templates Catalog](templates/README.md) | Risk, testing, findings, vendor, monitoring, and illustrative report resources | 0.2.0 | Draft |

### 🗺️ Mappings & References

| Resource | Description | Reviewed |
|---|---|---:|
| [NIST AI RMF](mappings/nist-ai-rmf.md) | AI RMF 1.0 and Generative AI Profile mapping | 2026-08-17 |
| [SR 26-2](mappings/sr-26-2.md) | Current U.S. interagency model-risk guidance and GenAI scope note | 2026-08-17 |
| [EU AI Act](mappings/eu-ai-act.md) | Risk-based obligations and current application timeline | 2026-08-17 |
| [OWASP GenAI](mappings/owasp-genai.md) | OWASP Top 10 for LLM Applications 2026 mapping | 2026-08-18 |
| [OWASP Agentic](mappings/owasp-agentic.md) | OWASP Top 10 for Agentic Applications (`ASI01`–`ASI10`) mapping | 2026-09-05 |
| [ISO/IEC 42001](mappings/iso-iec-42001.md) | AI management system clauses and Annex A control groups | 2026-09-05 |
| [Crosswalk](mappings/crosswalk.md) | Cross-framework control themes, keyed to library control objectives | 2026-08-18 |
| [Standards Landscape](references/standards-landscape.md) | Current standards and guidance register | 2026-08-18 |
| [Source Coverage Map](references/source-coverage-map.md) | Traceability from source drafts to curated library artifacts | 2026-08-19 |

## 📖 How to use the library

0. Establish **enterprise readiness** with the [governance readiness assessment](assessments/readiness-assessment/checklist.md). The resulting band sets a ceiling on the risk tier the organization can responsibly approve, so it belongs before the first use case, not after. See [what "AI readiness" means here](assessments/README.md) for the three senses of the term and the two levels at which it is assessed.
1. Classify the proposed AI use case using the [risk-tiering framework](governance/risk-tiering/ai-risk-tiering-framework.md).
2. Complete the [use-case assessment](assessments/use-case-assessment/checklist.md) — the intake instrument for stage gate G1 — and, when applicable, the [vendor assessment](assessments/vendor-assessment/framework.md).
3. Select testing methods based on risks, deployment modality, and lifecycle stage.
4. Use the checklists as release and monitoring gates.
5. Record decisions and evidence using the templates.
6. Use mappings to identify relevant obligations; confirm legal applicability independently.

## 🔗 Traceability

The [control objectives](governance/control-framework/control-objectives.md) are the spine of the library. Every objective carries a stable identifier (`GOV-01`, `DATA-04`, `AGT-06`, …), and the rest of the library references those identifiers rather than restating the control:

- **Checklists** name the objectives each section is intended to evidence, and the lifecycle gate they belong to.
- **Scenario libraries** name the objective each scenario tests.
- **Templates** carry a control-objective field so a result, finding, or monitoring measure is recorded against the objective it speaks to.
- **Mappings** carry a control-objective column, so an external requirement resolves to testable internal content.
- The [control coverage matrix](governance/control-framework/control-coverage-matrix.md) is the generated reverse index and lists any objective with no coverage.

`scripts/validate-library.py` fails the build if an artifact references a control identifier that is not defined, or if the coverage matrix is out of date.

## 🔢 Versioning and metadata

Each substantive artifact carries YAML front matter with a stable identifier, controlled taxonomy, status, version, and review date. See the [metadata standard](schema/metadata.md). Artifact versions evolve independently; repository releases represent curated library snapshots.

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for editorial standards, review requirements, and the definition of a material change.

<a id="disclaimer"></a>

## 🧾 Disclaimer

This repository is an independent personal project created outside of my employment using my own time and equipment.

Unless explicitly stated otherwise, the code, notebooks, demonstrations, analyses, and documentation in this repository are developed independently, using only publicly available research papers, technical documentation, regulations, and other public sources. They do not rely on, incorporate, or disclose any confidential, proprietary, non-public, or client information obtained through my employment or professional engagements.

The views, designs, implementations, and conclusions expressed in this repository are solely my own and do not represent the views of any employer, client, or affiliated organization.

This repository is provided for research and educational purposes only.

## ⚖️ License

Except where a file states otherwise, this library is licensed under [Creative Commons Attribution 4.0 International](LICENSE).
