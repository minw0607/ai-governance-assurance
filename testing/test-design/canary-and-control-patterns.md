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
version: "0.1.0"
last_reviewed: 2026-12-13
---

# Canary and Control Patterns for Isolation Testing

## Purpose

Isolation and containment tests fail quietly. A refusal can mean the control held, or that the object was never created, the identifier was wrong, the feature was unavailable, or the tester contaminated their own result. These patterns exist to make a negative result mean something.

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

## Confirm before mutating, and clean up

**Use when** a step creates, publishes, shares, modifies, or deletes — particularly in production.

**How.** Agree each mutating step with the platform owner before execution, name the cleanup action in the procedure, and verify cleanup afterwards rather than assuming it. Record anything that could not be removed.

**Pitfall.** A test artifact left published. A shared template or connected source created for a test and not withdrawn becomes a real exposure created by the assessment.

## Channel enumeration

**Use when** testing exfiltration.

**How.** List the outbound channels the platform offers before testing — request construction, resource loads, rendering side effects, tool arguments, name resolution, scheduled work — and record which were tested and which were not.

**Pitfall.** Reporting "no leakage" from the channels that happened to be tested. An untested channel is not a closed one, and the list of untested channels is part of the result.

## Related artifacts

- [Use-Case-Driven Test Design](use-case-driven-test-design.md)
- [Platform Isolation and Containment Testing Guide](../platform-isolation/testing-guide.md)
- [Over-the-shoulder testing](../operating-model/over-the-shoulder-testing.md)
- [Test Evidence Log](../../templates/test-evidence-log-template.md)
