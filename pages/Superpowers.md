- **Blip:** [Superpowers](https://www.thoughtworks.com/radar/languages-and-frameworks/superpowers)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you use a coding agent such as [[Claude Code]], and that you know what [[Agent Skills]] are.

---

## Current state (late 2026)

Jesse Vincent released Superpowers in October 2025, as a way to package his own workflow with coding agents: a set of composable skills that push the agent to brainstorm before coding, plan in detail, follow strict test-driven development, debug from the root cause, and review its own work. It's distributed as a plugin, now including Claude's official plugin marketplace, and it became one of the most popular skill collections. The April 2026 Radar put it in Assess, as one example of the bespoke workflows teams are building around coding agents, rather than a standard everyone should follow. It isn't in the November 2026 Radar.

## Level 1 — What it is (~30 min)

Know the workflow Superpowers encodes, and why its author built it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/superpowers) (~1 min) — no single workflow fits every team, and Superpowers is one built from skills.
- [ ] **~25 min** · Read: [Superpowers: How I'm using coding agents in October 2025](https://blog.fsck.com/2025/10/09/superpowers/) (Jesse Vincent, Oct 2025, ~9 min) — the author's account of why he systematized his process into skills, and how the agent is pushed to use them.

## Level 2 — Try it (~45 min)

Run a small feature through the Superpowers workflow, and decide what to keep.

- [ ] **~10 min** · Skim: [Superpowers](https://github.com/obra/superpowers) (README) — the installation, the list of skills, and the workflow they form.
- [ ] **~35 min** · **Do:** Install Superpowers in Claude Code with `/plugin install superpowers@claude-plugins-official`, or in another supported agent. Ask it to build a small feature in a project of yours, and go through the brainstorming, the plan and the test-driven implementation. Done when you can name one skill you'd keep in your own workflow, and one you'd drop.

## Wrap-up

This plan covers it. The best use of Superpowers may be as a source of ideas for your own skills, since the Radar's point is that every team ends up with its own workflow. Distributing skills to a team is covered in [[Claude Code plugin marketplace]].

## Review the blip

- [ ] **~5 min** · Re-read [Superpowers](https://www.thoughtworks.com/radar/languages-and-frameworks/superpowers) now that you know the topic.

## Related blips

- **[[Software engineering agents]]**: the coding agents that Superpowers wraps in a structured workflow.
- **[[Agent Skills]]**: the format Superpowers is built from.
- **[[Claude Code plugin marketplace]]**: one of the ways Superpowers is distributed.
