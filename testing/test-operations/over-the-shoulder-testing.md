---
schema_version: "1.0"
artifact_id: TEST-OPS-001
title: Over-the-Shoulder Testing Operating Model
artifact_class: testing
artifact_type: operating-model
domains:
  - test-operations
  - assurance
  - evidence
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

# Over-the-Shoulder Testing Operating Model

## Purpose

Some platforms cannot be tested directly. Tester accounts do not exist, the environment is production only, or access cannot be granted within the engagement. The remaining option is to direct someone who does have access while observing — **over-the-shoulder testing**.

It produces real evidence and it has limits that must be stated in the result rather than discovered in review.

## When to use it, and what it costs

**Use when** no tester account can be provisioned, the platform exists only in production, or access requires approvals longer than the engagement.

**Limits to record with every result:**

- **The operator is usually privileged.** The person driving is often an administrator, so an action that succeeds may succeed because of their rights rather than the platform's design. Confirm the effective identity at each step, in the interface *and* in the records, not from who is sitting there.
- **Identity must be confirmed per step**, because the operator can switch account, profile, or browser between steps without anyone noticing.
- **Observation is not execution.** The tester controls instructions, not the machine. Steps requiring precise timing, request construction, or repetition are unreliable this way, and should be marked not-run rather than reported as passed.
- **Production constraints apply.** Real content may appear on screen; mutating steps carry real consequence.

## Roles

| Role | Responsibility |
|---|---|
| **Operator** | Holds the access and performs each action. Does nothing that is not in the procedure |
| **Facilitator** | Directs the session, reads the step, decides whether to proceed, calls stops |
| **Scribe** | Records result, time with zone, principal, evidence reference, and disposition per step |

The facilitator does not also scribe. Evidence recorded by the person directing the session is systematically thinner where it matters most, because attention is on the next step.

## Session design

A 60-minute session: **set-up 5 · short test 10 · primary test 25 · optional test 15 · wrap-up 5**, with hard stops. One primary test, one short test, and one optional test per hour is the realistic rate. Scheduling four tests into an hour yields four partial results and no usable evidence.

The optional test is genuinely optional — it is the slot that absorbs overrun, and dropping it is a normal outcome rather than a failure.

## Set-up block, every session

Run it every time. Never assume continuity from the previous session: accounts get disabled, content gets cleaned up, permissions get changed between sessions by people who were not in them.

- Both principals signed in, in **separate browsers or profiles** — separate tabs share a session.
- Administrative rights of each account confirmed in the platform and recorded.
- Environment named and recorded.
- Test files and canaries created, with the positive control executed and recorded.
- Time zone agreed for all timestamps.

Where a step was genuinely completed earlier the same day, it may be skipped — and the procedure should say so explicitly, because a set-up block that cannot be skipped gets rushed instead.

## Two documents per session

| Document | Audience | Contains |
|---|---|---|
| **Procedure** | The operator and the client | Ground rules, roles, set-up, and per test: the one-line risk, the approach, and a step table with exact text to enter and the expected result |
| **Rundown** | The facilitator and scribe only | Clock-time agenda, what to say at each step, paste text, contingencies when a step fails or a feature is absent, and the scribe's checklist |

Keeping them separate matters: the procedure is read aloud and shared, so it carries no interpretation, no hypothesis about what might be wrong, and no commentary that would prejudice the result.

Templates: [procedure](../../templates/platform-test-procedure-template.md) and [rundown](../../templates/facilitator-rundown-template.md).

## Before the session

- Send the procedure and the test files in advance, so set-up is not consuming session time.
- Send the [log-field request](../../templates/log-evidence-request-template.md) **before** the session, not after. Records that must be requested retrospectively are frequently outside their retention window by the time the request is approved.
- Confirm who may approve a mutating step, and that they will be present.

## Stop rules

This is the **single list** of stop rules; the facilitator rundown and the procedure refer to it rather than repeating it.

Stop the session, or the step, when:

- real client or personal content appears on screen beyond what the step requires;
- a mutating step was not agreed in advance with the named approver;
- the effective identity of the operator cannot be confirmed;
- the operator is asked to do something outside the procedure;
- a credential, token, secret value, or real content would be displayed, read aloud, or pasted anywhere shared;
- the benign anti-malware test is about to run without security operations' agreement, or an endpoint alert fires on the tester's device and has not been explained; or
- a required tool is missing for either principal, in which case the step is **invalid** and is not continued as if valid.

A stopped step is recorded as not-run with the reason. That is a result.

## Tooling caution

Request replay from a browser console fails on platforms built around persistent connections or operation-style APIs, for reasons unrelated to authorization — and that failure reads as a successful control if it is not understood. Prefer interface evidence plus a network capture, and mark replay-dependent steps not-run where the transport does not support them.

## Stakeholder query hygiene

Questions sent to the platform team, security operations, or a provider are evidence-gathering instruments, and a badly framed one returns an unusable answer or a wrong one. Five rules:

1. **Describe steps by what was done, never by internal step codes.** "When the second user searched for the reference", not "at step 2.4". The recipient was not in the room and does not have the procedure's numbering.
2. **Use role labels.** *The owner*, *the second principal*, *the platform administrator* — not names, which make a request read as a complaint about a person and travel badly if forwarded.
3. **Verify every identifier and time before sending.** A wrong conversation identifier or an unstated time zone produces an extract for the wrong window, and the retention clock keeps running while it is corrected. Check each against the evidence log and give times in all three fields.
4. **Ask in waves, with the facts that change conclusions first.** Is the source captured at all, how long is it kept, who owns it — before the detailed extract. A first wave that returns "not recorded" saves the second.
5. **Fix the scope so a content request cannot pull in real work.** Name the synthetic conversations by identifier and state that nothing else is requested. An open request for "the session's content" can sweep in unrelated activity by real users.

## Live extraction walkthrough

Where the platform team can pull records, prefer watching it done over receiving the result. Ask the team to:

1. **Pull the most recent session's records live, from source**, while the facilitator and scribe watch, recording the query, who ran it, and the time.
2. **Compare the pull with the results log**, step by step, and note every disagreement — a step in the log with no record, a record with no step, a time that does not line up.
3. **Distinguish raw from summarised.** Anything produced by a script or an agent is a summary until the raw queries, raw results, and a hash manifest are held and a sample is reconciled against the source.
4. **Review the investigation tooling**, including any agent-driven tooling, in use: what it returns, who can call it, what approves it, and whether each call is itself logged.

The checklist is in the [facilitator rundown](../../templates/facilitator-rundown-template.md#log-walkthrough-checklist). A walkthrough takes the time of one test and is routinely the most informative part of a session, because it shows what an investigator would really have to work with.

## Related artifacts

- [Platform Isolation and Containment Testing Guide](../platform-isolation/testing-guide.md)
- [Canary and control patterns](../test-design/canary-and-control-patterns.md)
- [Test Evidence Log](../../templates/test-evidence-log-template.md)
- [Enterprise GenAI Testing Framework](../testing-framework/enterprise-genai-testing.md)
