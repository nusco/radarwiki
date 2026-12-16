- **Blip:** [LLM Guardrails](https://www.thoughtworks.com/radar/languages-and-frameworks/llm-guardrails)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you've built a small application that calls an LLM. The exercise needs an LLM API key.

---

## Current state (late 2026)

LLM guardrails are checks around a model: on the way in, they catch malicious or off-topic input, such as prompt injection and jailbreaks, and on the way out, they catch harmful, leaking or made-up answers before users see them. They come in three main kinds: rules (like regular expressions and allowlists), checks based on embeddings, and checks by another model, from small specialized classifiers to an LLM acting as a judge. Frameworks such as [[NeMo Guardrails]] and Guardrails AI package them, and cloud providers offer them as services. As applications turned into agents that call tools, guardrails have grown to cover multi-turn conversations and actions, not just single messages, as [[Stateful guardrails]] describes. None of them is airtight, so they're one layer of defense among several.

## Level 1 — What they are (~25 min)

Know the kinds of guardrails, and what each catches.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/llm-guardrails) (~1 min) — preventing harmful content and misuse, and the emerging frameworks.
- [ ] **~20 min** · Read: the section "Guardrails" of [Emerging Patterns in Building GenAI Products](https://martinfowler.com/articles/gen-ai-patterns/) (Bharani Subramaniam and Martin Fowler, martinfowler.com, Feb 2025, ~6 min for this section) — guardrails using LLMs, embeddings and rules, with examples and their trade-offs.

## Level 2 — Add guardrails (~40 min)

Add input and output checks to a small LLM application, and try to break them.

- [ ] **~40 min** · **Do:** Write, or reuse, a small assistant with a narrow purpose, such as answering questions about one product. Add an input guardrail that rejects off-topic requests and obvious injection attempts, using a cheap model as a classifier, and an output guardrail that blocks answers containing something it must never reveal, such as an internal code name in its instructions. Then try ten attacks, from naive to clever. Done when you know how many got through, and what each guardrail costs in latency.

## Wrap-up

This plan covers it for a generalist. A full framework for guardrails is covered in [[NeMo Guardrails]], and guardrails across a whole conversation in [[Stateful guardrails]].

The blip also names Guardrails AI and Aporia Guardrails. I left them out: NeMo Guardrails has its own plan, and the exercise shows the ideas they share.

## Review the blip

- [ ] **~5 min** · Re-read [LLM Guardrails](https://www.thoughtworks.com/radar/languages-and-frameworks/llm-guardrails) now that you know the topic.

## Related blips

- **[[NeMo Guardrails]]**: one of the emerging frameworks for adding guardrails to LLM applications.
