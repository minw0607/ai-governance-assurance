---
schema_version: "1.0"
artifact_id: ASSESS-VENDOR-002
title: AI Vendor Assessment Questionnaire
artifact_class: assessment
artifact_type: questionnaire
domains:
  - third-party-risk
  - due-diligence
  - evidence-management
applies_to:
  - generative-ai
  - agentic-ai
  - foundation-models
industries:
  - cross-industry
deployment_models:
  - api
  - managed-api
  - saas
lifecycle_stages:
  - procurement
  - validation
  - operation
status: draft
version: "0.5.0"
last_reviewed: 2026-12-23
source_artifacts:
  - SRC-AGT-01
  - SRC-VEND-01
---

# AI Vendor Assessment Questionnaire

For each response, record the vendor answer, evidence reference, assessor conclusion, gap, owner, and due date. Mark statements that cannot be independently supported as **unverified**.

## 1. Service and supply chain

1. Identify the legal entity, service, deployment model, hosting regions, foundation models, model providers, and material subprocessors.
2. Which components are shared, tenant-specific, customer-managed, or provider-managed?
3. What data and control-plane dependencies could affect service continuity or customer isolation?
4. How are model, tool, connector, plugin, and subprocessor changes communicated?
5. What exit, portability, deletion, and transition support is available?

## 2. Governance and transparency

6. Provide system/model cards describing intended uses, limitations, evaluations, and known failure modes.
7. Describe governance and approval for model and service releases.
8. Provide recent evaluation, red-team, safety, and remediation summaries relevant to the offered version.
9. How are customer-reported model failures investigated and communicated?
10. What information is available to support independent customer testing and audit?

## 3. Architecture and customer controls

11. Provide architecture and data-flow diagrams covering prompts, context, retrieval, tools, logs, telemetry, and storage.
12. Which parameters, guardrails, policies, regions, retention options, and model versions can the customer control?
13. Can the customer pin, stage, compare, or roll back model and service versions?
14. How are system instructions, retrieved data, user input, tool output, and memory separated or labeled?
15. What deterministic controls validate output and authorize downstream actions?

## 4. Data governance and privacy

16. Is customer content used for training, fine-tuning, evaluation, abuse monitoring, or service improvement? Identify defaults and opt-outs.
17. Where are prompts, outputs, files, embeddings, logs, feedback, and backups stored and processed?
18. What retention and deletion controls exist, and how is deletion verified across derived stores?
19. How is tenant, user, workspace, and data-source isolation enforced and tested?
20. How are data-subject, legal-hold, e-discovery, residency, and cross-border requirements supported?

## 5. Security

21. Describe SSO, MFA, RBAC, service identities, API authentication, key management, and privileged access.
22. Provide current independent assurance reports and the scope/limitations of those reports, including any AI management-system certification such as ISO/IEC 42001 and whether the offered service is inside its certified scope.
23. Describe testing for prompt injection, data exfiltration, insecure output handling, poisoning, excessive agency, and supply-chain compromise.
24. What customer-visible logs exist for prompts, retrieval, tool calls, administrative changes, policy events, and data access?
25. Describe vulnerability disclosure, incident severity, notification timelines, investigation support, and evidence preservation.

## 6. Quality, safety, and reliability

26. Which use-case-relevant quality, factuality, safety, fairness, and robustness measures are tracked?
27. How are evaluation datasets created, governed, protected from contamination, and refreshed?
28. What are service-level objectives, rate limits, degradation behavior, and continuity mechanisms?
29. How does the provider detect and respond to regressions or harmful behavior after release?
30. Which limitations require customer controls or human review?

## 7. Agentic AI

31. List every available tool/action and its read, write, delete, transact, communicate, or execute capability.
32. How are credentials scoped, refreshed, revoked, and kept outside model-controlled content?
33. Can customers require approval for sensitive actions and inspect the exact action before execution?
34. How are planning steps, tool calls, intermediate results, memory writes, and outcomes traced?
35. What controls address loops, duplicate action, state loss, goal hijacking, malicious tool output, and multi-agent conflict?
36. How can customers immediately suspend an agent, tool, connector, or credential?
37. Identify supported A2A/MCP or other agent protocols, clients, servers, SDKs, extensions, protocol versions, schemas, and deprecation commitments.
38. How are workload identity, scopes, token audiences, delegation, downstream token exchange, message integrity, replay resistance, and revocation enforced?
39. How are child agents identified, authorized, limited in depth/duration/resources, monitored, cancelled, and prevented from inheriting excessive authority?
40. What customer-visible evidence correlates initiating identity, agent/model/configuration, context references, authorization, approval, tool calls, state changes, errors, and outcomes?

## 8. Change and lifecycle management

41. What constitutes a material change and what notice is provided?
42. Provide recent release notes, deprecation notices, rollback examples, and customer-impact assessments.
43. How are preview features separated from generally available capabilities?
44. What reassessment and re-testing does the provider perform after changes?
45. What support periods and migration paths exist for retired models or APIs?
46. What minimum advance notice is contractually committed for a version change, deprecation, or end-of-life, and does it differ for security-driven changes?
47. Does the prior version remain available and unchanged during a customer test window, and for how long after the successor is released?
48. Which changes can the customer defer, pin, or stage across its own user groups, and which are applied without customer control?
49. What changes to infrastructure, routing, region, capacity, quotas, or default parameters are made without a model or API version change, and how are customers notified?
50. What rollback support exists after a customer has migrated, and for how long?

## 9. Vendor-operated platform control

51. Which administrative views let the customer enumerate every enabled capability, agentic feature, integration, connector, reachable data source, and action the platform can take?
52. Does the administrative surface distinguish capabilities that only generate output from those that invoke tools, reach external systems, or take actions?
53. What usage and last-activity information is available per user and per capability?
54. For each capability the customer restricts, which configuration disables it technically, and can the customer verify it is disabled by attempting use?
55. What prevents a restricted capability being re-enabled by a product update, an administrator, or a user setting without review?
56. Do new tool-using or agentic features arrive disabled by default, and what notice precedes their availability?
57. Which of the following can the customer perform without provider action: suspending a user, terminating active sessions and tokens, disabling one integration, disabling one agentic capability, disabling one access path, cutting access to a data source, suspending the tenant?
58. What is the named emergency contact and committed response time where containment requires provider action, and how is it tested?
59. Which provider support identities, service principals, or connectors can reach customer data or administer the capability, and can the customer revoke them independently and during an incident?
60. Which activity is logged, which can the customer obtain, for how long is it retained, and can it be exported into customer monitoring?
61. Which provider-side events raise an alert to the customer rather than appearing only in a log, and who is the named responder?
62. Does investigation of a suspected incident require provider involvement, and under what service level?
63. What independent testing covers the AI and agentic capability specifically — prompt and indirect injection, tool and connector abuse, data exposure, cross-tenant isolation — and what is the remediation status of findings?
64. Where content is deleted through the user interface, what is deleted in the platform, and what remains in projects, logs, caches, backups, or subprocessor systems?

## 10. Contract and assurance

65. Do terms provide audit, regulatory cooperation, incident notification, data-use restriction, deletion, subprocessor notice, service level, and termination rights?
66. Who owns customer prompts, outputs, fine-tuning artifacts, evaluations, and derived configurations?
67. How does the provider support transparency, recordkeeping, impact assessment, accessibility, and contestability obligations?
68. Identify all requested controls the provider cannot meet and proposed alternatives.

## Related artifacts

- [Vendor Assessment Framework](framework.md)
- [Scoring Guide](scoring-guide.md)
- [Third-Party Risk Policy](../../governance/policies/third-party-risk.md)
- [Vendor Response Template](../../templates/vendor-questionnaire-template.md)
