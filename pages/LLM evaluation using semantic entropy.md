- **Blip:** [LLM evaluation using semantic entropy](https://www.thoughtworks.com/radar/techniques/llm-evaluation-using-semantic-entropy)
- **Time:** ~1 hour
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

---

## Current state (late 2026)

Semantic entropy comes from a 2024 paper in *Nature* by researchers at Oxford: to tell whether an LLM is making up an answer, ask it the same question several times, group the answers by meaning, and measure how scattered the meanings are. Thoughtworks researchers tested it in early 2025, and the April 2026 Radar put it in Assess. The method works without knowing the right answer, but it's expensive, because it needs several generations per question. Cheaper variants that estimate it from a single generation are an active research area. It isn't in the November 2026 Radar.

## Level 1 — What it is (~30 min)

Explain what semantic entropy measures, and which kind of hallucination it catches.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/llm-evaluation-using-semantic-entropy) (~1 min) — the difference between naive entropy, which looks at wording, and semantic entropy, which looks at meaning.
- [ ] **~25 min** · Read: [Detecting hallucinations in large language models using semantic entropy](https://oatml.cs.ox.ac.uk/blog/2024/06/19/detecting_hallucinations_2024.html) (Sebastian Farquhar, Jannik Kossen, Lorenz Kuhn and Yarin Gal, OATML, Jun 2024, ~7 min) — the authors' own explainer of their *Nature* paper. Pay attention to the definition of *confabulation* (arbitrary, inconsistent answers), and to the limits: it doesn't catch a model that's consistently wrong.

## Level 2 — Try it by hand (~30 min)

Compute semantic entropy for a couple of questions, to get a feel for it.

- [ ] **~30 min** · **Do:** Pick two questions: one a model surely knows (like the capital of France) and one obscure enough that it might make up an answer (like the birth year of a minor historical figure). Ask a model each question five times, in fresh conversations, with a high temperature if you can set one. Group the answers by meaning, by hand: "1882" and "born in 1882" are the same. Compute the entropy over the groups with −Σ p·log₂(p), where p is the share of answers in each group. Done when you can say which question the model is confabulating on, and whether you'd have spotted it from a single answer.

## Wrap-up

This plan covers the idea. To implement it, read the full [paper in *Nature*](https://www.nature.com/articles/s41586-024-07421-0) (Farquhar and others, 2024), which explains how to cluster answers automatically with an entailment model. The blip's link to Thoughtworks' own research summary no longer works.

## Review the blip

- [ ] **~5 min** · Re-read [LLM evaluation using semantic entropy](https://www.thoughtworks.com/radar/techniques/llm-evaluation-using-semantic-entropy) now that you know the topic.

## Related blips

- **[[LLM as a judge]]**: another way to evaluate LLM output, with a second model grading it, while semantic entropy needs no judge of correctness.
- **[[DeepEval]]**: a framework for LLM evaluations, where a check like semantic entropy can live next to other metrics.
