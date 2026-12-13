- **Blip:** [Cursor](https://www.thoughtworks.com/radar/tools/cursor)
- **Time:** ~1 hour 25 minutes
- **Radar edition:** October 2024, April 2025 and April 2026
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what a coding agent is, for example from [[Claude Code]].

---

## Current state (late 2026)

Cursor started in 2023 as an AI-first fork of VS Code, by the startup Anysphere, and became one of the most popular AI coding tools. The Radar followed it from Assess (2024) to Adopt (April 2026), as it grew from smart completions into a full agent environment with plan mode, hooks, subagents and skills. Then the company changed hands: SpaceX acquired Cursor in August 2026, and at the end of November 2026, Cursor was renamed **Grok Build**. The company says the app itself is unchanged, and third-party models still work, but expect the name, the plans and the default models to keep shifting. Cursor isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Explain what Cursor offers compared with a terminal agent, and what changed in 2026.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/cursor) (~5 min for all versions) — read the April 2026 version, then skim the older ones to see Cursor grow from an AI editor into an agent environment. Note what the blip values: supervising an agent inside an IDE, inspecting each step, and rolling back.
- [ ] **~10 min** · Read: [Cursor is now Grok Build](https://grok.com/news/cursor-is-now-grok-build) (Grok, Nov 2026, ~5 min) — the announcement of the rename, and what changes and what doesn't. Read it as a company announcement: it's written to reassure customers.

## Level 2 — Work with its agent (~1 hour 5 min)

Use Cursor's agent the way its team recommends, and compare it with a terminal agent.

- [ ] **~35 min** · Read: [Best practices for coding with agents](https://cursor.com/blog/agent-best-practices) (Lee Robinson, Cursor, Jan 2026, ~12 min) — the Cursor team's guide: plan before coding, manage context, customize the agent with rules and skills, and review its work. Most of it applies to any coding agent.
- [ ] **~30 min** · **Do:** Install Cursor (now Grok Build) and open a project you know. Give its agent a small task in plan mode, edit the plan, and let it run. Then roll back to an earlier step and try a different approach. If you also use a terminal agent, give it the same task, and write down which one you'd rather supervise, and why.

## Wrap-up

This plan covers it. Cursor's main features are shared with other agents, and have their own plans: [[Agent Skills]], [[Feedback sensors for coding agents]] (hooks) and [[Claude Code plugin marketplace]] (Cursor has its own plugin marketplace too).

## Review the blip

- [ ] **~5 min** · Re-read [Cursor](https://www.thoughtworks.com/radar/tools/cursor) now that you know the topic.

## Related blips

- **[[Agent Skills]]**: teams package reusable instructions for Cursor's agent as skills.
- **[[Claude Code]]**: the terminal agent that the blip names as the other default choice next to Cursor.
