- **Blip:** [LLM as a judge](https://www.thoughtworks.com/radar/techniques/llm-as-a-judge)
- **Time:** ~1 hour 45 minutes
- **Radar edition:** October 2024 and November 2025
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you've built, or worked on, an application that uses an LLM.

---

## Current state (late 2026)

LLM applications produce open-ended answers that exact assertions can't check, and people can't review them at scale. So teams started asking another LLM to grade the output: is this answer relevant, faithful to its sources, polite? The Radar put the technique in Trial in October 2024, then moved it back to Assess in November 2025: research showed LLM judges are biased (toward the first option, toward longer answers, toward their own model family) and that using them to train models can leak preferences from training into testing. The remedies, like panels of several judge models, careful calibration against human labels and human review for critical decisions, add cost. LLM judges are still everywhere, inside evaluation tools like [[DeepEval]], but they're treated with more care. The blip isn't in the 2026 Radars.

## Level 1 — What it is (~10 min)

Know what an LLM judge does, and why the Radar became more cautious.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/llm-as-a-judge) (~3 min for both versions) — read the 2024 version for the use cases, then November 2025 for the biases and the move back to Assess.

## Level 2 — Doing it well, and its limits (~55 min)

Build a judge that agrees with a human expert, and know where judges fail.

- [ ] **~30 min** · Read: [Using LLM-as-a-Judge For Evaluation: A Complete Guide](https://hamel.dev/blog/posts/llm-judge/) (Hamel Husain, Oct 2024, ~30 min in full, ~10 min for these sections) — a practitioner's method, "critique shadowing": a domain expert labels examples as pass or fail with a written critique, and the judge is tuned until it agrees with the expert. Read "The Problem", Steps 3 and 5, and the recap.
- [ ] **~25 min** · Read: [Evaluating the Effectiveness of LLM-Evaluators](https://eugeneyan.com/writing/llm-evaluators/) (Eugene Yan, Aug 2024, ~10 min for these sections) — a survey of the research, linked by the 2024 blip. Read "Key considerations before adopting an LLM-evaluator" and "Critiques against and support for LLM-evaluators", which cover the biases the November 2025 blip warns about.

## Level 3 — Build and check a judge (~40 min)

Write a judge for one criterion, and measure whether to trust it.

- [ ] **~40 min** · **Do:** Pick one quality of your application's output that matters, like "the answer only uses facts from the retrieved documents". Label twenty real outputs yourself as pass or fail, with a one-line reason. Write a judge prompt for the same criterion, run it on the twenty outputs, and count how often it agrees with you. Then swap the order of two candidate answers, or pad one with extra words, and see if the verdict changes. Done when you know the judge's agreement rate, and one bias you'd guard against.

## Wrap-up

This plan covers it. Evaluating without a judge of correctness, by measuring how much a model's answers vary, is covered in [[LLM evaluation using semantic entropy]]. The research the blip cites goes further: [Replacing Judges with Juries](https://arxiv.org/abs/2404.18796) (Pat Verga and others, Apr 2024) on panels of judges, and [Preference Leakage](https://arxiv.org/abs/2502.01534) (Feb 2025) on contamination.

## Review the blip

- [ ] **~5 min** · Re-read [LLM as a judge](https://www.thoughtworks.com/radar/techniques/llm-as-a-judge) now that you know the topic.

## Related blips

- **[[DeepEval]]**: an evaluation framework whose metrics are mostly graded by LLM judges.
- **[[LLM evaluation using semantic entropy]]**: an evaluation approach that doesn't need a judge to decide what's correct.
- **[[Reasoning models]]**: suited to being judges, since they can explain their judgments through their reasoning.
