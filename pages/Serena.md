- **Blip:** [Serena](https://www.thoughtworks.com/radar/tools/serena)
- **Time:** ~50 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

---

## Current state (late 2026)

Serena isn't in the April 2026 or November 2026 Radars on its own. Instead, the April 2026 Radar has a broader technique, *Code intelligence as agentic tooling*, that covers Serena alongside LSP integrations in Claude Code and OpenCode, the JetBrains MCP server, and OpenRewrite. Serena itself has reached version 2, with a new interface. For a generalist, the lesson is the technique more than the tool: deterministic tools that understand code save tokens and avoid broken edits. That's [[Context engineering]] applied to code.

## Level 1 — What it is, and why (~20 min)

Explain why coding agents benefit from working with symbols (functions, classes, references) instead of searching and replacing text.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/serena) (~1 min).
- [ ] **~15 min** · Skim: [Serena's tools](https://oraios.github.io/serena/01-about/035_tools.html) (Serena docs, ~10 min) — the list the blip links to, which has since moved from the README to the docs. Look at `find_symbol`, `find_referencing_symbols` and `insert_after_symbol`, and compare them with the "read file" and "replace text" tools your agent uses by default.

## Level 2 — Try it (~30 min)

Use Serena's symbol-level tools on a real codebase.

How agents use language servers in general, including Claude Code's built-in plugins, is covered in [[Code intelligence as agentic tooling]].

- [ ] **~30 min** · **Do:** If you work on a large codebase, install Serena (`uv tool install -p 3.13 serena-agent`, then `serena init`) and try a cross-file rename with it. Its advantage is small on small projects.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~10 min** · Re-read [Serena](https://www.thoughtworks.com/radar/tools/serena) now that you know the topic.

## Related blips

- **[[Code intelligence as agentic tooling]]**: the technique that Serena implements, giving agents IDE-like operations on code.
- **[[Claude Code]]**: one of the coding agents that Serena equips.
