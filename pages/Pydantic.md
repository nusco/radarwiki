- **Blip:** [Pydantic](https://www.thoughtworks.com/radar/tools/pydantic)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** October 2021 and November 2025
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you write Python with type hints.

---

## Current state (late 2026)

Python's type hints were meant for static checkers, but Pydantic, created by Samuel Colvin in 2017, uses them at run time: you declare a model as a class with typed fields, and Pydantic validates and converts incoming data into it, or reports exactly what's wrong. It became the backbone of FastAPI, and version 2 (2023) rewrote its core in Rust for speed. The Radar put it in Trial in 2021, and in November 2025 moved it to Adopt as the default for production Python AI applications, because a Pydantic model is the natural way to describe the structured output you want from an LLM. Libraries like [[Pydantic AI]] and [[Instructor]] build on it. It isn't in the 2026 Radars.

## Level 1 — What it is (~25 min)

Explain what run-time validation from type hints gives you.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/pydantic) (~3 min for both versions) — read the 2021 version for the idea, and November 2025 for its role in LLM applications.
- [ ] **~20 min** · Read: [Why use Pydantic Validation?](https://docs.pydantic.dev/latest/why/) (Pydantic docs, ~10 min for the first sections) — type hints as the schema, speed, JSON Schema generation and strict versus lax modes. Read the first sections, and skim the list of users.

## Level 2 — Use it (~40 min)

Validate messy data, and use the same model to constrain an LLM's output.

- [ ] **~40 min** · **Do:** Write a Pydantic model for a record you handle, like an order with nested line items, a date and an enum for its status. Validate a few real or invented inputs, including broken ones, and read the error messages. Add a validator for a rule the types can't express, like "the total equals the sum of the items". Then print the model's JSON Schema, and give it to an LLM as the format for its answer. Done when bad input is rejected with clear errors, and the LLM's answer validates.

## Wrap-up

This plan covers it. Using Pydantic models to get structured answers from LLMs is covered in [[Structured output from LLMs]].

## Review the blip

- [ ] **~5 min** · Re-read [Pydantic](https://www.thoughtworks.com/radar/tools/pydantic) now that you know the topic.

## Related blips

- **[[Structured output from LLMs]]**: a Pydantic schema is the usual way to describe the output an LLM must produce.
- **[[LangChain]]**: it can parse LLM output into Pydantic models.
- **[[Pydantic AI]]**: an agent framework from the Pydantic team, built on Pydantic models.
