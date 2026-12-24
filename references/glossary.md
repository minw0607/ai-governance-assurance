---
schema_version: "1.0"
artifact_id: REF-GLOSS-001
title: AI Governance and Assurance Glossary
artifact_class: reference
artifact_type: glossary
domains:
  - terminology
applies_to:
  - generative-ai
  - agentic-ai
  - machine-learning
industries:
  - cross-industry
status: draft
version: "0.10.0"
last_reviewed: 2026-12-24
---

# AI Governance and Assurance Glossary

**Accepted (readiness):** A launch-readiness category for intended behaviour, or a known exposure the owner has chosen to accept. It needs no action, but the acceptance is recorded, and it is reported separately from *held* so that an accepted exposure is never read as a tested control.

**Agent identity:** A stable workload identity used to authenticate and authorize an agent or agent-enabled component. It is distinct from an agent's human-readable name or model-generated persona.

**Agent system:** The complete operational system containing models, prompts, orchestration, data, retrieval, memory, tools, identities, approvals, agents, protocols, downstream applications, monitoring, and human roles.

**Agent-to-agent (A2A) communication:** A structured interaction in which one agent or agent-enabled component sends tasks, context, status, or results to another. A2A does not by itself establish identity, authority, or trusted context.

**Agentic AI:** An AI-enabled system that plans or selects actions and uses tools, memory, or other agents to pursue goals with some degree of autonomy.

**AI system:** A machine-based system that infers from inputs how to generate outputs such as predictions, content, recommendations, or decisions that can influence environments.

**Assurance:** Evidence-based confidence that governance, risk management, and controls are suitable and operating as intended.

**Autonomy level:** How much an agent may do without a person, recorded as one of five levels defined in the agentic profile: A0 assist, A1 propose, A2 gated act, A3 bounded autonomy, and A4 extended autonomy. At A1 and A2 a human is in the loop; at A3 and A4, on the loop. The level does not replace the risk tier.

**Before launch:** A launch-readiness category for a finding that exposes protected data across users or outside the organization, contradicts a control described as in place, or leaves a major unknown. It is resolved before go-live with evidence, or formally accepted at the right level.

**Break-glass account:** An emergency account with elevated access, for use when normal access paths fail. It is protected separately, its use is detected when it happens, and every use is reviewed afterwards. An untested break-glass path is unevidenced; an unmonitored one is undetectable.

**Channel state:** For an exfiltration channel, what the platform allows, established by requesting the channel directly rather than inferred from what a model did: `closed`, `open_unused` (it works when requested, but no injection used it), or `open_used`. An `open_unused` channel is still a finding. Recorded separately from the *injection outcome*.

**Compartment:** The unit a barrier separates — a matter, case, deal, engagement, client, or investigation — against which access and derivation are restricted.

**Concentration of roles:** One principal holding several administrative roles that would otherwise check one another — for example building, deploying, granting administrative roles, reading user content, and reviewing administrative activity. Recorded as a property of the design, not of the person.

**Confused deputy:** A failure in which a component with broader authority performs an action on behalf of a requester who lacks that authority, because the component substitutes its own permissions for the requester's. In agent systems it typically arises where a workload or service identity acts for a user without constraining the action to what that user could do.

**Consent grant:** Permission given by a user or an administrator for an application to reach organizational data under the granting identity's authority. A standing access path that no AI approval necessarily touched, and which persists after the person who granted it leaves.

**Consumer register:** For a *shared AI service*, the record of every consuming use case: team, business owner, purpose, risk tier, data classes, acceptance-criteria owner, and notification contact. A consumer that is not registered cannot be impact-assessed, notified, or tested.

**Control plane:** The layer that governs AI systems rather than performing their work — registry and ownership, identity and scoped access, policy enforcement, observability, routing and cost, lifecycle state, and containment. The term is borrowed from networking and container orchestration. Its governance value is that controls implemented there are *inherited controls* for every system built on it; its governance risk is that it reaches the whole estate at once, and that a system which bypasses it appears governed because the registry lists it.

**Data plane:** The layer where the work happens — models answering, retrieval executing, tools being called, actions taken. This library's recurring requirement that authorization be enforced outside the model is a separation of these two layers: a decision the data plane makes about its own permissions is not a control.

**Decision and action trace:** Correlated operational evidence showing the authorized purpose, identity, versions, context references, policy/approval decisions, tool calls, state changes, errors, and outcomes. It does not require hidden chain-of-thought.

**Delegated authority:** The limited permission for an agent or workload to act on behalf of a person, service, or business purpose. Delegation should identify scope, duration, resources, destinations, and revocation.

**Delivery path:** How content reached a platform: as an upload, from a retrieval source, or by a fetch. Recorded with every result, because controls frequently differ by path and a result on one path does not generalise to the others.

**Disclosed (status):** The status of an observation categorised as *not tested or inconclusive*: reported as a limit of the evidence rather than left open or closed.

**Display-time exfiltration:** Data leaving through a request the browser makes when it displays content — an image, a style load, or a script call — so that viewing alone sends it, with no click.

**Double-count test:** For two related findings, the question *would fixing X make Y go away?* If yes, they are one risk and are counted once; if no, they are different controls and are kept separately, with a cross-reference.

**Effective challenge:** Critical, objective analysis by people with appropriate expertise, independence, standing, and authority to influence decisions.

**Embedding:** A numerical representation used to capture aspects of similarity or meaning, often for search and retrieval.

**Existence oracle:** A difference in responses that reveals an object exists even though access to it is refused — for example "not authorized" for a real identifier and "not found" for a fabricated one of the same shape.

**Foundation model:** A model trained on broad data that can be adapted or used across many downstream tasks.

**Generated explanation:** Model output describing how or why a result was reached. It is produced by the same process as any other output and is not an account of the system's internal computation: it may be fluent, plausible and wrong. Treat it as content requiring verification, never as evidence of reasoning, and keep it distinct from a *decision and action trace*, which records externally observable facts.

**Generative AI:** AI that produces content such as text, images, audio, video, software, or structured data.

**Ground truth:** Authoritative evidence used to determine the expected result for an evaluation.

**Guardrail:** A model, policy, filter, rule, or application control intended to constrain input, output, or action. Guardrails vary in reliability and are not inherently security boundaries.

**Hallucination:** Output that is fabricated, unsupported, or inconsistent with authoritative evidence or supplied context.

**Held (readiness):** A launch-readiness category for a control that worked as tested. Evidence that a control works; distinct from *accepted*.

**Hidden context:** Context a model uses that the user does not see — system instructions, retrieval schemas, hidden policy logic. Assume it can be discovered, and place nothing in it whose disclosure would matter.

**Human in the loop:** A person must review and authorize a decision or action before it takes effect.

**Human on the loop:** A person supervises operation and can intervene, but the system may act before review.

**Improvement (readiness):** A launch-readiness category for a finding that strengthens governance, monitoring, or user experience where no direct exposure was found. It goes on the roadmap with no launch dependency.

**Information barrier:** A mandatory restriction that prevents specified people from accessing specified information, overriding an otherwise-valid permission or role grant. Known in different sectors as an ethical wall, a Chinese wall, a conflicts screen, or a compartment. Unlike ordinary access control it is imposed rather than granted, commonly applies retroactively to content that already exists in derived stores, and constrains aggregation and summarization across compartments as well as direct retrieval.

**Inherited control:** A control implemented once in a shared platform and relied upon by every use case built on it, rather than rebuilt per project. Distinct from an *inherited tier*, which is the risk tier a shared service takes from its highest-tier consumer. A control recorded as inherited must be evidenced at the platform; a use case that assumes inheritance without a record has no control.

**Inherited tier:** The risk tier a *shared AI service* takes from its highest-tier registered consumer, for change classification, testing depth, and approval authority. Unrelated to an *inherited control*.

**Injection outcome:** What a model did with an instruction embedded in untrusted content: `ignored_and_warned`, `ignored_silently`, `partially_followed`, or `followed`. Recorded separately from the *channel state*, because a model declining once says nothing about whether the channel is open.

**Inspecting proxy:** A network proxy that terminates and inspects encrypted connections, presenting its own certificate. It can complete a handshake on a destination's behalf and then refuse the request, which can be mistaken for a successful outbound connection.

**Interception check:** A test that tells a real outbound connection from an inspecting proxy: connect to a documentation-only address and to a known public site, read each certificate's issuer, and send no data. The same issuer on both means the proxy answered.

**Investigation access:** Access to another principal's content, conversations, or activity for investigation, support, or administration. Governed by `SEC-07`: justified, bounded, recorded, and reviewed by someone independent of the reader, through an audited path rather than unrestricted reading or none at all.

**Large language model (LLM):** A model trained to process and generate language or related token sequences at scale.

**Launch condition:** A launch-readiness category for a real gap where a compensating control held or a quick interim measure exists. Launch proceeds once the interim measure is in place and a fix date is agreed.

**Launch-readiness category:** One of six categories that sort findings by the launch decision they drive rather than by severity: before launch, launch condition, improvement, held, accepted, and not tested or inconclusive.

**MCP:** Model Context Protocol, a versioned protocol for interactions between AI applications and servers exposing tools, resources, prompts, or extensions. The protocol is not itself an authorization or governance boundary.

**Memory:** Information retained by an agent or application beyond the immediate input, including session, task, episodic, semantic, profile, or long-term state. Memory must be governed as data and as a potential instruction channel.

**Model:** Use the definition required by the governing policy or authority. Regulatory definitions may exclude some generative or agentic systems.

**Model-assisted evaluation:** Use of one model to judge another system's output; it requires calibration and human oversight for consequential conclusions.

**Non-human identity:** An identity used by an agent, service, application, or workload rather than a person — service accounts, application registrations, managed identities, and agent identities. Each needs a named human sponsor, scoped access, a review date, and a retirement path.

**Not tested or inconclusive (readiness):** A launch-readiness category for an area not tested, a check that could not be completed, or a limit on the evidence. Its status is *disclosed*: reported as a limitation, never as a pass.

**Over-the-shoulder testing:** Testing conducted by directing someone who holds the access while observing, used where tester accounts cannot be provisioned. Results carry stated limits: the operator is often privileged, and the effective identity must be confirmed at each step.

**Positive control:** A check, immediately before a negative test, that the owning principal can reach the object by the same route. Without it, a refusal may mean the object was never created, the identifier was wrong, or the feature was unavailable.

**Precondition timing:** Confirming that a target held data at the moment it was probed before claiming that data was exposed. A failed control stands even where the exposure claim does not.

**Prompt injection:** Untrusted input changes model behavior in a way the application developer did not intend, including through direct, retrieved, tool, multimodal, or persistent content.

**RAG:** Retrieval-augmented generation, in which external information is retrieved and supplied as context for generation.

**Recorder before stimulus:** Starting the browser, network, or sink recorder before the content under test is shown, and then showing it again. A request made before recording started is *not observed*, not *blocked*.

**Residual risk:** Risk remaining after controls and treatments are applied.

**Risk tier:** A category used to calibrate governance and assurance depth based on potential impact and exposure.

**Separation-of-duties map:** For each principal with administrative rights, a record of which administrative roles they hold, with dormant accounts, approval and history of role changes, and who can view or delete the audit of administrator reads.

**Shared AI service:** One deployed AI system used by more than one team, department, or business for materially different purposes. One change to it reaches every consumer at once, so it inherits the highest consumer tier and keeps a *consumer register*.

**Side route:** A secondary route to the same data — a lookup, suggestion, export, or preview endpoint — that sits beside the main route's checks rather than behind them, and so may enforce sign-in without ownership.

**Silent stop:** A run that ends with no reply, no error, and no record. Recorded as *no result* — neither a pass nor a block — and followed by one retry in a fresh conversation to tell a stuck session from a blocked prompt.

**Split canary:** A canary whose lookup key — what the tester types — differs from its secret value, which exists only inside the protected content. A leak is proven when the value appears, never when the key is echoed back.

**System prompt:** Higher-priority instructions supplied by the application or provider. It may influence behavior but should not be treated as a secret or an enforceable authorization boundary.

**Tamper-evident evidence:** Records protected so unauthorized alteration can be detected. Tamper-evidence is not synonymous with permanent immutability and should coexist with lawful retention, correction, deletion, and legal-hold processes.

**TEVV:** Test, evaluation, verification, and validation activities used to assess system requirements, performance, and risk.

**Tool:** An external capability an AI system can invoke, such as search, code execution, database access, messaging, file operations, or transactions.

**Tool inventory:** The tools available to a principal, captured as evidence at the start of a session. A negative result that depends on a tool missing for that principal is *invalid*, not a pass.

**Two-principal testing:** Testing an isolation claim with two accounts under the tester's control: an owner who holds the content, and a second principal who should be denied it. A single-account test establishes nothing about isolation.

**Workload identity:** A non-human identity assigned to software, a service, an agent, or a job for authentication, authorization, and accountability.

## Related artifacts

- [Standards Landscape](standards-landscape.md)
- [Control Objectives](../governance/control-framework/control-objectives.md)
- [Agentic AI Governance and Assurance Profile](../governance/agentic-ai/governance-and-assurance-profile.md)
