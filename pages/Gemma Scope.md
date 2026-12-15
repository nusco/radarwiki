- **Blip:** [Gemma Scope](https://www.thoughtworks.com/radar/tools/gemma-scope)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know, roughly, that an LLM is a neural network made of layers.

---

## Current state (late 2026)

Mechanistic interpretability tries to understand what happens inside a neural network: which internal "features" represent which concepts, and how they combine into answers. A key tool is the sparse autoencoder (SAE), a small network trained on a model's internal activations to break them into interpretable features. Training SAEs is expensive, so in July 2024 Google DeepMind released Gemma Scope, a set of hundreds of SAEs for its open Gemma 2 models, for researchers to use for free. In December 2025 it released [Gemma Scope 2](https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/), covering all sizes of Gemma 3, with newer tools for tracing computations across layers. The field is moving fast, with Anthropic's research on Claude as the other major source, and it's still mostly research rather than everyday engineering.

## Level 1 — What it is (~20 min)

Know what Gemma Scope is, and what a sparse autoencoder does.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/gemma-scope) (~1 min) — why interpretability matters for debugging and trust.
- [ ] **~15 min** · Read: [Gemma Scope: helping the safety community shed light on the inner workings of language models](https://deepmind.google/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models/) (Google DeepMind, Jul 2024, ~5 min) — the announcement that the blip links. It explains sparse autoencoders with an example, and what researchers can do with them.

## Level 2 — Look inside a model (~30 min)

Explore the features of a real model.

- [ ] **~30 min** · **Do:** Open the [Gemma Scope demo](https://www.neuronpedia.org/gemma-scope) on Neuronpedia, an open platform for interpretability research. Follow its guided tour, then type a few sentences of your own and look at which features activate on which words. Try steering the model with a feature, and see how its output changes. Done when you've found one feature whose meaning you can describe, and one that surprised you.

## Level 3 — The wider field (~30 min)

See where interpretability research has gone since Gemma Scope.

- [ ] **~30 min** · Read: [Tracing the thoughts of a large language model](https://www.anthropic.com/research/tracing-thoughts-language-model) (Anthropic, Mar 2025, ~10 min) — what interpretability tools revealed inside Claude: planning ahead when writing rhymes, doing arithmetic in parallel paths, and making up reasoning that it didn't actually do. Skim the diagrams.

## Wrap-up

This plan covers it for a generalist. The blip also mentions Mishax, DeepMind's library for working with model internals. I left it out: it's a tool for researchers who write their own experiments.

## Review the blip

- [ ] **~5 min** · Re-read [Gemma Scope](https://www.thoughtworks.com/radar/tools/gemma-scope) now that you know the topic.

## Related blips

- **[[Deepseek R1]]**: the blip notes that, after DeepSeek-R1, training models is feasible for more companies, which makes interpretability more important.
