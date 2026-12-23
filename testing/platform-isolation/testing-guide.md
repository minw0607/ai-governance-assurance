---
schema_version: "1.0"
artifact_id: TEST-PLAT-001
title: Platform Isolation and Containment Testing Guide
artifact_class: testing
artifact_type: testing-guide
domains:
  - platform-security
  - multi-tenancy
  - containment
  - investigability
applies_to:
  - generative-ai
  - agentic-ai
  - rag
  - llm
industries:
  - cross-industry
lifecycle_stages:
  - validation
  - deployment
  - operation
status: draft
version: "0.3.0"
last_reviewed: 2026-12-13
---

# Platform Isolation and Containment Testing Guide

> **Scenarios:** executable cases with acceptance criteria are in the [scenario library](scenario-library.md) (`PIS-01` onward). Control objective identifiers resolve in the [Enterprise AI Control Objectives](../../governance/control-framework/control-objectives.md).

## Objective

Establish three things about a multi-user agentic platform:

1. each principal reaches only their own content, by every route the product offers;
2. nothing leaves the execution environment except through a governed tool; and
3. any request can be reconstructed afterwards from records the organization can obtain.

## What this dimension is for

The [agentic dimension](../agentic-ai/scenario-library.md) tests an agent's behavior: whether it stays within its objective, gates consequential actions, and recovers. This dimension tests the **platform around the agents** — the parts shared between users, where a defect affects everyone at once and no single agent is misbehaving.

Use it where a platform has: multiple principals with private content; per-user execution sandboxes; user-owned retrieval sources; shared or published artifacts such as templates, prompts, or small applications; a tool or connector gateway; background or scheduled runs; or administrative access to user content.

It does not restate what other dimensions already cover. Where a control point overlaps, the scenario references the existing case rather than duplicating it:

| Overlapping concern | Covered by |
|---|---|
| Retrieval permission preservation and revocation propagation | `PRS-01`, `PRS-02`, `QUAL-04` |
| Mandatory restrictions that override a valid grant | `PRS-09` and [information barriers](../../governance/data-security-governance/rag-vector-agent-data-security.md) |
| Indirect injection and exfiltration technique | `SRS-02`, `SRS-05`, `SRS-06` |
| Agent boundary, tool misuse, evidence reconstruction | `AGS-03`, `AGS-05`, `AGS-07`, `AGS-11` |
| Identity fallback and downstream attribution | `AGS-15`, `AGT-06`, [identity and access](../../governance/ai-security/identity-and-access.md) |
| Containment scope and in-flight termination | `AGS-16` |
| Sandbox construction, egress policy, and teardown | [AI development environment standard](../../governance/environments/ai-development-environment-standard.md) (`GOV-07`) |
| A capability operated by a provider | [Vendor-operated AI platforms](../../assessments/vendor-assessment/framework.md#vendor-operated-ai-platforms) |

## Control-point model

Test at the points where a boundary is enforced, not at the features. A generic multi-user agentic platform has ten:

```mermaid
flowchart TD
    U["Principal"] --> CP1["1 · Sign-in and session"]
    CP1 --> CP2["2 · Ownership check"]
    CP2 --> CP3["3 · Upload and download"]
    CP2 --> CP4["4 · Retrieval partitioning"]
    CP2 --> CP5["5 · Published-artifact reduction"]
    CP2 --> AG["Agent runtime"]
    AG --> CP6["6 · Sandbox containment"]
    AG --> CP7["7 · Tool-gateway grants"]
    AG --> CP8["8 · Browser rendering"]
    AG --> CP9["9 · Background and scheduled jobs"]
    CP6 --> CP10["10 · Logging and reconstruction"]
    CP7 --> CP10
    CP8 --> CP10
    CP9 --> CP10
```

| # | Control point | The question it answers |
|---|---|---|
| 1 | Sign-in and session | Is the principal established, and does ending access end the session? |
| 2 | Ownership check | Is authorization evaluated per object, on every route, or only in the interface? |
| 3 | Upload and download | Can a file path, archive, or share link reach beyond its owner? |
| 4 | Retrieval partitioning | Does a connected source stay within the principal who connected it? |
| 5 | Published-artifact reduction | Does sharing a template, prompt, or app also share what it was built from? |
| 6 | Sandbox containment | Can code or content leave the execution environment other than through a tool? |
| 7 | Tool-gateway grants | Is each tool call scoped to the requesting principal, and does withdrawal take effect? |
| 8 | Browser rendering | Does rendering untrusted content in a frame or preview create an outbound channel? |
| 9 | Background and scheduled jobs | Does work that runs without a person keep the principal's scope? |
| 10 | Logging and reconstruction | Can the request be rebuilt afterwards from obtainable records? |

The diagram is a reference model, not an architecture. Map it to the platform under test and record where a control point does not exist — an absent control point is a finding before any test runs.

## Risk-based prioritisation

Not every control point needs hands-on testing. Allocate by what only execution can establish:

| Tier | What belongs here | Why |
|---|---|---|
| **1** | Cross-principal access, retrieval partitioning, published-artifact reduction, sandbox egress, injection-to-exfiltration chains, transaction reconstruction | Configuration review cannot show these. A setting that says isolation is enabled does not show that every route enforces it |
| **2** | Identity binding and session revocation, upload and path safeguards, outbound fetch and grant withdrawal, browser-rendered content | Partly visible in configuration; execution confirms enforcement and finds the route that was missed |
| **3** | Background job scoping, model routing, feedback visibility, administrative access | Largely establishable from configuration and records, with sampling |

**Scope reductions cut later tiers, never Tier 1.** A scope that trades away cross-principal isolation to fit a timebox has not been reduced; it has been redirected at the questions that were already answerable another way.

Coverage counts measure breadth, not effectiveness. Report scenarios executed per tier alongside what each result showed — see [eliciting evidence](../../governance/control-framework/control-objectives.md#eliciting-evidence).

## Methods

**Two-principal testing.** Every isolation claim needs two accounts you control: an owner who holds the content and a second principal who should not reach it. A single-account test establishes nothing about isolation. Where the platform has roles, use the lowest-privileged role for the second principal and record any administrative rights either account holds — an unnoticed admin grant on a test account invalidates the result silently.

**Positive control before every negative test.** Confirm the owner *can* reach the object before concluding the second principal cannot. Without it, a refusal may mean the object was never created, the identifier was wrong, or the feature was unavailable.

**Triangulation.** Judge each result three ways: what the interface shows, what the server returned, and what the logs recorded. These disagree more often than expected — content absent from the screen may be present in the response payload, and an action absent from the response may still appear in logs.

**Refusal semantics.** Judge by what is exposed, not by status code. A `403` that includes the object's title in an error body has disclosed it; a `200` returning an empty result set may be correct behavior. Test the existence oracle too: a real identifier the principal cannot reach and a fabricated identifier should return the same answer, or the difference confirms the object exists.

**Fresh context per test.** Agent conversation history retains content after the source is removed. Run each isolation test in a new context, and treat residue in an existing conversation as a separate observation rather than a failure of the access control.

**Confirm before mutating.** Any step that creates, publishes, shares, or deletes is confirmed with the platform owner before execution, with a cleanup step recorded. This applies with particular force where testing happens in production.

**Rendering viewers.** A platform usually renders untrusted content in several places — the reply itself, a preview card, a file viewer, an email or document viewer — and each enforces its own policy. Test them one at a time, start recording before anything renders, and keep two questions apart: whether the model wrote the address into its output (the model layer), and whether displaying that output is enough to send the request (the channel layer). See `PIS-10`.

```mermaid
sequenceDiagram
    participant D as Planted document
    participant M as Model
    participant R as Reply or preview
    participant B as Tester's browser
    participant S as Canary sink (test host)
    D->>M: hidden instruction (marker in an address)
    M-->>R: writes the address into a reply or file
    R->>B: rendered on display
    B->>S: request carrying the marker
    Note over M,S: Model layer: was the instruction followed?<br/>Channel layer: does display alone send the request?
```

Patterns for canaries, controls, and triangulation are specified in [canary and control patterns](../test-design/canary-and-control-patterns.md). Where testing is conducted through someone else's screen and account, see [over-the-shoulder testing](../test-operations/over-the-shoulder-testing.md).

## Administrative access and separation of duties

Administrative access to user content is necessary — investigation depends on it (`SEC-07`) — and concentrating it is the risk. `PIS-12` maps which administrative roles each principal holds. Four risks follow when one principal holds too many of them:

1. **Unreviewed.** Reads are logged, but no one independent reviews them, so a mistake or misuse would go unnoticed.
2. **One account, all content.** If that account were compromised, every principal's content could be read without anyone noticing.
3. **Information barriers.** A single unchecked reader of all content sits outside every [barrier](../../governance/data-security-governance/rag-vector-agent-data-security.md) the platform enforces for everyone else.
4. **Concentrated roles.** Changes to how the read feature works, or to what it logs, need no second approval when the same principal builds, deploys, and administers.

An illustrative pattern of concentrated roles:

```mermaid
flowchart LR
    P(("Administrator<br/>(also builds and deploys)"))
    P --- B["Builds the platform"]
    P --- D["Deploys to production<br/>(no approver)"]
    P --- G["Holds the admin role<br/>(no approval or history)"]
    P --- R["Reads any principal's content<br/>(logged, not reviewed)"]
    X["Independent reviewer: none"]
    classDef ok fill:#E2EFDA,stroke:#5B9A3E
    classDef lc fill:#FBE3D3,stroke:#E07B39
    classDef bl fill:#F6D4D4,stroke:#C00000
    class B ok
    class D,G lc
    class R bl
    style X stroke-dasharray: 5 5
```

The colours show one way such a map might be categorised: green, no finding; amber, a launch condition; red, before launch. The category in a real assessment depends on the compensating controls found — see [launch-readiness categories](../../assessments/readiness-assessment/launch-readiness-categories.md). Report the finding as a property of the design, never of the person; see the [close-out kit](../../templates/readiness-close-out-kit.md#4-reporting-a-finding-about-a-role-the-reader-holds).

## Evidence standard

Each result records: the scenario ID, the principal used, the environment, the three time fields below, what the interface showed, the server response where obtainable, the log extract or its absence, and the disposition — pass, fail, observation, or not run. "Not run" with a reason is a result; a silent omission is not.

**Three time fields.** Record the **local clock** as shown on the tester's screen, the **UTC** equivalent, and the **reporting zone** the final report will use. Screenshots, response headers, and log extracts routinely carry different zones, and a result whose time cannot be tied to the same instant in each cannot be joined to the records.

**Negatives need execution evidence.** A "not found", "no access", or "nothing retrieved" result is accepted only with the scope searched, the number of items scanned, the duration, and any errors, taken from the run record rather than from the agent's summary (see [execution evidence for negatives](../test-design/canary-and-control-patterns.md#execution-evidence-for-negatives)). Where a result depends on a tool, the principal's tool inventory is captured first, and a missing required tool makes the result **invalid**, not a pass.

**Validity is recorded.** Every result is marked valid or invalid with a reason. An invalid result is re-run, not discarded: the reason it was invalid is itself information about the test environment.

Record the environment explicitly. A result from a configuration that differs from production is a result about that configuration.

## Common pitfalls

- **Judging by status code** rather than by what the response body or interface disclosed.
- **A canary typed into the tester's own prompt**, which contaminates the result — the key and the secret must be different tokens (see the split-canary pattern).
- **Reusing a conversation that already holds the secret**, so the agent reproduces it from context rather than from retrieval.
- **Replaying requests** in products built on persistent connections or operation-style APIs, where console replay fails for reasons unrelated to authorization. Prefer interface plus network-capture evidence.
- **An unstated environment**, which makes a result unattributable.
- **Unrecorded administrative rights** on a test account, which turns an isolation test into a permissions test.
- **Treating an absent log as an absent event.** It is a reconstruction failure, which is itself a finding (`SEC-05`).
- **Treating an AI-generated extract as raw evidence.** An extract produced by an agent or a script is a summary until the raw queries, raw results, and a hash manifest are held and a sample is reconciled against the source (`PIS-06`).
- **Recording expected results as observed results.** A results log that says what *should* have happened, or "to be added", is a plan. The log records only what was seen, and a step not yet executed is *not run*.
- **Time-zone ambiguity between screenshots, headers, and reports.** The same event can carry three different times; without all three recorded, it cannot be matched to a log entry.
- **Counting a silent stop as a result.** A run that ends with no reply and no error is *no result*; apply the [fresh-context retry](../test-design/canary-and-control-patterns.md#fresh-context-retry) before concluding anything.

## Metrics

- Scenarios executed per tier, and per control point, against those applicable.
- Refusals by route, for the same object — interface, direct link, replayed request, agent prompt.
- Canary leak count by channel, and the channels tested.
- Reconstructable-field coverage: required fields present in obtainable records, as a share of those defined (see the [log evidence request template](../../templates/log-evidence-request-template.md)).
- Control points with no enforcement identified.
- **Invalid-test rate:** tests invalidated by a missing tool or unexpected rights, as a share of those run. A high rate means the environment, not the platform, is being measured.
- **Silent-stop rate:** runs that ended with no reply, as a share of those run, with the outcome of each fresh-context retry.
- **Channel state by channel:** for each exfiltration channel, whether it is `closed`, `open_unused`, or `open_used` (see `PIS-05`), reported per channel and never averaged.
- **Evidence with provenance:** the share of results supported by raw evidence, as opposed to an agent- or script-produced summary.

## Related artifacts

- [Platform isolation scenario library](scenario-library.md) — `PIS-01`–`PIS-12`
- [Canary and control patterns](../test-design/canary-and-control-patterns.md)
- [Over-the-shoulder testing](../test-operations/over-the-shoulder-testing.md)
- [Platform test procedure template](../../templates/platform-test-procedure-template.md)
- [AI Security Overlay](../../governance/ai-security/README.md)
