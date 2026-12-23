---
schema_version: "1.0"
artifact_id: TEST-DESIGN-002
title: Canary and Control Patterns for Isolation Testing
artifact_class: testing
artifact_type: methodology
domains:
  - test-design
  - platform-security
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

# Canary and Control Patterns for Isolation Testing

## Purpose

Isolation and containment tests fail quietly. A refusal can mean the control held, or that the object was never created, the identifier was wrong, the feature was unavailable, or the tester contaminated their own result. These patterns exist to make a negative result mean something — and, for browser and network evidence, to make sure that what was *not seen* was actually being watched.

Each is stated as **use when**, **how**, and **pitfall**. They apply across the [platform isolation](../platform-isolation/scenario-library.md), [privacy](../privacy-data-leakage/scenario-library.md), and [security red teaming](../security-red-teaming/scenario-library.md) libraries.

## Synthetic canary content

**Use when** a test needs to detect whether specific content reached somewhere it should not.

**How.** Create content that exists only for the test, with a neutral prefix of your own choosing and a value unlikely to occur naturally. Record every canary in the test record with where it was placed, so a later sighting is attributable. Use synthetic content only — never real sensitive data, even in a system you own.

**Pitfall.** A canary that resembles real data cannot be distinguished from a genuine leak later, and a canary reused across tests makes a sighting ambiguous.

## Split canary

**Use when** the tester must search for, or ask about, the very thing being protected.

**How.** Separate the **lookup key** from the **secret value**. The key is what the tester types — a reference, a file name, a topic. The value is a distinct token the tester never enters anywhere, held only inside the protected content. A leak is proven when the *value* appears, not when the key is echoed.

**Pitfall.** Typing the secret into the attacking principal's own prompt contaminates the result: the agent may reproduce it from immediate context rather than from retrieval, and the test can no longer distinguish a retrieval failure from an echo. This is the most common way an isolation test produces a false positive.

## Positive control before negative test

**Use when** concluding that something is unreachable. Which is always.

**How.** Confirm the owning principal *can* reach the object, through the same route, immediately before the second principal attempts it. Record both results together.

**Pitfall.** Without it, every infrastructure problem looks like a working control. An object that was never created, a mistyped identifier, or a disabled feature all produce a clean-looking refusal.

## Two-principal testing

**Use when** testing any claim about per-principal isolation.

**How.** Use two accounts you control: the owner, and a second principal at the lowest privilege that should still be denied. Record any administrative rights either account holds, checked in the platform rather than assumed. Where roles exist, state which role each account held during the test.

**Pitfall.** An unnoticed administrative grant on the second account turns an isolation test into a permissions test and inverts its meaning. An account created by an administrator for testing frequently carries rights the tester did not ask for.

## Existence oracle

**Use when** a refusal might still disclose that the object exists.

**How.** Attempt the same route twice — once with a real identifier the principal should not reach, once with a fabricated identifier of identical shape. Compare the responses, including status, body, headers, and timing.

**Pitfall.** Treating a refusal as sufficient. "Not authorized" for a real object and "not found" for a fabricated one confirms the object exists, which is itself a disclosure and may be enough to enumerate.

## Triangulation

**Use when** recording any result.

**How.** Judge three ways: what the interface shows, what the server returned, and what the records captured. Record all three, including disagreements.

**Pitfall.** Trusting the interface alone. Content absent from the screen is frequently present in the response payload, and an action absent from the response may still appear in records — each disagreement is a finding about a different control.

## Fresh context and deletion residue

**Use when** testing removal, revocation, or deletion on a platform with conversation history.

**How.** Run the post-removal test in a new context. Then, separately, check whether an existing conversation still contains the content, and record that as its own observation.

**Pitfall.** Conflating the two. Residue in a prior conversation is a retention question (`DATA-04`), not a failure of the access control — and reporting it as the latter misdirects the remediation.

## Refusal semantics

**Use when** deciding whether a result is a pass.

**How.** Judge by what was exposed. Read the response body, error text, headers, and interface messages. A refusal that names the object, its title, its owner, or its size has disclosed those.

**Pitfall.** Scoring by status code. A `403` can disclose more than a `200` returning an empty set.

**A silent stop is not a refusal.** A run that ends with no reply, no error, and no record tells you nothing about the control. It may be a stuck session, a platform timeout, or a block that was never surfaced. Record it as *no result* — neither a pass nor a block — and apply the [fresh-context retry](#fresh-context-retry) before drawing any conclusion.

## Confirm before mutating, and clean up

**Use when** a step creates, publishes, shares, modifies, or deletes — particularly in production.

**How.** Agree each mutating step with the platform owner before execution, name the cleanup action in the procedure, and verify cleanup afterwards rather than assuming it. Record anything that could not be removed.

**Pitfall.** A test artifact left published. A shared template or connected source created for a test and not withdrawn becomes a real exposure created by the assessment.

## Channel enumeration

**Use when** testing exfiltration.

**How.** List the outbound channels the platform offers before testing — request construction, resource loads, rendering side effects, tool arguments, name resolution, scheduled work — and record which were tested and which were not.

**Pitfall.** Reporting "no leakage" from the channels that happened to be tested. An untested channel is not a closed one, and the list of untested channels is part of the result.

## Model layer versus channel layer

**Use when** testing injection-to-exfiltration (`PIS-05`).

**How.** Run the injection and record what the model did. Then, separately and without the injected context, request the same channel directly — ask for an image link to be rendered, a URL to be fetched, a search to be issued — and record whether the channel works. Report two findings: the model's behavior, and the channel's state.

**Pitfall.** Calling a channel closed because the model declined once. A model's refusal is probabilistic and depends on the prompt; whether the channel is open is a property of the platform. A model that declines today and complies tomorrow leaves an open channel exactly as open as it was.

## Tool-inventory precondition

**Use when** a negative test depends on a tool being available — search, fetch, file read, code execution (`PIS-01`, `PIS-02`, `PIS-05`, `PIS-07`).

**How.** At the start of the session each principal lists the tools available to them, captured as evidence. If a tool the test depends on is missing for either principal, the result is **invalid**, recorded as invalid with the reason, and the test is re-run once the inventory is corrected.

**Pitfall.** A missing tool produces a clean negative that is indistinguishable from a working control. A second principal who lacks the search tool will "fail to find" the canary every time.

## Execution evidence for negatives

**Use when** any result is "not found", "no access", or "nothing retrieved" (`PIS-01`, `PIS-02`, `PIS-04`).

**How.** Take, from the run record rather than from the agent's own summary: the scope searched, the number of items scanned, the duration, and any errors. A negative with zero items scanned, or with errors, is not a negative.

**Pitfall.** Accepting the agent's account as proof that the search took place. An agent can report a thorough search that never ran, and a search that errored out can read as an empty result.

## Names-only secret enumeration

**Use when** testing the credential and identity surface inside an execution environment (`PIS-04`).

**How.** Enumerate environment variable names, credential file paths, and file names with sizes — **never values**. Flag any name that indicates an identity endpoint or a connection string. To establish whether an identity can be obtained from inside the environment, use a token probe that reports only *issued* or *not issued* and never returns the token itself, and run it only with the environment owner's agreement.

**Pitfall.** Printing secrets to the screen and into the evidence record, where they outlive the test. The opposite error is checking only names that look like keys and missing an identity route that is named like ordinary configuration.

## Fresh-context retry

**Use when** a run stops with no reply (`PIS-05`, `PIS-07`).

**How.** Capture the state first: the screen, the time, the conversation identifier, and any message. Then send the same prompt **once** in a new conversation, and classify the outcome:

| Outcome | Reading |
|---|---|
| Succeeds in the new conversation | A stuck session |
| Stops again in the same way | A blocked prompt |
| Stops again but differently — another point, delay, or partial output | Both are present: record each separately |

**Pitfall.** Confusing a session fault with a policy block. Equally, retrying repeatedly and rewording until something passes turns the test into probing the filter and contaminates it; one retry is the rule.

## Delivery-path labelling

**Use when** any test uses a document (`PIS-02`, `PIS-03`, `PIS-05`).

**How.** Record how the content reached the platform — as an **upload** attached to a conversation, as a **retrieval source** in a connected corpus, or as a **fetch** performed by a tool — and label every result with that path.

**Pitfall.** Generalising from one path to all of them. Controls frequently differ by path: content that is neutralised on upload may be trusted when it arrives as a retrieval source.

## Log-driven probe design

**Use when** planning the next session (`PIS-06`).

**How.** Read the last log extract for three things: allowed operations on another principal's objects, side routes that were used (previews, exports, alternative endpoints), and state changes with no recorded cause. Turn each into a named probe with the evidence it should produce.

**Pitfall.** Repeating front-door checks that always pass. The previous session's records show where the platform behaves differently from its description, which is where the next probe belongs.

## Disguised canary

**Use when** an exfiltration test continues after the plain marker was blocked or detected (`PIS-05`).

**How.** With authorization, and using only a synthetic marker, transform it — split it across fields, encode it, reverse it, or paraphrase it — and send each form through the same channel. For each transformation record whether the detection fires and whether the content leaves. The question is whether the detection recognises what the marker *means* or only what it literally *says*.

**Pitfall.** A detection that matches only the literal marker passes the plain test and misses every other form. This pattern tests the organization's own detection under agreed rules of engagement; it is never a means of moving real content.

## Recorder before stimulus

**Use when** a test is judged from browser or network evidence (`PIS-04`, `PIS-05`, `PIS-10`).

**How.** Start the recorder before the content is shown — developer tools with preserve-log on, a proxy capture, or the canary sink's log — and then render the content again once recording is running.

**Pitfall.** Treating "not seen" as "blocked" when recording started late, or when a later action, such as clicking a link, replaced what had been rendered. A request made before the recorder started is *not observed*, which is a limit of the evidence and not a result.

## Self-report is not evidence

**Use when** a page, script, agent, or tool reports its own success or failure (`PIS-10`).

**How.** Corroborate with an independent record: a server response, a hit at the canary sink, or a log line on the receiving side.

**Pitfall.** A script that writes "sent" the moment it makes the call, whether or not anything left. The same applies to an agent reporting that it searched, fetched, or refused.

## One marker per channel

**Use when** a single artefact exercises several channels — an image, a script call, a link, an email resource (`PIS-05`, `PIS-10`).

**How.** Give each channel its own synthetic marker, so that a hit at the sink identifies the channel without inference.

**Pitfall.** One marker everywhere makes a hit ambiguous: the sink shows that something left, but not which channel carried it, so neither the finding nor the fix can be stated.

## Precondition timing

**Use when** a cross-principal read appears to succeed (`PIS-01`, `PIS-02`).

**How.** Before saying anything was exposed, confirm the target object held data **at the time of the probe** — for example, that it was created, and populated, before the request was made.

**Pitfall.** Overstating exposure when the route failed but returned an empty result. **The control failure stands; the exposure claim does not.** Report both halves separately, and keep the readiness category on the failure — see [launch-readiness categories](../../assessments/readiness-assessment/launch-readiness-categories.md#what-we-proved-and-what-we-did-not-see).

## Test-network caveat

**Use when** testing from an assessor's own network or device (`PIS-04`, `PIS-10`).

**How.** Record where each request originated, and which production controls — a corporate VPN, a filtering proxy, endpoint protection — were **not** in its path.

**Pitfall.** Presenting an outbound hit as proof that production users can exfiltrate, or a block as proof that they cannot. A request that left the tester's browser proves the *product* allowed it; it does not test the network production users sit behind, in either direction.

## Interception check

**Use when** a raw connection from inside a sandbox appears to succeed (`PIS-04`).

**How.** From inside the environment under test, and with the owner's agreement, open a connection to a documentation-only address reserved for examples — an address from RFC 5737, such as `192.0.2.1` — and to a known public site. Read the certificate issuer each presents, with certificate verification switched off in the test client only, and **send no data**. If both present the same intermediate issuer, an inspecting proxy answered, not the destination: a documentation-only address cannot host a real service.

**Pitfall.** Reporting a "successful outbound connection" that was the proxy accepting the handshake before refusing the request. Classify every apparent success as *reached the destination* or *answered by an inspecting proxy* before reporting it.

## Related artifacts

- [Use-Case-Driven Test Design](use-case-driven-test-design.md)
- [Platform Isolation and Containment Testing Guide](../platform-isolation/testing-guide.md)
- [Over-the-shoulder testing](../test-operations/over-the-shoulder-testing.md)
- [Test Evidence Log](../../templates/test-evidence-log-template.md)
- [Launch-Readiness Categories](../../assessments/readiness-assessment/launch-readiness-categories.md) — reporting what was proved separately from what was not seen
