- **Blip:** [OpenRouter](https://www.thoughtworks.com/radar/tools/openrouter)
- **Time:** ~50 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've called an LLM through an API. The exercise costs a few cents in credits.

---

## Current state (late 2026)

OpenRouter, founded in 2023 by Alex Atallah, sells access to hundreds of LLMs from dozens of providers through one OpenAI-compatible API and one bill. It routes each request to a provider that serves the chosen model, with fallbacks when a provider is down or rate-limited, and takes a commission on the spend. Its public rankings of models by real usage have become a widely watched signal of which models developers actually use. It grew fast: by May 2026 it processed about 25 trillion tokens a week. In August 2026, Stripe [agreed to acquire it](https://stripe.com/newsroom/news/stripe-agrees-to-acquire-openrouter), and OpenRouter said that it would keep its name, product and model-neutral approach. The Radar's question still stands: does your project really need to switch between models, and is it worth the markup?

## Level 1 — What it is (~15 min)

Know what OpenRouter does, and what it costs you.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/openrouter) (~1 min) — a single integration point, the price markup, and getting around rate limits.
- [ ] **~10 min** · Skim: [LLM Rankings](https://openrouter.ai/rankings) (OpenRouter) — which models and apps use the most tokens on OpenRouter this week. It's a live view of what developers actually use.

## Level 2 — Use it (~35 min)

Call several models through one API, and try its routing options.

- [ ] **~35 min** · **Do:** Following the [Quickstart](https://openrouter.ai/docs/quickstart) (OpenRouter docs), create an account with a few dollars of credit and an API key. Send the same prompt to three models from different providers, using the OpenAI SDK you'd use anyway, changing only the model name. Then look at [Provider Routing](https://openrouter.ai/docs/guides/routing/provider-selection) (OpenRouter docs), and set a request to prefer the cheapest provider, or to fall back to a second model. Done when you can compare the models' answers, latency and cost in OpenRouter's activity log, and say whether you'd use it in a project of yours.

## Wrap-up

This plan covers it. The tools that the blip mentions have their own plans: [[Cline]] and [[Open WebUI]].

## Review the blip

- [ ] **~5 min** · Re-read [OpenRouter](https://www.thoughtworks.com/radar/tools/openrouter) now that you know the topic.

## Related blips

- **[[Cline]]**: a coding agent that uses OpenRouter as an endpoint, which helps with rate limits.
- **[[Open WebUI]]**: a self-hosted AI platform that can use OpenRouter as a provider.
