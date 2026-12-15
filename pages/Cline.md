- **Blip:** [Cline](https://www.thoughtworks.com/radar/tools/cline)
- **Time:** ~1 hour
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what a coding agent is, from [[Software engineering agents]] or from using one like [[Claude Code]]. The exercise needs an API key for an LLM provider.

---

## Current state (late 2026)

Cline started in 2024 as an open-source VS Code extension, originally called Claude Dev, and it was one of the first agents that could read a codebase, edit files and run commands from a chat in the IDE. You bring your own model and API key, and pay for the tokens yourself, which is why the blip warns about cost. It inspired popular forks, such as Roo Code and Kilo Code. Since the blip, Cline has outgrown the editor: it has a terminal version (CLI 2.0, February 2026), and it was rebuilt in 2026 on its own agent runtime, which also powers a desktop app with parallel sessions. It's still open source, and it competes with commercial agents like [[Cursor]] and [[Claude Code]].

## Level 1 — What it is (~15 min)

Know what Cline is, and how it differs from other coding agents.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/cline) (~2 min) — Plan & Act mode, transparent token usage, MCP, and the warnings about cost and rate limits.
- [ ] **~10 min** · Skim: [Cline](https://github.com/cline/cline) (README) — how the project describes itself today, and the ways you can run it.

## Level 2 — Plan and act (~45 min)

Use Cline to plan and implement a small change, and watch what it costs.

- [ ] **~10 min** · Read: [Plan & Act Mode](https://docs.cline.bot/core-workflows/plan-and-act) (Cline docs, ~5 min for the first sections) — why Cline separates thinking from doing, and when to switch between the two modes.
- [ ] **~35 min** · **Do:** Install the Cline extension in VS Code, following [Installing Cline](https://docs.cline.bot/getting-started/installing-cline) (Cline docs), and connect it to a model provider with your own key. In a project of yours, use Plan mode to agree on a small feature or fix, then switch to Act mode and let Cline implement it, approving its file edits and commands. Keep an eye on the token and cost counter as you go. Done when the change works, and you can say what it cost and how that compares with the agent you normally use.

## Wrap-up

This plan covers it. Cline's many alternatives are compared in [[Software engineering agents]].

The blip suggests [[OpenRouter]] to work around rate limits. It has its own plan.

## Review the blip

- [ ] **~5 min** · Re-read [Cline](https://www.thoughtworks.com/radar/tools/cline) now that you know the topic.

## Related blips

- **[[Software engineering agents]]**: the category of supervised agents where Cline is one of the strongest contenders.
- **[[Model Context Protocol (MCP)]]**: Cline integrates MCP servers to extend what the agent can do.
- **[[OpenRouter]]**: an API provider with better rate limits, which the blip recommends using with Cline.
