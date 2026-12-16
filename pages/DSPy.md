- **Blip:** [DSPy](https://www.thoughtworks.com/radar/languages-and-frameworks/dspy)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[Prompt engineering]], and assumes that you can write Python. The exercise needs an LLM API key, and costs a little.

---

## Current state (late 2026)

DSPy is an open-source Python framework from Stanford, created by Omar Khattab, that replaces hand-written prompts with code. You declare what each step should do as a "signature", such as "question -> answer", compose steps into modules, and define a metric and a few examples. DSPy then generates and optimizes the prompts, and can even fine-tune weights, to maximize your metric, much as you'd train a neural network. When you change models, you re-optimize instead of rewriting prompts. It has kept growing since the blip: version 3 brought new optimizers, notably GEPA (2025), which uses an LLM to reflect on failures and evolve better prompts, and it's on version 3.5 now. It's still a different way of thinking, with a learning curve, and it pays off most for pipelines you can evaluate with a metric.

## Level 1 — The idea (~35 min)

Know why DSPy treats prompts as something to optimize, not write.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/dspy) (~1 min) — program flow, metrics and data instead of prompt templates, and the parallel with training neural networks.
- [ ] **~30 min** · Read: [Let the Model Write the Prompt](https://www.dbreunig.com/2025/06/10/let-the-model-write-the-prompt.html) (Drew Breunig, Jun 2025, ~12 min) — a talk turned article, from a practitioner: the problems with prompts embedded in code, and how DSPy's signatures, modules and optimizers address them, with a worked example.

## Level 2 — Optimize a program (~50 min)

Build a small DSPy program, and let an optimizer improve it.

- [ ] **~50 min** · **Do:** Following the getting-started guide on the [DSPy site](https://dspy.ai/), write a program for a narrow task from your work, such as extracting fields from emails or classifying tickets, with a signature and a metric. Prepare about 20 labeled examples, evaluate the unoptimized program, then run an optimizer such as `MIPROv2` or `GEPA` and evaluate again. Look at the prompt it produced. Done when you can compare the scores before and after, and say whether you'd trust the optimized prompt more than one you wrote.

## Wrap-up

This plan covers it for a generalist.

## Review the blip

- [ ] **~5 min** · Re-read [DSPy](https://www.thoughtworks.com/radar/languages-and-frameworks/dspy) now that you know the topic.

## Related blips

- **[[PyTorch]]**: the deep learning framework whose way of composing and training models DSPy's code resembles.
