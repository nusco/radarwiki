- **Blip:** [Google Dialogflow CX](https://www.thoughtworks.com/radar/platforms/google-dialogflow-cx)
- **Time:** ~50 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

A short plan: Dialogflow CX is a managed Google Cloud product, worth knowing mainly if you build conversational interfaces on Google Cloud.

---

## Current state (late 2026)

Dialogflow was Google's platform for chatbots built from intents and training phrases. Dialogflow CX redesigned it around a state machine of *flows* and *pages*, for complex conversations, and from 2024 Google added Gemini: *generative playbooks*, where you describe an agent's job in instructions instead of drawing every path, and data stores for grounding answers in your documents (RAG). The April 2026 Radar put it in Assess, after a team used it to build an agent that translates questions into SQL over internal data, faster than with a custom stack. The catches: no free tier, deep lock-in to Google Cloud, and real prompt and context work. Google is renaming and consolidating parts of the product, so expect the names in the docs to change. It isn't in the November 2026 Radar.

## Level 1 — What it is (~5 min)

Know what Dialogflow CX offers, and when the Radar recommends it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/google-dialogflow-cx) (~1 min) — flows and pages, generative playbooks, data stores, and the lock-in warning.

## Level 2 — Its two ways to build agents (~45 min)

Tell a flow-based agent apart from a playbook-based one, and judge when each fits.

- [ ] **~20 min** · Skim: [Flow-based agent basics](https://cloud.google.com/dialogflow/cx/docs/basics) (Google Cloud docs, ~9 min) — the deterministic side: flows, pages, intents and state handlers. Skim it to see how much structure a flow requires.
- [ ] **~15 min** · Read: [Playbooks](https://cloud.google.com/dialogflow/cx/docs/concept/playbook) (Google Cloud docs, ~6 min) — the generative side: goals, instructions and examples instead of explicit paths. This is what the Radar's team used, with few-shot examples to turn questions into SQL.
- [ ] **~10 min** · **Do:** Think of a conversational interface you know, like a support bot or an internal data assistant. Mark which parts should be strict and predictable (a flow) and which can be open-ended (a playbook). Then weigh the platform against building the same agent with an open framework: what you'd gain in speed, and what you'd lose in portability.

## Wrap-up

This plan covers it for a generalist. If you're on Google Cloud and need a natural language interface quickly, the next step is to build a small playbook-based agent in the console.

## Review the blip

- [ ] **~5 min** · Re-read [Google Dialogflow CX](https://www.thoughtworks.com/radar/platforms/google-dialogflow-cx) now that you know the topic.

## Related blips

- **[[DialogFlow]]**: the earlier version of the platform, which the Radar tracked before CX.
