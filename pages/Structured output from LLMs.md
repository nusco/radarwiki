- **Blip:** [Structured output from LLMs](https://www.thoughtworks.com/radar/techniques/structured-output-from-llms)
- **Time:** ~1 hour 55 minutes
- **Radar edition:** October 2024 to April 2026 (four editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you can call an LLM API from Python.

---

## Current state (late 2026)

Early LLM applications asked the model for JSON in the prompt and hoped for the best. In 2024 OpenAI added native structured outputs, which constrain the model to a JSON Schema, and the other major providers followed. The Radar moved the technique from Assess to Adopt in four editions, and now calls it a sensible default for any code that consumes LLM responses. The catch is that providers support different subsets of JSON Schema, and their APIs keep changing, so the blip recommends a library such as [[Instructor]] or [[Pydantic AI]] as a stable layer on top. The technique isn't in the November 2026 Radar, most likely because it's now standard practice.

## Level 1 — What it is (~35 min)

Get a model to return data that matches a schema, and see why that beats parsing free text.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/structured-output-from-llms) (~4 min for all versions) — read the April 2026 version, then skim the older ones to see the technique mature: prompts, then native modes, then libraries on top.
- [ ] **~30 min** · Read: [Structured data extraction from unstructured content using LLM schemas](https://simonwillison.net/2025/Feb/28/llm-schemas/) (Simon Willison, Feb 2025, ~11 min, mostly examples) — a hands-on tour: define a schema, pull structured records out of news articles, and store them. It shows what structured output is for, across several providers, without any framework.

## Level 2 — Use it in code (~1 hour 20 min)

Turn LLM responses into validated, typed objects, with retries when validation fails.

- [ ] **~50 min** · Watch: [Pydantic is all you need](https://www.youtube.com/watch?v=yj-wSRJwrrc) (Jason Liu, AI Engineer Summit, Oct 2023, 18 min) — the talk that popularized the idea, by the author of Instructor: describe the output as a Pydantic model, validate it, and feed validation errors back to the model. The APIs have changed since, but the design ideas haven't.
- [ ] **~30 min** · **Do:** With [Instructor](https://python.useinstructor.com/), write a script that takes a few lines of free text, like an email that asks for a meeting, and returns a Pydantic object: the people, the proposed dates and the topic. Add a validator that rejects dates in the past, and feed it an email with a past date. Done when you've seen Instructor retry, and you can say what the model got back as feedback.

## If you have extra time

- [ ] **~15 min** · Skim: [Outlines](https://dottxt-ai.github.io/outlines/latest/) (dottxt) — the library the blip recommends for self-hosted models. Instead of validating after the fact, it constrains generation itself, so the model can only produce tokens that fit the schema.

## Wrap-up

This plan covers it for a generalist. The libraries that build on structured output have their own pages: [[Instructor]] and [[Pydantic AI]].

## Review the blip

- [ ] **~5 min** · Re-read [Structured output from LLMs](https://www.thoughtworks.com/radar/techniques/structured-output-from-llms) now that you know the topic.

## Related blips

- **[[Pydantic AI]]**: an agent framework that the blip recommends as a stable abstraction for structured output across providers.
- **[[Instructor]]**: a library that wraps provider APIs with validation and automatic retries for structured output.
