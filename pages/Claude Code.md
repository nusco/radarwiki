- **Blip:** [Claude Code](https://www.thoughtworks.com/radar/tools/claude-code)
- **Time:** ~2 hours 40 minutes
- **Radar edition:** November 2025 and April 2026
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you're a developer who has used an AI coding assistant.

A long plan for a single tool, because Claude Code became the reference point for coding agents, and many other plans in this wiki build on it.

---

## Current state (late 2026)

Anthropic released Claude Code in February 2025, as a coding agent that runs in the terminal, and it spread fast: the Radar put it in Trial in November 2025 and in Adopt in April 2026, calling it the benchmark that other agents are measured against. Many features that other tools later copied started here, like skills, subagents, hooks and agent teams, and it now also runs in IDEs, a desktop app and the browser. Teams use it beyond code, for specifications, infrastructure and documentation. Competition is strong, from OpenAI Codex, Cursor, OpenCode, Pi and others. Claude Code isn't in the November 2026 Radar, which for a tool in Adopt most likely means it's simply established. The open problem is how teams keep control of what it produces.

## Level 1 — What it is (~45 min)

Explain what makes an agent different from a coding assistant, and how Claude Code is designed.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/claude-code) (~4 min for both versions) — read the April 2026 version, and note the warning: agentic coding shifts effort to specifying intent and reviewing, and invites complacency.
- [ ] **~40 min** · Watch: [Claude Code & the evolution of agentic coding](https://www.youtube.com/watch?v=Lue8K2jqfKk) (Boris Cherny, AI Engineer World's Fair, Jun 2025, 18 min) — the creator of Claude Code on why it's deliberately unopinionated and terminal-first, and how he expects programming to change as the model improves. Some features shown have changed since, but the design ideas haven't.

## Level 2 — Use it well (~1 hour 20 min)

Set up Claude Code for a real project, and work with it the way its team recommends.

- [ ] **~40 min** · Read: [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) (Claude Code docs, ~15 min for these sections) — the official guide, kept up to date. Read "Tell Claude what it can't see", "Give Claude a check to run" and "Steer the session". They cover the three habits that matter most: give the agent context, give it a way to verify its work, and keep it on track.
- [ ] **~40 min** · **Do:** Pick a small but real task in a project of yours, like a bug fix or a small feature. In Claude Code, ask it to explore the code and make a plan before it writes anything, and correct the plan. Make sure it can run the tests, then let it implement the change and verify it. Finally, add two or three lines to the project's `CLAUDE.md` with what it couldn't have known by itself. Done when the change is merged, or you've decided why it shouldn't be.

## Level 3 — A practitioner's view (~35 min)

Learn what makes a codebase and a workflow agent-friendly.

- [ ] **~35 min** · Read: [Agentic Coding Recommendations](https://lucumr.pocoo.org/2025/6/12/agentic-coding/) (Armin Ronacher, Jun 2025, ~11 min) — an experienced developer's notes after months of daily use: simple code and simple tools work best with agents, and some languages and setups work better than others. It's from mid-2025, so some tool details have changed, but the advice holds.

## Wrap-up

This plan covers the tool itself. Its main features each have their own plan, and the best way to go deeper is to pick the ones you need: [[Agent Skills]], [[Subagents for better context management]], [[Team of coding agents]], [[Feedback sensors for coding agents]] (hooks), [[Agent sandboxing]], [[Claude Code plugin marketplace]], [[Code intelligence as agentic tooling]] and [[Curated shared instructions for software teams]].

## Review the blip

- [ ] **~5 min** · Re-read [Claude Code](https://www.thoughtworks.com/radar/tools/claude-code) now that you know the topic.

## Related blips

- **[[OpenAI Codex]]**: OpenAI's coding agent, one of the main alternatives in the growing landscape of CLI agents.
- **[[OpenCode]]**: an open-source coding agent for the terminal, another alternative.
- **[[Pi]]**: a minimal, extensible coding agent, another of the CLI agents the blip names.
- **[[Coding agent swarms]]**: Claude Code's agent teams are one way to run many agents in parallel.
- **[[Complacency with AI-generated code]]**: the risk the blip warns about when developers delegate implementation to an agent.
- **[[Context engineering]]**: how teams manage what Claude Code knows, to make its work more reliable.
- **[[Progressive context disclosure]]**: loading context only when needed, as Claude Code's skills do.
- **[[Curated shared instructions for software teams]]**: sharing instructions across a team, through files like `CLAUDE.md`.
