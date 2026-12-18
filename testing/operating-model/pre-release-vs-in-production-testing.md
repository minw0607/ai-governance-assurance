---
schema_version: "1.0"
artifact_id: TEST-OPS-002
title: Pre-Release Readiness Testing vs. In-Production Testing
artifact_class: testing
artifact_type: operating-model
domains:
  - test-operations
  - assurance
  - evidence
  - red-teaming
applies_to:
  - generative-ai
  - agentic-ai
  - llm
industries:
  - cross-industry
lifecycle_stages:
  - validation
  - deployment
  - operation
status: draft
version: "0.1.0"
last_reviewed: 2026-12-18
---

# Pre-Release Readiness Testing vs. In-Production Testing

*How the two differ, what changes when pre-release testing has to run in production, and where red teaming fits.*

## Purpose

"Pre-release or in-production?" is usually asked as one question. It is two: **when** the testing happens (before or after release) and **where** it runs (a test environment or production). Readiness assessments of AI platforms increasingly answer them differently — testing before release, but in the production environment, because that is the only environment that exists or the only one with the real configuration.

That combination is workable. It carries more operational risk than testing in a separate environment, its results are narrower than they look, and it must be described precisely in the report. Red teaming is a third kind of exercise again, and it belongs after the controls are fixed and logged, not before.

## Two questions, not one

| | **Test environment (staging)** | **Production environment** |
|---|---|---|
| **Before release** | The usual setting for readiness testing: scripted checks, intrusive and credential-related tests allowed, little risk to users. | Realistic, but any change can affect real users and the security team, so it needs the [ground rules](#ground-rules-for-testing-in-production) below. |
| **After release** | Regression reruns after each change, ideally in a copy of production. | In-production assurance: monitoring, periodic access reviews, targeted retests and, later, adversarial testing. |

Name the cell the work sits in before it starts. Most disputes about what a result means trace back to one party assuming a different cell.

## How the two kinds of testing differ

| | **Pre-release readiness testing** | **In-production (post-release) testing** |
|---|---|---|
| **Question** | Do the designed controls work, so the release can go ahead? | Do the controls still hold in live use, and has anything drifted or been added? |
| **Scope** | A defined release boundary, with deferred capabilities listed as out of scope. | Whatever is live, including new tools, models, data sources and integrations. |
| **Method** | Scripted, step-by-step tests mapped to control points, run with the engineering team. | Regression smoke tests, monitoring and alerts, periodic reviews, targeted retests after changes. |
| **Data** | Synthetic only. | Real users and data are present, so rules of engagement are tighter and tests are mostly read-only. |
| **Evidence** | Screenshots, test logs and platform logs matched to each step. | Ongoing logs, alerts, review records and retest results. |
| **Output** | Ready, ready with conditions, or not ready, with findings and untested areas disclosed. | Drift found, fixes confirmed, new exposure, and the next retest date. |
| **Timing** | Once, before rollout, plus a recheck after fixes. | Continuous or periodic, and after triggers: a release, a model change, a new tool grant, an incident. |
| **Main limit** | Reflects one build at one point in time. | Limited ability to try risky or intrusive tests without affecting users. |

## When pre-release testing runs in production

Running a readiness assessment in production changes what its results can claim. Four conditions are common, and each should be established at the start rather than discovered during the work:

- **The build keeps moving.** A platform heading for release is often still deploying, sometimes several times a day. A result holds for the build it was observed on; a test run either side of a deployment may be testing two different systems. Record the build at the start and end of every session.
- **Code and runtime may not match.** Where a result relies on source code or configuration shared by the engineering team, confirm it came from the build under test. An excerpt from a later or earlier build is supporting context, not evidence.
- **Tests reach the live estate.** A test file can trip production malware scanning and page the security team. A change to tool access or a grant may not be scoped to a single test user and can switch a capability off for everyone. Steps like these are where testing in production costs most, and where a non-production environment is worth requesting.
- **Evidence often comes through the platform team.** Over-the-shoulder testing (see [TEST-OPS-001](over-the-shoulder-testing.md)) typically means log evidence is produced by the platform's own engineers through their admin tooling, not by independent access. That is acceptable if it is stated; it is not the same as independently obtained logs.

None of these is a criticism of the tests. They are the reasons the work must be [described precisely](#describing-the-work-in-the-report).

## Control areas by stage

What to verify once before rollout, and what to keep verifying afterwards. The in-production column is the basis of a post-rollout regression set and [monitoring plan](../../templates/monitoring-plan-template.md).

| **Control area** | **Pre-release (verify before rollout)** | **In production (keep verifying)** |
|---|---|---|
| **User isolation:** chats, workspaces, files, data sources, templates | Two-user tests with refused access and no content disclosed; ownership checks confirmed in the code and logs. | Rerun a short two-account isolation check after every release. Alert on cross-user refusals and on unexpected successful reads. |
| **Sandbox containment and egress** | No internet, credentials or other users' files reachable; sandbox identity and network rules confirmed. | Monitor egress and DNS. Review the sandbox's identity and roles after infrastructure changes. |
| **Prompt injection and exfiltration** | Hidden instructions in uploads are not followed; outbound requests (images, links) understood and mitigated. | Rerun the injection set after model or prompt changes. Review web and link controls at the network edge. |
| **Tools, MCP gateway, web retrieval** | Only administrator-granted tools reachable; private addresses refused; grant removal effective and limited to the intended users. | Periodic review of grants. Alert on new servers or tools. Retest when a tool or grant changes. |
| **Scheduled tasks** | Limits enforced; behaviour after access removal understood and, where needed, mitigated. | Report active schedules by user. Stop or review schedules at offboarding. |
| **Administrator access and feedback** | Administrator list short and named; feedback visibility understood; admin reads logged. | Quarterly administrator and grant review. Alert on administrator reads of user content. |
| **Logging and traceability** | A single request can be traced from the logs alone: user, resource, decision, tools, time. | Test that logging still works after each release. Check retention of the logs themselves. |
| **Retention and deletion** | Configuration shown. Enforcement tested if feasible. | Sample-check that data older than the policy period is gone. |

Scenarios for most of these areas are in the [platform isolation](../platform-isolation/scenario-library.md), [agentic AI](../agentic-ai/scenario-library.md) and [regression](../regression-testing/scenario-library.md) libraries.

## Ground rules for testing in production

If some testing stays in production, agree these before the first session:

- **Written authorization** that names the environment, test windows, accounts and test types.
- **A named security contact**, told in advance of each window and of each step type that could raise an alert.
- **A build ID recorded** at the start and end of each session, and a request to pause deployments during it.
- **Synthetic data only**, with stop rules if real data appears.
- **Reversible changes only.** Any change to access, grants or roles is rehearsed first, announced with the time, and restored and confirmed before the session ends.
- **No change that can affect other users** without written agreement and a tested rollback. If a grant can be removed only for everyone, test it in a non-production environment.
- **Prompts designed around the model.** Content filters can block credential and private-address prompts. A refusal by the model is not a control result, so such checks should use a direct tool call or a test route.
- **Logs requested at the start**, for a stated window, with raw records where possible (see the [log evidence request](../../templates/log-evidence-request-template.md)).

## Where red teaming fits

Red teaming is an open-ended attempt to break the system the way an attacker would, usually against a goal such as "reach another user's data without being noticed". It also tests whether the organization would detect and respond. It is different from scripted control verification, and it makes most sense when:

- the controls are stable, so it does not rediscover issues the scripted tests already found;
- logging and detection exist, so detection can be measured;
- the scope is frozen for the exercise; and
- known findings have been fixed.

For a platform approaching a broad rollout, that usually suggests two points:

- **A short, focused pass after remediation and before rollout**, aimed where one failure exposes everyone: prompt injection through uploads, the sandbox boundary, tool and MCP grants, and the ownership check that keeps users apart.
- **Recurring passes after rollout**, and again after major changes such as a new model, new tools, enterprise data connectivity or multi-agent features.

A readiness assessment is not an adversarial exercise, and should not be scoped or reported as one. A red team needs its own rules of engagement, authorization and a defined stop contact. Method: [Security Red Teaming Guide](../security-red-teaming/testing-guide.md).

## Describing the work in the report

- **Label it accurately.** For example: "Pre-release control verification, performed in the production environment with synthetic data." Do not call it a penetration test or a red team.
- **Build.** State the build for each test, and where a result depends on code or configuration taken from a different build.
- **Coverage.** Tag every control point as tested, partly tested or not tested, with the reason — for example, a control that could not be exercised without affecting other users, a check the model refused to run, or a test that did not fit in the time available.
- **Evidence.** Say which results rest on screenshots, which on logs, and which logs came from the platform team's own tools. Request raw records for any finding that matters.
- **Conclusions.** Limit them to the observed builds and the evidence available, and state what an adversarial pass should cover next.

## Related artifacts

- [Over-the-Shoulder Testing Operating Model](over-the-shoulder-testing.md)
- [Platform Isolation and Containment Testing Guide](../platform-isolation/testing-guide.md)
- [Regression Testing Guide](../regression-testing/testing-guide.md)
- [Security Red Teaming Guide](../security-red-teaming/testing-guide.md)
- [AI Monitoring Plan template](../../templates/monitoring-plan-template.md)
- [Findings Report template](../../templates/findings-report-template.md)
