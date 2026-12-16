- **Blip:** [Ragas](https://www.thoughtworks.com/radar/languages-and-frameworks/ragas)
- **Time:** ~1 hour
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[Retrieval-augmented generation (RAG)]], including its exercise, and on the evaluation ideas in [[DeepEval]]. The exercise needs Python and an LLM API key.

---

## Current state (late 2026)

A RAG system can fail in two places: retrieval can fetch the wrong passages, and generation can ignore them or make things up. Ragas, an open-source Python library from Exploding Gradients, introduced in a 2023 paper, measures both with metrics such as context precision and recall for retrieval, and faithfulness and answer relevance for generation, mostly computed by an LLM acting as a judge. It also generates synthetic test sets from your documents, so you can evaluate before you have real questions. It became one of the standard tools for RAG evaluation, next to more general frameworks like [[DeepEval]], and it's still developed. As with every LLM-judged metric, its scores are useful for comparing versions of a system, not as absolute truth.

## Level 1 — What it measures (~20 min)

Know Ragas' main metrics, and which part of a RAG system each one checks.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/ragas) (~1 min) — faithfulness, answer relevance and context utilization, and periodic evaluations to tune parameters.
- [ ] **~15 min** · Read: [Faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/) (Ragas docs, ~4 min) and skim the [List of available metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/) (Ragas docs) — how a metric is computed from claims checked against the retrieved context.

## Level 2 — Evaluate your RAG (~35 min)

Measure your RAG system, change one parameter, and measure again.

- [ ] **~35 min** · **Do:** Following [Evaluate a simple RAG system](https://docs.ragas.io/en/stable/getstarted/rag_eval/) (Ragas docs), evaluate the RAG system you built in the [[Retrieval-augmented generation (RAG)]] exercise on ten questions with reference answers. Then change one parameter, such as the number of retrieved chunks, and evaluate again. Done when you can say which metric moved, and whether you agree with it after reading a few answers yourself.

## Wrap-up

This plan covers it. Evaluating LLM applications in general, beyond RAG, is covered in [[DeepEval]].

## Review the blip

- [ ] **~5 min** · Re-read [Ragas](https://www.thoughtworks.com/radar/languages-and-frameworks/ragas) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: the pipelines whose retrieval and generation components Ragas evaluates.
