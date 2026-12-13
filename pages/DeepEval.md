- **Blip:** [DeepEval](https://www.thoughtworks.com/radar/languages-and-frameworks/deepeval)
- **Time:** ~1 hour 45 minutes
- **Radar edition:** October 2024, November 2025 and April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you've built an application that uses an LLM, and that you can write Python tests with pytest.

---

## Current state (late 2026)

LLM applications can't be tested only with exact assertions, because the same question can get many correct answers. DeepEval, an open-source framework from Confident AI, brings evaluation into ordinary tests: it runs with pytest, and offers ready-made metrics, most of them graded by an LLM (answer relevancy, faithfulness to retrieved context, hallucination), plus G-Eval for writing your own criteria in plain language. The Radar followed it from Assess (2024) to Trial, and in April 2026 noted new metrics for agents (tool correctness, task completion, MCP use) and conversation simulation for multi-turn apps. It shares the limits of any [[LLM as a judge]] approach. It isn't in the November 2026 Radar.

## Level 1 — Why evaluate (~45 min)

Explain why LLM applications need systematic evaluations, and where they fit.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/deepeval) (~4 min for all versions) — read the April 2026 version for the agent metrics, and the 2024 ones for the pytest integration and custom metrics.
- [ ] **~40 min** · Read: [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) (Hamel Husain, Mar 2024, ~15 min) — a practitioner's case for evaluations, with a real example: unit tests for the obvious failures, then human and model grading, and why looking at your data comes first. It's not about DeepEval, but it explains what a framework like it is for.

## Level 2 — Evaluate an application (~1 hour)

Write evaluations for an LLM application, and run them as tests.

- [ ] **~15 min** · Skim: [DeepEval 5-min Quickstart](https://deepeval.com/docs/getting-started) (DeepEval docs) — how a test case, a metric and `deepeval test run` fit together. Then skim [G-Eval](https://deepeval.com/docs/metrics-llm-evals) for writing your own metric.
- [ ] **~45 min** · **Do:** For an LLM application of yours, write ten test cases from realistic inputs, with the expected behavior. Evaluate them with one built-in metric, like answer relevancy or faithfulness, and one G-Eval metric for a requirement specific to your use case. Run them with pytest. Then read the failures and the judge's reasons: check by hand whether you agree with at least three of them. Done when you've found one real problem, or one metric you don't trust.

## Wrap-up

This plan covers it. A platform for collaborative, multi-turn testing that builds on metrics like these is covered in [[Rhesis]], and tracing applications in production in [[Langfuse]].

## Review the blip

- [ ] **~5 min** · Re-read [DeepEval](https://www.thoughtworks.com/radar/languages-and-frameworks/deepeval) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: DeepEval's metrics are often used to evaluate RAG systems, such as faithfulness to the retrieved context.
- **[[LlamaIndex]]**: a framework for building RAG applications that DeepEval can evaluate.
- **[[LangChain]]**: another framework whose applications DeepEval can evaluate.
