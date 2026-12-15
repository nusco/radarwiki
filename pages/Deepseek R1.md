- **Blip:** [Deepseek R1](https://www.thoughtworks.com/radar/platforms/deepseek-r1)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[Reasoning models]]. For the exercise, you need [[Ollama]] and about 10 GB of free disk space.

---

## Current state (late 2026)

DeepSeek, a Chinese AI lab owned by the hedge fund High-Flyer, released DeepSeek-R1 in January 2025: an open-weight reasoning model close to OpenAI's o1, said to have been trained at a fraction of the usual cost. It briefly crashed Nvidia's stock and became a symbol of how far open-weight models had come. Its technical legacy is the recipe: reasoning that emerges from reinforcement learning, efficiency tricks like Multi-Head Latent Attention and Mixture of Experts, and small models distilled from it. The R1 paper was published in *Nature* in September 2025. R1 itself has been superseded: DeepSeek's later models merged reasoning into general models, from V3.1 in 2025 to the V4 preview of April 2026, and the old R1 API endpoint was retired in July 2026.

## Level 1 — What it is (~35 min)

Know what DeepSeek did differently, and why R1 mattered.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/deepseek-r1) (~2 min) — the efficiency techniques, R1-Zero's reasoning from pure reinforcement learning, and the distilled models.
- [ ] **~30 min** · Read: [The DeepSeek Series: A Technical Overview](https://martinfowler.com/articles/deepseek-papers.html) (Shayan Mohanty, martinfowler.com, Feb 2025, ~10 min for these sections) — the article that the blip links, by Thoughtworks' head of AI research. Read the introduction, "DeepSeek-R1: Reinforcement Learning for Deeper Reasoning" and "Connecting the Arcs". Skim the sections on the earlier models for the efficiency ideas.

## Level 2 — Run a distilled R1 (~40 min)

Run a small model distilled from R1 on your machine, and watch it reason.

- [ ] **~40 min** · **Do:** Run a small distilled version of R1 with Ollama, such as `deepseek-r1:8b` from the [deepseek-r1](https://ollama.com/library/deepseek-r1) library page. Give it three problems: a logic puzzle, a small math word problem and a simple coding task. Read its thinking before its answers, and compare the answers with those of a regular model of similar size. Done when you can say where the visible reasoning helped, where it went in circles, and how long it took.

## If you have extra time

- [ ] **~30 min** · Read: [DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning](https://www.nature.com/articles/s41586-025-09422-z) (DeepSeek-AI, *Nature*, Sep 2025, ~10 min for these sections) — the peer-reviewed version of the R1 paper. Read the abstract and the first section, about how reasoning emerged in R1-Zero.

## Wrap-up

This plan covers it for a generalist. How R1's knowledge was passed on to smaller models is covered in [[Model distillation]].

## Review the blip

- [ ] **~5 min** · Re-read [Deepseek R1](https://www.thoughtworks.com/radar/platforms/deepseek-r1) now that you know the topic.

## Related blips

- **[[Reasoning models]]**: the category of models that DeepSeek-R1 belongs to, as DeepSeek's first generation.
