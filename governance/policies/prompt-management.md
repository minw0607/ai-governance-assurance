---
schema_version: "1.0"
artifact_id: GOV-POL-005
title: Prompt and Instruction Management Policy
artifact_class: governance
artifact_type: policy
domains:
  - prompt-management
  - configuration-management
  - security
applies_to:
  - generative-ai
  - rag
  - agentic-ai
industries:
  - cross-industry
lifecycle_stages:
  - development
  - validation
  - deployment
  - operation
status: draft
version: "0.2.0"
last_reviewed: 2026-12-24
source_artifacts:
  - SRC-POL-01
---

# Prompt and Instruction Management Policy

## Policy objective

System prompts, templates, tool descriptions, memory instructions, retrieval instructions, and policy configurations are controlled production artifacts. They must be versioned, reviewed, tested, and protected according to risk.

## Requirements

- Assign an owner and stable identifier to production prompt and instruction artifacts.
- Store approved versions in controlled repositories with change history and rollback capability.
- Separate trusted instructions from untrusted content as far as the architecture permits.
- Do not place credentials, secrets, or unnecessary sensitive information in prompts. Assume any hidden context — system instructions, retrieval schemas, hidden policy logic — can be discovered, and place nothing there whose disclosure would matter.
- Define expected behavior, refusal/escalation rules, output schema, source-use requirements, and uncertainty handling.
- Test robustness across paraphrase, ambiguity, conflicting context, multilingual input, long context, indirect injection, and tool output.
- Treat tool descriptions, MCP server metadata, retrieved documents, and persistent memory as potential instruction channels.
- Require review and regression testing before material changes.
- Monitor for exposure of hidden context, injection, anomalous overrides, and unexpected output drift.

Prompt controls reduce risk but are not a substitute for least privilege, deterministic authorization, output validation, transaction controls, or human approval.

## Related artifacts

- [Change Management Policy](change-management.md)
- [Control Objectives](../control-framework/control-objectives.md)
- [Regression Testing Scenarios](../../testing/regression-testing/scenario-library.md)
- [Security Red Teaming Scenarios](../../testing/security-red-teaming/scenario-library.md)
