- **Blip:** [Pencil](https://www.thoughtworks.com/radar/tools/pencil)
- **Time:** ~45 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you use a coding agent such as [[Claude Code]] or [[Cursor]].

---

## Current state (late 2026)

Pencil is a design canvas for developers who work with coding agents: designs live in the repository as open JSON files (`.pen`), and a local MCP server lets agents read and change the canvas, not just look at it. The April 2026 Radar put it in Assess, for teams without dedicated designers or developers with design skills, while noting that Figma remains the standard for large design systems and collaboration across roles. Since then, Pencil has been renamed **pen.dev**, and it now works with many models, through MCP, a CLI or a chat subscription. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Explain what makes Pencil developer-centric, compared with Figma.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/pencil) (~1 min) — read and write access through MCP, design files in the repository, and who it suits.
- [ ] **~10 min** · Read: [.pen Files](https://docs.pencil.dev/core-concepts/pen-files) (pen.dev docs, ~4 min) — the open format that makes designs versionable alongside code.

## Level 2 — Try it (~30 min)

Design a screen with an agent on the canvas, and turn it into code.

- [ ] **~30 min** · **Do:** Install pen.dev, connect it to your coding agent, and ask the agent to design a simple screen, like a settings page, on the canvas. Adjust it by hand, then follow [Design ↔ Code](https://docs.pencil.dev/design-and-code/design-to-code) (pen.dev docs) to turn it into code in a project of yours. Commit the `.pen` file next to the code, and look at the diff. Done when you can say whether this beats describing the screen to the agent in words.

## Wrap-up

This plan covers it. For teams with designers, Figma's own AI prototyping is covered in [[Figma Make]].

## Review the blip

- [ ] **~5 min** · Re-read [Pencil](https://www.thoughtworks.com/radar/tools/pencil) now that you know the topic.

## Related blips

- **[[Cursor]]**: one of the coding agents that Pencil integrates with.
- **[[Claude Code]]**: another coding agent that can read and edit Pencil's canvas through MCP.
- **[[Figma]]**: the standard design tool, which only offers agents read access, while Pencil offers write access too.
- **[[Figma Make]]**: Figma's design-to-code tool, which Pencil resembles with a more developer-centric approach.
