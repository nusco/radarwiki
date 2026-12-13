- **Blip:** [OpenClaw](https://www.thoughtworks.com/radar/tools/openclaw)
- **Time:** ~1 hour
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Caution
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know the lethal trifecta of AI agents, as covered in [[Toxic flow analysis for AI]].

---

## Current state (late 2026)

OpenClaw, first released as Clawdbot and briefly renamed Moltbot, became a phenomenon in early 2026: an open-source, self-hosted personal assistant that you talk to through WhatsApp or iMessage, which remembers you and acts on your behalf with your email, calendar and files. Its popularity inspired commercial versions, like Anthropic's Claude Cowork, and lighter alternatives that run each agent in a container, like NanoClaw. The April 2026 Radar put it in Caution: the more you connect it to, the more useful it gets, and the more it concentrates exactly the permissions that make prompt injection dangerous. Thoughtworks restricted it on its own managed machines. It isn't in the November 2026 Radar, but the pattern hasn't gone away.

## Level 1 — Why it's compelling, and why it's risky (~25 min)

Explain what a "hyper-personal assistant" is, and why its usefulness and its risk grow together.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/openclaw) (~1 min) — the appeal, the toxic flows it creates, and the alternatives that reduce the blast radius.
- [ ] **~20 min** · Read: [So, you want to run OpenClaw?](https://www.thoughtworks.com/en-gb/insights/blog/security/want-run-openclaw) (Jim Gumbley, Thoughtworks, Feb 2026, ~6 min) — cited by the blip. A security specialist on why Thoughtworks restricted it, and what to do if you want to run it anyway.

## Level 2 — If you'd run one (~35 min)

Decide what you'd connect to a personal agent, and how you'd contain it.

- [ ] **~10 min** · Skim: [OpenClaw](https://openclaw.ai/) (project site) — what it can connect to, and how it's installed. Notice how many of its selling points are permissions.
- [ ] **~25 min** · **Do:** List the accounts and tools you'd want a personal assistant to use: email, calendar, files, messaging, a browser. For each, mark whether it brings in untrusted content, holds private data, or can send data out. Then find the toxic flows: a malicious email that could make it forward your files, for example. Finally, choose a setup you'd accept, such as running it in a container like [NanoClaw](https://github.com/nanocoai/nanoclaw) and connecting fewer tools, and write what you'd give up.

## Wrap-up

This plan covers it. The containment options are covered in [[Agent sandboxing]].

## Review the blip

- [ ] **~5 min** · Re-read [OpenClaw](https://www.thoughtworks.com/radar/tools/openclaw) now that you know the topic.

## Related blips

- **[[Toxic flow analysis for AI]]**: OpenClaw concentrates permissions in exactly the pattern this technique warns about.
- **[[Sandboxed execution for coding agents]]**: sandboxing is one way to reduce the blast radius of an agent like OpenClaw.
