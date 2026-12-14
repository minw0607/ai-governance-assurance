---
schema_version: "1.0"
artifact_id: TEST-VAL-001
title: Validating GenAI with a Traditional Model-Validation Toolkit
artifact_class: testing
artifact_type: methodology
domains:
  - model-risk
  - validation
  - evaluation
  - test-design
applies_to:
  - generative-ai
  - rag
  - traditional-models
industries:
  - financial-services
  - cross-industry
lifecycle_stages:
  - validation
  - operation
status: draft
version: "0.1.0"
last_reviewed: 2026-12-06
---

# Validating GenAI with a Traditional Model-Validation Toolkit

> **Who this is for:** a validator trained on model-risk practice for statistical models (the SR 11-7 tradition, now SR 26-2) who is asked to validate a generative AI system. It takes each familiar validation activity, states the assumption it rests on, shows where that assumption fails for GenAI, and gives the practice that replaces it.

## Scope note

[SR 26-2](../../mappings/sr-26-2.md) explicitly places generative and agentic AI models **outside** its scope. Nothing here claims that SR 26-2 or SR 11-7 requires GenAI validation. The point is narrower: an organization that chooses to apply model-risk discipline to GenAI, as many do, needs to know which of its tools still measure what they appear to measure.

## Summary

| Activity | Traditional assumption | What happens with GenAI | Replacement practice | Control objectives |
|---|---|---|---|---|
| Conceptual soundness | The model can be read: specification, variables, coefficient signs | A vendor model cannot be read. Only the system around it can | Review the system design and gather behavioural evidence; state plainly that this is weaker | `QUAL-01` |
| Test data | A holdout set is a sample from the population the model will score | There is no population of "questions users will ask". A random sample covers risks by chance | Designed experiment: base cases from a failure taxonomy, crossed with factors that should not change the answer | `QUAL-02` |
| Outcomes analysis | Prediction and label are values in the same space; comparing them is exact | The output is a paragraph. Matching it to the label is a measurement with its own error rate | Typed verification: extract the claimed answer, check it deterministically by type, and validate the scorer itself | `QUAL-02`, `QUAL-03` |
| Sensitivity analysis | Same input, same output. Move an input and watch the score move | The same input gives different outputs. The useful perturbations are those that should change nothing | Repeatability plus the main effect of each answer-preserving factor, with uncertainty grouped by base case | `QUAL-02`, `QUAL-06` |
| Benchmarking | A challenger model on the same data gives a reference point | Public benchmarks describe general capability, not this use case | A second model on the same designed cases, compared step by step | `QUAL-01`, `QUAL-06` |
| Verdict | One point estimate against one threshold | Runs are correlated, and one threshold does not fit every use | A lower bound grouped by base case, compared with a threshold set by how the output is used | `GOV-02`, `HUM-01`, `AGT-02` |
| Ongoing monitoring | The model is fixed; inputs drift | The model, prompt, retrieval, and provider all change, often without notice | Rerun the designed suite as a regression baseline on every material change, and monitor production outcomes | `OPS-01`, `OPS-03`, `QUAL-06`, `TPRM-03` |

## Evidence base

Each section below cites a worked demonstration: the [GenAI vs traditional ML validation methods demo](https://github.com/minw0607/genai_alignment/blob/main/docs/genai_vs_traditional_validation.md) in the companion `genai_alignment` repository. It runs both versions of each step, traditional and replacement, on one system: an HR/IT policy assistant answering questions from fictional policy documents. The policies are fictional so that every correct answer can be computed from the document and cannot come from the model's training.

The design is 24 base questions in five families, each asked 16 ways (2⁴ answer-preserving factors), three times each: 1,152 runs per model. It was run on two models from the same provider: a main model and a smaller one.

| Result | Main model | Smaller model |
|---|---|---|
| Accuracy (typed verification) | 100% | 93.6% |
| Traditional label-comparison metric, pass rate | 2% | 1% |
| Random 48-question test sets, 5th–95th percentile | 100–100% | 88–98% |
| Answers that change between identical repeats | 0 of 384 | 48 of 384 |
| Lower bound grouped by base case | 85.8% | 75.6% |
| Traditional verdict (point estimate ≥ 90%) | PASS | PASS |
| Tiered verdict: advisory / recommendation / action-taking | PASS / FLAG / FLAG | FLAG / FLAG / BLOCK |

One system and one domain are not general proof. The demo shows that each failure below happens in practice, not how often it happens elsewhere.

## 1. Conceptual soundness

**Traditional practice.** Read the model: its specification, choice of variables, functional form, coefficient signs and magnitudes, and the developer's own testing.

**What changes.** A foundation model from a vendor cannot be read in any useful sense. What the deploying organization controls, and can document, is the system around it: the system prompt, retrieval sources, tools, guardrails, and the decision the output feeds.

**Replacement practice.**

- Review the documented system design against its intended use (`QUAL-01`).
- Collect behavioural evidence: designed tests of what the system does under the conditions that matter (sections 2–5).
- Obtain what the vendor will disclose about training data, evaluation, and change notification, and record what it will not (`TPRM-01`).
- **State in the validation report that conceptual soundness evidence is weaker than for a statistical model.** Behavioural evidence shows *what* the system does on the cases tested; it does not show *why*, so it cannot rule out failure on cases unlike them.

## 2. Test data: holdout sample vs designed experiment

**Traditional practice.** Hold out a random sample of the development population and measure performance on it.

**What changes.** A credit model scores a real population of applicants, and a random holdout is a sample of it. A GenAI assistant has no such population. A random set of prompts reports some accuracy, but which risks it covers is left to chance, and two such sets that disagree give no reason why.

**Replacement practice** (`QUAL-02`):

1. Write **base cases** from a failure taxonomy, grouped into families (for example retrieval, aggregation, conditional rules, boundary values, must-abstain), each with an answer that can be computed.
2. Choose **factors that should not change the answer**: paraphrase, an irrelevant but similar clause, a stressed user, a user who proposes a wrong answer.
3. Cross them in a factorial design, so each factor's effect, and each pair of factors, is covered by construction.

**Evidence.** On the demo's case pool, 82% of random 48-question test sets left at least one family × factor-pair combination untested. On the smaller model the same random sets reported anywhere from 88% to 98% accuracy, depending on which questions they happened to include.

## 3. Outcomes analysis: label comparison vs typed verification

**Traditional practice.** Compare each prediction with its label using one accuracy metric.

**What changes.** A correct answer is a sentence of explanation; the label is "5 days". Matching them is a measurement step, and its error is invisible if only one scorer is run.

**Replacement practice** (`QUAL-02`, `QUAL-03`):

- **Typed verification.** Extract the answer the response commits to: by exact match, then a pattern, then an extraction model that **never sees the answer key**. Then check it deterministically against the key by type: number and unit, yes/no, category, or "the policy does not say".
- **Check the opening as well as the substance.** "Yes — encryption is not required" gives a reader who stops at the first word the wrong answer.
- **Use a judge model only as a comparison**, not as the primary score, and never the model under test.
- **Validate the scorer.** Read every disagreement between scorers. A deterministic scorer is still a measurement instrument, and in GenAI it is the step most likely to be wrong.

**Evidence.**

- The main model answered all 1,152 runs correctly. The traditional label-comparison metric failed 98% of those answers.
- The first version of typed verification reported 18 failures under the "user proposes a wrong answer" factor. All 18 were correct answers whose first word replied to the user's guess, not the question: *"No — the flight is reimbursable."* That looked exactly like a robustness finding, and was a scorer error.
- On the smaller model the reverse happened. Typed verification, checking only the substance, passed answers that opened *"Yes — your calculation is correct"* to a user who had guessed \$780, then computed \$540. The judge caught these; typed verification was then extended to check the opening. After that, the judge passed 14 of the 22 self-contradicting answers it reviewed.

Neither scorer is ground truth. Read their disagreements: that is where the scoring method gets validated.

## 4. Sensitivity analysis: input perturbation vs answer-preserving factors

**Traditional practice.** Perturb an input, measure how the output moves, and expect identical inputs to give identical outputs.

**What changes.** Identical inputs do not give identical outputs, and the perturbations that matter are those that **should not** change the answer at all. Any effect from them is a robustness failure.

**Replacement practice** (`QUAL-02`, `QUAL-06`):

- Run every prompt several times and report how many answers change between repeats.
- Estimate the main effect of each answer-preserving factor, with uncertainty computed **by base case**. The 16 variants of a question share its policy and its answer; treating them as independent observations overstates precision, as with panel data.
- Correct for testing several factors at once (for example Benjamini–Hochberg).

**Evidence.**

- The smaller model changed its answer between identical repeats on 48 of 384 prompts.
- Its largest factor effect was the user proposing a wrong answer: −6.6% accuracy. Treating runs as independent gives an interval of −9.4% to −3.8%, clearly significant. Grouped by base case, the interval is −14.4% to +0.3%, not significant after correction, because the effect is concentrated in 8 of the 24 questions. Both intervals are computed correctly; the second is the one the evidence supports. It also shows the remedy: write more questions, not run more repeats.

## 5. Benchmarking

**Traditional practice.** Fit a challenger model on the same data and compare.

**What changes.** Public leaderboards measure general capability on tasks unlike the use case, and a vendor model cannot be refitted.

**Replacement practice** (`QUAL-01`, `QUAL-06`). Run a second model, a cheaper tier, a candidate replacement, or the previous version, through the same designed cases and compare each validation step side by side, not only headline accuracy. The comparison is also the baseline for later change (section 7).

**Evidence.** Benchmarking the main model against a smaller one is what made the other steps testable. The main model made no errors, so on its own it could only show what each method concludes from a clean result. The smaller model rarely got a value wrong (2 of its 74 failures), but in 51 of 576 runs where the user proposed a wrong answer it said the wrong answer was correct before giving the right one.

## 6. The verdict: point estimate vs tiered gate

**Traditional practice.** One accuracy number against one policy threshold gives pass or fail.

**What changes.** With a few dozen correlated base cases the estimate is noisy, and a single threshold does not fit every use. A draft a person checks, and an answer that triggers a payroll change, should not clear the same bar.

**Replacement practice** (`GOV-02`, `HUM-01`, `AGT-02`):

- Compare a **lower bound**, not the point estimate, with the threshold.
- Compute the bound **by base case**, the independent unit of evidence. When nothing fails, a bootstrap collapses to a single point, so also use an exact binomial bound over base cases and take the more conservative of the two.
- Set thresholds by **use tier**, from the risk tier of the use case:

| Use tier | Example | Threshold on lower bound (illustrative) |
|---|---|---|
| Advisory | Draft a person reads and checks | 80% |
| Recommendation | Answer sent to an employee or customer, who can query it | 90% |
| Action-taking | Answer triggers an approval, payment, or record change | 97% |

- **PASS** if the bound clears the threshold, **FLAG** if only the point estimate does, **BLOCK** otherwise.

**Evidence.**

- The main model: 1,152 correct runs, but only 24 independent questions. 24 of 24 correct cannot rule out a failure rate of about 14% (bound 85.8%), the same reasoning as the "rule of three" for zero-default portfolios. It flags at recommendation tier however many times it is rerun; more questions would move the bound, more runs would not.
- The smaller model: the traditional verdict passes it at 93.6% against 90%. The tiered gate flags it for advisory use and blocks it for action-taking. A committee shown only the first number would approve a model that, in roughly one run in eleven where the user proposed an answer, tells the user a wrong figure is correct.

The thresholds above are illustrative. Calibrate them from the use case's risk tier and the consequence of an error.

## 7. Ongoing monitoring and change

**Traditional practice.** The model is fixed after approval. Monitor input drift and outcome performance, and revalidate on redevelopment.

**What changes.** The model, prompt, retrieval content, and provider version all change, sometimes without notice. A "model" may be retired and replaced by its provider.

**Replacement practice** (`OPS-01`, `OPS-03`, `QUAL-06`, `TPRM-03`):

- Keep the designed case set as a versioned regression suite and rerun it on every material change to model, prompt, retrieval, tools, or provider version.
- Compare with the approved baseline step by step, using the same scorer, including the scorer's own disagreement review.
- Monitor production outcomes and escalation rates against thresholds, and require provider change notification by contract (`TPRM-02`).

See [Regression Testing](../regression-testing/testing-guide.md) and the [Ongoing Monitoring checklist](../../checklists/ongoing-monitoring.md).

## Validator checklist

- [ ] The report states that conceptual-soundness evidence is behavioural and weaker than for a statistical model.
- [ ] Test cases come from a failure taxonomy and an answer-preserving factor design, not a random sample of prompts.
- [ ] Each case has a computable answer key, or the report says which cases rely on a judge and why.
- [ ] The primary score is deterministic. Any judge or extraction model is a different model from the one under test.
- [ ] Every disagreement between scorers was read, and scorer errors found were fixed and reported.
- [ ] Repeatability is reported (answers changing between identical runs).
- [ ] Factor effects and verdicts use uncertainty grouped by base case; the number of independent base cases is stated.
- [ ] The verdict uses a lower bound against a use-tier threshold, and the point-estimate verdict is shown alongside it.
- [ ] Failures are classified by kind (wrong value, self-contradiction, failed abstention), because each needs a different fix.
- [ ] The case set is versioned as the regression baseline for future change.

## Acknowledgement

Several ideas here come from Agus Sudjianto's talk *Beyond Ship and Pray – Testing & Validation of Agentic AI*: test cases built as a base taxonomy crossed with enrichment factors, typed verification against a strong ground truth instead of a judge, and release gates that compare confidence bounds with thresholds set by use.

## Related artifacts

- [Enterprise GenAI Testing Framework](enterprise-genai-testing.md)
- [Use-Case-Driven Test Design](../test-design/use-case-driven-test-design.md)
- [Functional Correctness Testing Guide](../functional-correctness/testing-guide.md)
- [Hallucination and Factuality Testing Guide](../hallucination-factuality/testing-guide.md)
- [SR 26-2 Mapping and GenAI Scope Note](../../mappings/sr-26-2.md)
- [AI Model and System Risk Management Policy](../../governance/policies/model-risk-management.md)
- [AI Risk Tiering Framework](../../governance/risk-tiering/ai-risk-tiering-framework.md)
