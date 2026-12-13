- **Blip:** [Bloom](https://www.thoughtworks.com/radar/tools/bloom)
- **Time:** ~45 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

A short plan: Bloom is a tool for AI safety researchers, so a generalist mostly needs to know what it does and why.

---

## Current state (late 2026)

Static benchmarks for LLM behavior go stale quickly: models end up trained on them, and new models arrive every few weeks. Anthropic released Bloom as open source in December 2025, two months after Petri, as a pair of tools that generate evaluations on the fly. Petri explores which worrying behaviors a model shows, and Bloom measures how often a given behavior, like sycophancy or self-preservation, appears across many generated scenarios. Both use other models to play the user and to grade the results, which brings that judge's own biases. The April 2026 Radar put Bloom in Assess for safety research teams. It isn't in the November 2026 Radar.

## Level 1 — What it is (~25 min)

Explain how Bloom turns a behavior description into a measured evaluation.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/bloom) (~1 min) — the seed configuration, the pairing with Petri, and the warning about biased evaluator models.
- [ ] **~20 min** · Read: [Introducing Bloom: Automated behavioral evals](https://www.anthropic.com/research/bloom) (Anthropic, Dec 2025, ~6 min) — the announcement: how Bloom generates scenarios from a behavior description, runs them, and scores how often the behavior shows up, with examples of the behaviors Anthropic measured.

## Level 2 — How it fits with Petri (~20 min)

Tell Bloom and Petri apart, and see what running Bloom involves.

- [ ] **~10 min** · Skim: [Petri: An open-source AI auditing tool](https://www.anthropic.com/research/petri-open-source-auditing) (Anthropic, Oct 2025, ~6 min) — the companion tool, which explores *which* behaviors appear, while Bloom measures *how often*.
- [ ] **~10 min** · Skim: [Bloom](https://github.com/safety-research/bloom) (README) — what a seed configuration looks like, and the stages of a run. Notice how many model calls a single evaluation takes.

## Wrap-up

This plan covers it for a generalist. If you work on AI safety or need to evaluate a model's behavior before deploying it, run Bloom on one behavior that matters to you, and use more than one evaluator model, as the blip advises.

## Review the blip

- [ ] **~5 min** · Re-read [Bloom](https://www.thoughtworks.com/radar/tools/bloom) now that you know the topic.

## Related blips

- **[[LLM as a judge]]**: Bloom relies on an evaluator model to grade conversations, with the same strengths and biases as any LLM judge.
