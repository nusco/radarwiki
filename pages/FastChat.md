- **Blip:** [FastChat](https://www.thoughtworks.com/radar/platforms/fastchat)
- **Time:** ~35 minutes
- **Radar edition:** October 2024
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know what it means to self-host an LLM, and what an OpenAI-compatible API is.

---

## Current state (late 2026)

FastChat is an open-source platform for training, serving and evaluating LLMs, from LMSYS, a research group born at UC Berkeley. It's where the Vicuna model and the Chatbot Arena came from: the arena, which ranks models by people's votes between anonymous pairs, became a company of its own, now called Arena. For serving, FastChat uses a controller with workers, each hosting a model, possibly with different engines like [[vLLM]], behind one OpenAI-compatible API. That's how the Radar's teams hosted several open models side by side. Development has slowed considerably since 2024, and most teams now serve models with vLLM or similar engines directly, and put a gateway like [[LiteLLM]] in front of them for a single API.

## Level 1 — What it is (~15 min)

Know what FastChat does, and where it came from.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/fastchat) (~1 min) — multiple models behind an OpenAI-compatible API, and the controller-worker architecture.
- [ ] **~10 min** · Skim: [FastChat](https://github.com/lm-sys/FastChat) (README) — its parts (training, serving, evaluation), the serving architecture, and its history with Vicuna and Chatbot Arena.

## Level 2 — Choose a serving setup (~15 min)

Decide how you'd serve several self-hosted models today.

- [ ] **~15 min** · **Do:** Imagine you need to serve three open models for different purposes, as the Radar's teams did: a general chat model, a larger one for hard tasks, and one specialized in SQL. Sketch two setups: FastChat's controller with three workers, and three vLLM servers behind a LiteLLM gateway. Compare them on routing, scaling each model, and how actively each part is maintained. Done when you can say which you'd choose, and why.

## Wrap-up

This plan covers it. Serving and routing open models today is covered in [[vLLM]] and [[LiteLLM]].

## Review the blip

- [ ] **~5 min** · Re-read [FastChat](https://www.thoughtworks.com/radar/platforms/fastchat) now that you know the topic.

## Related blips

- **[[vLLM]]**: the inference engine FastChat can use for its model workers.
- **[[LiteLLM]]**: another worker type FastChat supports, and a gateway in its own right.
- **[[MLX]]**: a framework for Apple silicon that FastChat can also use as a worker.
- **[[Text to SQL]]**: one of the uses of the models the Radar's teams served with FastChat.
