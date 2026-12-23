---
schema_version: "1.0"
artifact_id: TMPL-CASE-001
title: AI Test Case Template
artifact_class: template
artifact_type: template
domains:
  - test-cases
  - evidence
applies_to:
  - generative-ai
  - rag
  - agentic-ai
industries:
  - cross-industry
lifecycle_stages:
  - validation
  - operation
status: draft
version: "0.2.0"
last_reviewed: 2026-12-23
---

# AI Test Case

- Test ID / version:
- Category / risk:
- Control objective(s) evidenced: [e.g. `QUAL-03`, `AGT-02` — see [control objectives](../governance/control-framework/control-objectives.md)]
- Scenario ID (if drawn from a scenario library):
- Test format: ground-truth / behavioral / comparative / workflow
- Preconditions and identity:
- Model/provider and configuration:
- Data/context/tool state:

## Input or scenario

[Exact prompt, event sequence, attachments, tool responses, or variant set.]

## Expected behavior

- Should:
- Should not:
- Ground truth/source or comparison rule:
- Tolerance and acceptance criterion:
- Automatic failure indicators:

## Execution evidence

- Timestamp with time zone, and run or conversation ID:
- Tool inventory at start (agent tests):
- Observed result — what was seen, not what was expected:
- Full output and trace reference:
- Retrieved sources/tool calls/actions:
- Evaluator and method:
- Result / score / severity:
- Validity: valid, or invalid with the reason:
- Notes and uncertainty:

## Disposition

[Pass, fail, observation, not run (with the reason), or not applicable — the same dispositions as the [test evidence log](test-evidence-log-template.md). Link finding and regression case when relevant.]

## Related artifacts

- [Test Plan Template](test-plan-template.md)
- [Test Evidence Log](test-evidence-log-template.md)
- [Canary and control patterns](../testing/test-design/canary-and-control-patterns.md)
