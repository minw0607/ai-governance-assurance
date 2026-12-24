# Artifact Metadata Standard

Substantive Markdown artifacts begin with YAML front matter. The metadata supports discovery, independent versioning, review scheduling, and future catalog generation.

## Required fields

| Field | Purpose | Example |
|---|---|---|
| `schema_version` | Metadata contract version | `"1.0"` |
| `artifact_id` | Stable library identifier | `TEST-SEC-001` |
| `title` | Human-readable title | `Security Red Teaming Guide` |
| `artifact_class` | Primary purpose | `testing` |
| `artifact_type` | Document form | `testing-guide` |
| `status` | Lifecycle state: `draft`, `active`, `deprecated`, or `archived` | `draft` |
| `version` | Independent artifact version | `"0.1.0"` |
| `last_reviewed` | Most recent substantive review | `2026-08-17` |

## What `last_reviewed` records

`last_reviewed` is the date someone **re-read the whole artifact** against its sources and current practice and found it current. It is a claim about the artifact's accuracy, and the staleness check in `scripts/validate-library.py` relies on it.

- **Editing does not advance it.** Adding or changing a section, fixing a link, or bumping a version records that the artifact *changed*, which the `version` field and the changelog already do. A reader who sees a recent review date will assume the unchanged parts were checked too.
- **Advance it only after a full review**, and record the review in the same change. A new artifact takes its authorship date.
- **The staleness window is a prompt to review, not a deadline to dodge.** Resetting a date to silence the warning, without the review, defeats the field.

## Recommended discovery fields

- `domains`: controlled risk or governance topics.
- `applies_to`: technologies such as `generative-ai`, `llm`, `rag`, and `agentic-ai`.
- `industries`: sector-specific applicability; use `cross-industry` when general.
- `deployment_models`: `api`, `managed-api`, `saas`, `on-premises`, or `hybrid`.
- `lifecycle_stages`: `intake`, `design`, `procurement`, `development`, `validation`, `deployment`, `operation`, or `retirement`. Use `procurement` for artifacts that govern acquiring a third-party AI service.
- `source_artifacts`: `SRC-*` labels identifying which earlier working draft an artifact was consolidated from, for editorial traceability. Not a citation — authority is the primary source cited in the artifact. Do not record filenames or paths here. See the [register](../references/source-register.md).

## Controlled artifact classes

`governance`, `assessment`, `testing`, `checklist`, `template`, `mapping`, and `reference`.

## Example

```yaml
---
schema_version: "1.0"
artifact_id: ASSESS-VENDOR-001
title: GenAI Vendor Assessment Framework
artifact_class: assessment
artifact_type: framework
domains:
  - third-party-risk
  - ai-governance
applies_to:
  - generative-ai
  - agentic-ai
industries:
  - financial-services
status: draft
version: "0.2.0"
last_reviewed: 2026-12-24
---
```
