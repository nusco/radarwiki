- **Blip:** [Helicone](https://www.thoughtworks.com/radar/platforms/helicone)
- **Time:** ~40 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what LLM observability is, for example from [[Langfuse]].

---

## Current state (late 2026)

Helicone is an open-source platform for LLM observability, started in 2023 by a Y Combinator team. Its distinctive design is the gateway: instead of instrumenting your code, you point your LLM API calls at Helicone's proxy by changing a base URL, and it logs every request with its cost, latency and tokens, and can add caching, retries and routing across providers. That makes it the quickest of the observability tools to adopt, and the narrowest. Its story since the blip is a cautionary one: in March 2026 [Mintlify acquired it](https://www.mintlify.com/blog/mintlify-acquires-helicone), its founders joined Mintlify, and the platform reportedly moved to maintenance mode. By late 2026, its site said that it's now part of another company, Experiential Labs. If you need LLM observability for the long term, prefer a tool with an active roadmap.

## Level 1 — What it is (~15 min)

Know how a gateway-based observability tool works.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/helicone) (~1 min) — cost management, monitoring across providers, and the comparison with Langfuse, W&B and Arize Phoenix.
- [ ] **~10 min** · Skim: [Quickstart](https://docs.helicone.ai/getting-started/quick-start) (Helicone docs) — notice how little changes in your code: the base URL and an API key.

## Level 2 — Choose an approach (~20 min)

Weigh a gateway against instrumenting your code.

- [ ] **~20 min** · **Do:** For an LLM application you know, list what you'd want to observe: costs per user, latency, prompts and responses, steps of an agent, evaluations. Mark which of these a gateway like Helicone can see from the API calls alone, and which need instrumentation inside the application, as Langfuse or Arize Phoenix do. Done when you can say which approach fits the application, and what the acquisitions mean for choosing Helicone today.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Helicone](https://www.thoughtworks.com/radar/platforms/helicone) now that you know the topic.

## Related blips

- **[[Langfuse]]**: a similar LLMOps platform, with more focus on tracing and evaluation.
- **[[Weights & Biases]]**: another platform that the blip compares Helicone with.
- **[[Arize Phoenix]]**: an open-source alternative for LLM tracing and evaluation.
