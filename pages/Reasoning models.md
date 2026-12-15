- **Blip:** [Reasoning models](https://www.thoughtworks.com/radar/platforms/reasoning-models)
- **Time:** ~1 hour 35 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've used LLMs through a chat app or an API. The exercise needs access to a model with adjustable reasoning, through an app or an API.

---

## Current state (late 2026)

Reasoning models are LLMs trained to "think" before they answer: they generate a long chain of reasoning, exploring and correcting themselves, and only then give the final answer. OpenAI's o1 (September 2024) started the category, and DeepSeek-R1 (January 2025) showed how to train one with reinforcement learning, in the open. The blip predicted a fusion of regular and reasoning models, and that's what happened: by 2026, most frontier models are hybrids, where you choose how much the model thinks, from none to a lot, with a setting such as "reasoning effort" or a thinking budget. So the question today is less "which model?" and more "how much thinking does this task deserve?", since thinking still costs time and tokens.

## Level 1 — What they are (~40 min)

Know what makes a model a reasoning model, and how they're built.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/reasoning-models) (~2 min) — the capabilities, the "Slower AI" trade-off, and when to use them.
- [ ] **~35 min** · Read: [Understanding Reasoning LLMs](https://magazine.sebastianraschka.com/p/understanding-reasoning-llms) (Sebastian Raschka, Feb 2025, ~12 min for these sections) — a clear explanation by an ML researcher and author. Read "How do we define 'reasoning model'?", "When should we use reasoning models?" and "The 4 main ways to build and improve reasoning models". Skim the DeepSeek pipeline, which [[Deepseek R1]] covers.

## Level 2 — When to think (~50 min)

Find out which of your tasks are worth the extra thinking.

- [ ] **~50 min** · **Do:** Pick four tasks from your work: a summary, a short piece of writing, a tricky bug or algorithm, and a decision with trade-offs. Run each with reasoning turned off or set low, and again with high reasoning, using a model that lets you choose, such as Claude with [Extended thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) (Claude docs) or an OpenAI model with a reasoning effort setting. Note the quality, the time, and the tokens or cost. Done when you've sorted your four tasks into "worth thinking" and "not worth it", and can say why.

## Wrap-up

This plan covers it for a generalist. How reasoning models change prompting is covered in [[Prompt engineering]].

## Review the blip

- [ ] **~5 min** · Re-read [Reasoning models](https://www.thoughtworks.com/radar/platforms/reasoning-models) now that you know the topic.

## Related blips

- **[[LLM as a judge]]**: one of the uses the blip recommends for reasoning models, which can explain their judgments.
