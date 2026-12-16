- **Blip:** [Semantic Router](https://www.thoughtworks.com/radar/tools/semantic-router)
- **Time:** ~50 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know what embeddings are, for example from [[Retrieval-augmented generation (RAG)]], and that you can write a little Python.

---

## Current state (late 2026)

Many LLM applications start by deciding what a user wants: is this a billing question, a technical problem or small talk? Asking an LLM to classify every message is slow and costs tokens. Semantic Router, an open-source Python library from Aurelio AI, does it with embeddings instead: you define each route with a few example utterances, and a new message goes to the route whose examples it's most similar to, in milliseconds. It can also guard against off-topic or unsafe requests the same way. It's still actively developed, now in a version 1. The same idea, routing by embeddings before calling a model, appears in many agent frameworks and gateways, and in tools that route requests to cheaper or stronger models.

## Level 1 — What it is (~15 min)

Know how routing by embeddings works, and what it saves.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/semantic-router) (~1 min) — inferring intent with embeddings, and avoiding unnecessary LLM calls.
- [ ] **~10 min** · Skim: [semantic-router](https://github.com/aurelio-labs/semantic-router) (README) — routes, utterances, encoders, and the code of the basic example.

## Level 2 — Route requests (~30 min)

Build a router for a chatbot's intents, and test its accuracy.

- [ ] **~30 min** · **Do:** Following the [Quickstart](https://docs.aurelio.ai/docs/semantic-router/v0/get-started/quickstart) (Semantic Router docs) or the README, define four routes for an assistant you could imagine at work, such as "billing", "bug report", "feature request" and "off-topic", with five example utterances each. Test it on 20 messages you write, including ambiguous ones, and tune the examples or threshold where it fails. Done when you know its accuracy, and how it compares in speed and cost with asking an LLM.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Semantic Router](https://www.thoughtworks.com/radar/tools/semantic-router) now that you know the topic.

## Related blips

- **[[LLM Guardrails]]**: Semantic Router can also act as a guardrail, catching off-topic or unsafe requests by their meaning.
