- **Blip:** [Langdock](https://www.thoughtworks.com/radar/platforms/langdock)
- **Time:** ~45 minutes
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know the lethal trifecta of AI agents, as covered in [[Toxic flow analysis for AI]].

---

## Current state (late 2026)

Many companies want to give all their employees AI assistants and agents, connected to internal tools, but under their own control rather than through each vendor's consumer app. Langdock, a German startup, offers a platform for that: chat, custom agents, workflows, an API to several model providers, and integrations with tools like Slack, Confluence and Google Drive, with EU hosting and on-premises options for data sovereignty. The November 2025 Radar put it in Trial, with the usual warning for platforms that connect AI to company data: check every integration for toxic flows, where untrusted content, private data and a way out meet. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what an internal AI platform like Langdock bundles.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/langdock) (~1 min) — the features, the focus on data sovereignty, and the governance warning.
- [ ] **~10 min** · Read: [Introduction to Langdock](https://docs.langdock.com/) (Langdock docs, ~5 min) — the main areas: chat, agents, the API, integrations and workflows.

## Level 2 — Plan a safe rollout (~30 min)

Find the risky combinations before connecting AI to company tools.

- [ ] **~30 min** · **Do:** Imagine rolling out Langdock, or a similar platform, in an organization you know. List the five integrations people would want first, and mark for each whether it brings in untrusted content, exposes private data, or can send data out. Find the agents or workflows that would combine all three, and decide what you'd restrict. Done when you have a short list of rules for the rollout.

## Wrap-up

This plan covers it for a generalist. If you evaluate it, check the specific integrations you need and how mature they are, as the blip advises.

## Review the blip

- [ ] **~5 min** · Re-read [Langdock](https://www.thoughtworks.com/radar/platforms/langdock) now that you know the topic.

## Related blips

- **[[Toxic flow analysis for AI]]**: the technique the blip recommends for avoiding dangerous combinations of integrations.
