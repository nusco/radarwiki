- **Blip:** [Claude Sonnet](https://www.thoughtworks.com/radar/tools/claude-sonnet)
- **Time:** ~45 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've used an LLM chat assistant or a coding agent.

---

## Current state (late 2026)

Claude Sonnet is the middle tier of Anthropic's model families: more capable than the small, fast Haiku, cheaper and faster than the top-of-the-range Opus. Claude 3.5 Sonnet (June 2024) was the model that made Anthropic the favorite for coding, and it powered the first wave of coding agents such as Cline and Cursor's agent mode. The April 2025 blip covers 3.5 and the newly released 3.7, the first "hybrid" model that could answer directly or reason step by step. Since then, Anthropic has kept releasing new versions every few months: Sonnet 4, 4.5 and 4.6 in the Claude 4 family, then [Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5) in June 2026 and [Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5) in September 2026. The versions in the blip are retired, but the role is the same: the everyday workhorse for coding and agents.

## Level 1 — What it is (~20 min)

Know where Sonnet sits in the Claude family, and what it's used for.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/claude-sonnet) (~2 min) — what made 3.5 stand out for software development, and where it worked best.
- [ ] **~15 min** · Read: [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) (Claude docs, ~4 min) — how Anthropic positions its current models, and the criteria for picking one: capability, speed and cost.

## Level 2 — Compare it (~20 min)

See the difference between model tiers on your own work.

- [ ] **~20 min** · **Do:** Pick two tasks from your recent work: a routine one, like writing a test or summarizing a diff, and a hard one, like a design question or a tricky bug. Run each with the current Sonnet and the current Opus, in a chat app or your coding agent. Note the quality of the answers, the time they took and, if you can see it, the cost. Done when you can say which kinds of tasks you'd give to Sonnet by default.

## Wrap-up

This plan covers it. Picking the model per task is the topic of [[Blanket frontier model usage]], and Anthropic's coding agent is in [[Claude Code]].

The blip mentions Claude's "Artifacts" feature and its integration with GitHub Copilot. I left them out: they belong to the apps around the model, and both have changed since.

## Review the blip

- [ ] **~5 min** · Re-read [Claude Sonnet](https://www.thoughtworks.com/radar/tools/claude-sonnet) now that you know the topic.

## Related blips

- **[[Claude Code]]**: Anthropic's coding agent, which uses Sonnet as one of its main models.
- **[[Reasoning models]]**: Claude 3.7 Sonnet, released as the blip was written, was a hybrid of a traditional LLM and a reasoning model.
