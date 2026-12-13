- **Blip:** [n8n](https://www.thoughtworks.com/radar/platforms/n8n)
- **Time:** ~1 hour
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what an API and a webhook are.

---

## Current state (late 2026)

Workflow automation tools like Zapier and Make let people connect services visually, but they run only in the vendor's cloud. n8n, started in 2019, offers the same visual approach with hundreds of integrations, but you can self-host it and drop into JavaScript or Python where needed. Its license is "fair-code": the source is available and free for internal use, but it isn't open source in the OSI sense. In 2024–2025 it became a popular way to prototype AI agents, with nodes for models, memory and tools. The November 2025 Radar put it in Trial, with the Radar's usual caution about low-code platforms in production, eased by n8n's self-hosting and workflows you can export as code. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what n8n is for, and how its license differs from open source.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/n8n) (~1 min) — the comparison with Zapier, Make and Airflow, its use for agentic prototypes, and the low-code caution.
- [ ] **~10 min** · Skim: [Choose how to use n8n](https://docs.n8n.io/choose-how-to-use-n8n) (n8n docs) — cloud versus self-hosting, and what the license allows.

## Level 2 — Build a workflow (~45 min)

Self-host n8n, and build a small automation with an AI step.

- [ ] **~45 min** · **Do:** Start n8n locally with [Docker](https://docs.n8n.io/deploy/host-n8n/install-options/install-with-docker), and follow [Build your first workflow](https://docs.n8n.io/build-your-first-workflow) (n8n docs). Then build one of your own: a webhook that receives a message, an AI node that classifies it, and a branch that posts urgent ones to a chat channel or an email. Export the workflow as JSON and look at it. Done when you can say whether you'd run it in production, and what you'd need around it.

## Wrap-up

This plan covers it for a generalist. Why low-code platforms need care in production is covered in [[Low-code platforms]].

## Review the blip

- [ ] **~5 min** · Re-read [n8n](https://www.thoughtworks.com/radar/platforms/n8n) now that you know the topic.

## Related blips

- **[[Low-code platforms]]**: the category the Radar is cautious about, which n8n's self-hosting and code-defined workflows partly address.
