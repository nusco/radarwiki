- **Blip:** [NeMo Guardrails](https://www.thoughtworks.com/radar/tools/nemo-guardrails)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2024, April 2025 and November 2025
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you can write Python, and that you've built an application on an LLM.

---

## Current state (late 2026)

LLM applications need checks around the model: block a jailbreak attempt before it reaches the model, stop an answer that leaks data or drifts off-topic before it reaches the user. NVIDIA's open-source NeMo Guardrails, released in 2023, adds these "rails" around an application, configured in YAML and in Colang, a small language for dialogue flows, and can call specialized safety models for content moderation and jailbreak detection. The Radar followed it from Assess (2024) to Adopt (November 2025), as teams used it from simple chatbots to agentic workflows. Guardrails that only look at one message at a time can be evaded across a conversation, which is the subject of [[Stateful guardrails]]. It isn't in the 2026 Radars.

## Level 1 — What it is (~25 min)

Explain the kinds of rails, and where each one acts.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/nemo-guardrails) (~4 min for all versions) — read the November 2025 version, and skim the older ones for the integrations it gained.
- [ ] **~20 min** · Read: [Overview](https://docs.nvidia.com/nemo/guardrails/latest/about-nemo-guardrails-library/overview) (NeMo Guardrails docs, ~6 min) — what the library protects against, and the kinds of rails it offers, from checks on inputs and outputs to dialog flows written in Colang.

## Level 2 — Add rails to an application (~50 min)

Put an input rail and an output rail around a small chatbot, and try to get past them.

- [ ] **~50 min** · **Do:** Follow the Quickstart in the [NeMo Guardrails README](https://github.com/NVIDIA-NeMo/Guardrails) to install the library and run a guarded chatbot with the model provider you use. Add an input rail that blocks a topic your application shouldn't discuss, and an output rail that checks the answers. Then try to get around them, for example by rephrasing a forbidden request, or splitting it across several messages. Note how much latency the rails add. Done when you can say what the rails caught, what got through, and whether the latency is acceptable.

## Wrap-up

This plan covers it. The broader category has its own plan, [[LLM Guardrails]], and guardrails that track a whole conversation in [[Stateful guardrails]].

## Review the blip

- [ ] **~5 min** · Re-read [NeMo Guardrails](https://www.thoughtworks.com/radar/tools/nemo-guardrails) now that you know the topic.

## Related blips

- **[[LLM Guardrails]]**: the broader category of tools that NeMo Guardrails belongs to.
- **[[Stateful guardrails]]**: guardrails that track a conversation over many turns, where single-message rails fall short.
