- **Blip:** [Coding agent swarms](https://www.thoughtworks.com/radar/techniques/coding-agent-swarms)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what a [[Team of coding agents]] is.

---

## Current state (late 2026)

In early 2026, a few projects pushed parallel agents far beyond a small team: dozens or hundreds of agents, with the AI deciding how many and which roles. Steve Yegge's Gas Town and Ruflo were open-source examples, and two experiments made headlines: Cursor's agents built a web browser over a week, and Anthropic's built a C compiler. The April 2026 Radar put swarms in Caution: they're costly, immature, and the showcase projects had unusually detailed specifications and test suites that typical product work lacks. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Tell a swarm apart from a team of agents, and name the patterns swarms rely on.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/coding-agent-swarms) (~2 min) — the emerging patterns (role hierarchy, a durable work ledger, merging), and why the two famous experiments aren't representative.
- [ ] **~10 min** · Skim: [Gas Town](https://github.com/gastownhall/gastown) (README) — one of the swarm projects the blip names. Skim its concepts to see what a swarm needs around the agents: roles, a shared ledger of work in [[Beads]], and a way to merge parallel changes.

## Level 2 — The experiments (~45 min)

See what large swarms achieved, and what conditions made it possible.

- [ ] **~15 min** · Read: [Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents) (Wilson Lin, Cursor, Jan 2026, ~5 min) — cited by the blip. Hundreds of agents working for a week on one project, and what Cursor learned about coordinating them: which structures failed, and the planner and worker roles that worked.
- [ ] **~30 min** · Read: [Building a C compiler with parallel Claudes](https://www.anthropic.com/engineering/building-c-compiler) (Nicholas Carlini, Anthropic, Feb 2026, ~10 min) — cited by the blip. A researcher's account of agents writing a C compiler in parallel. Notice how much depended on existing test suites, which gave the agents clear, measurable feedback.

## Level 3 — Would it work for you? (~20 min)

Judge whether a project of yours has the conditions that made the experiments work.

- [ ] **~20 min** · **Do:** Pick a project you work on. Write down what the experiments had and you may not: a detailed specification that already exists, a comprehensive test suite, a way to merge parallel changes, and a budget for the tokens. For each, note whether you have it. Then write one sentence on whether a swarm, a small team of agents, or a single agent fits this project best.

## Wrap-up

This plan covers it. The swarms' speed also makes understanding harder to keep up, which is covered in [[Codebase cognitive debt]]. The simplest alternative, a single agent in a loop, is covered in [[Ralph loop]].

## Review the blip

- [ ] **~5 min** · Re-read [Coding agent swarms](https://www.thoughtworks.com/radar/techniques/coding-agent-swarms) now that you know the topic.

## Related blips

- **[[Team of coding agents]]**: the small, deliberate alternative that the blip contrasts with swarms.
- **[[Beads]]**: the issue tracker that Gas Town uses as its durable work ledger.
