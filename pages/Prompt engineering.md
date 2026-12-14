- **Blip:** [Prompt engineering](https://www.thoughtworks.com/radar/techniques/prompt-engineering)
- **Time:** ~2 hours 15 minutes
- **Radar edition:** April 2023 and April 2025
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-14
- **Status:** #undone

A long plan for a technique that's no longer in the Radar, because writing a clear prompt is still the base skill under [[Context engineering]] and every agent plan in this wiki.

---

## Current state (late 2026)

In 2023, prompt engineering looked like a new job: people collected tricks like few-shot examples, "let's think step by step" and role prompts, to get better answers from models. In April 2025 the Radar moved it to *Trial* with a twist: reasoning models already think step by step, so some classic tricks, like chain-of-thought and few-shot prompting, can make them worse. Since mid-2025, the conversation moved on to [[Context engineering]], which is about everything the model sees, not just the prompt you write. But the core of prompt engineering hasn't aged: give the model the task, the background and the format you want, clearly and in order. That's what this plan focuses on.

## Level 1 — What it is (~20 min)

Know what prompt engineering is, and start from a prompt of your own.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/prompt-engineering) (~4 min for both versions) — read April 2023 for the definition, then April 2025 for how reasoning models change the practice.
- [ ] **~10 min** · **Do:** Pick a real task you'd give an LLM, like summarizing a log file, reviewing a function, or classifying support tickets. Write the prompt the way you'd type it quickly in a chat, run it, and save both the prompt and the answer. You'll improve this prompt later.

## Level 2 — Structure a prompt (~1 hour 10 min)

Build a prompt step by step, the way the people who train the models do it.

- [ ] **~1 hour 10 min** · Watch: [Prompting 101](https://www.youtube.com/watch?v=ysPbXH0LpIE) (Hannah Moran and Christian Ryan, Anthropic, Code w/ Claude, May 2025, 24 min) — two members of Anthropic's Applied AI team turn a one-line prompt into a working one, through several rounds: task context, background, examples, reminders and output format. Pause after each round and think how you'd apply it to your prompt from Level 1. The examples use Claude, but the structure works with any model.

## Level 3 — Prompting reasoning models (~45 min)

Know which classic tricks stop helping with reasoning models, and test it on your own prompt.

- [ ] **~10 min** · Read: [Do Advanced Language Models Eliminate the Need for Prompt Engineering in Software Engineering?](https://arxiv.org/abs/2411.02093) (Guoqing Wang and others, Nov 2024, ~3 min for the abstract) — the study the blip cites: on code generation, translation and summarization, techniques built for older models help less, or even hurt, with advanced ones. Read the abstract.
- [ ] **~10 min** · Read: [Mind Your Step (by Step): Chain-of-Thought can Reduce Performance on Tasks where Thinking Makes Humans Worse](https://arxiv.org/abs/2410.21333) (Ryan Liu and others, Oct 2024, ~3 min for the abstract) — the paper behind the blip's warning that chain-of-thought can degrade performance. Read the abstract for the kind of tasks where "thinking" hurts.
- [ ] **~25 min** · **Do:** Rewrite your prompt from Level 1 with the structure from the talk. Run the old and new versions on a regular model and on a reasoning model. Then, on the reasoning model, try the new version without its examples or step-by-step instructions. Done when you can say which version you'll keep for which model, and why.

## Wrap-up

This plan covers the basics a generalist needs. What goes into the model's context beyond the prompt is covered in [[Context engineering]], and defending prompts against prompt injection, which the 2023 blip mentions, in [[Toxic flow analysis for AI]].

**Left out from the blip:** the [few-shot prompting](https://www.promptingguide.ai/techniques/fewshot) page, because the talk covers examples in prompts. The [chain-of-thought paper](https://arxiv.org/abs/2201.11903) and the [DeepSeek-R1 paper](https://github.com/deepseek-ai/DeepSeek-R1/blob/main/DeepSeek_R1.pdf) are research-level, and the two abstracts in Level 3 give you their point for prompting.

## Review the blip

- [ ] **~5 min** · Re-read [Prompt engineering](https://www.thoughtworks.com/radar/techniques/prompt-engineering) now that you know the topic.

## Related blips

- **[[Reasoning models]]**: they change which prompting techniques still work.
- **[[LLM-powered autonomous agents]]**: when you build agentic applications, the blip recommends refining your prompt templates and choosing models strategically.
