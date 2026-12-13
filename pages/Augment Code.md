- **Blip:** [Augment Code](https://www.thoughtworks.com/radar/tools/augment-code)
- **Time:** ~1 hour
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you use an AI coding assistant or agent, such as [[Claude Code]].

---

## Current state (late 2026)

Augment Code is a commercial AI coding assistant built for large codebases. Its differentiator is context: it keeps a real-time index of a whole codebase, updated within seconds of changes, so it can retrieve the right code for a question or an edit, and it connects to GitHub, Jira, Confluence and MCP tools. The November 2025 Radar put it in Assess, for its context engineering and its help with complex, multi-step changes. Like many coding tools, Augment has since expanded into agents across the delivery process, from code review to incidents, under the "software factory" label. Competition is intense, from Claude Code, Cursor and others. It isn't in the 2026 Radars.

## Level 1 — Context at scale (~25 min)

Explain why retrieving the right context is the hard part in a large codebase.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/augment-code) (~1 min) — the real-time index, the integrations, and the guidance for complex changes.
- [ ] **~20 min** · Read: [A real-time index for your codebase](https://www.augmentcode.com/blog/a-real-time-index-for-your-codebase-secure-personal-scalable) (Markus Rabe, Augment Code, Jan 2025, ~7 min) — linked by the blip. How Augment keeps a per-developer index of a large codebase current, and secure. It's a vendor's engineering post, so read it for the problem and the design.

## Level 2 — Compare it with your agent (~35 min)

Ask Augment and your usual agent the same questions about a large codebase.

- [ ] **~35 min** · **Do:** Install Augment's extension or CLI, on a trial if your team doesn't have it, and open the largest codebase you work on. Ask it and your usual coding agent the same three questions that need context from many files, like "where is a user's permission checked before an order is placed?". Compare how fast and how accurately each answers, and what each had to read. Done when you can say whether better retrieval makes a difference for your codebase.

## Wrap-up

This plan covers it. The general problem of giving a model the right context is covered in [[Context engineering]].

## Review the blip

- [ ] **~5 min** · Re-read [Augment Code](https://www.thoughtworks.com/radar/tools/augment-code) now that you know the topic.

## Related blips

- **[[Model Context Protocol (MCP)]]**: Augment supports MCP for connecting external tools.
- **[[Context engineering]]**: Augment's main strength is retrieving the right context from a large codebase.
- **[[Claude Sonnet]]**: one of the model families Augment runs on.
