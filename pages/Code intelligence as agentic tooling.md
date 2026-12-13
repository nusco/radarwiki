- **Blip:** [Code intelligence as agentic tooling](https://www.thoughtworks.com/radar/techniques/code-intelligence-as-agentic-tooling)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you use a coding agent such as [[Claude Code]].

---

## Current state (late 2026)

Coding agents mostly navigate code with text search, and edit it by rewriting text, even when an IDE could do the same job in one precise step. In 2025, tools like [[Serena]] started giving agents IDE-like operations through language servers, and by early 2026 Claude Code, [[OpenCode]] and JetBrains IDEs offered them out of the box. The April 2026 blip gathered these into one technique. In November 2026, the Radar followed up with [[Graph-grounded codebase reasoning]], which gives agents a map of a whole codebase. Language-server support is now common in coding agents, but having the tools doesn't guarantee the agent uses them, so it's worth checking.

## Level 1 — What it is, and how to try it (~30 min)

Explain why agents waste tokens without code intelligence, and give your agent a language server.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/code-intelligence-as-agentic-tooling) (~2 min) — why text search and text edits are a poor fit for code, and the options: LSP integrations, MCP servers that expose an IDE, and codemod tools.
- [ ] **~25 min** · Skim: [Code intelligence plugins](https://code.claude.com/docs/en/plugins/code-intelligence) (Claude Code docs, ~7 min for the first sections) — Claude Code's built-in way to give the agent a language server. Skim the page, then install the plugin for a language you use, and ask Claude Code to find every caller of a function in a project you know. Check whether it used the language server or fell back to text search.

## Level 2 — Beyond the language server (~35 min)

Know when a codemod tool beats both the agent and the language server.

- [ ] **~10 min** · Read: [Lossless Semantic Trees (LST)](https://docs.openrewrite.org/concepts-and-explanations/lossless-semantic-trees) (OpenRewrite docs, ~2 min) — the richer representation the blip mentions: types and formatting together, so a large refactoring can be applied deterministically across a codebase without breaking its style.
- [ ] **~25 min** · **Do:** In a project of yours, ask your agent to rename a widely used function or type, once with code intelligence and once telling it to use only text search and edits (in a fresh session each time). Compare how many steps and tokens each run takes, and whether anything broke. Then write down one refactoring in your codebase that you'd rather hand to a deterministic tool than to the agent.

## Wrap-up

This plan covers the technique. The tools it names have their own plans: [[Serena]], an MCP server for symbol-level operations, and [[OpenCode]]. JetBrains IDE users can try the [IDE's MCP server](https://www.jetbrains.com/help/idea/mcp-server.html), which exposes navigation and refactoring to external agents.

## Review the blip

- [ ] **~5 min** · Re-read [Code intelligence as agentic tooling](https://www.thoughtworks.com/radar/techniques/code-intelligence-as-agentic-tooling) now that you know the topic.

## Related blips

- **[[Serena]]**: an MCP server that offers semantic code retrieval and editing, built on language servers.
- **[[Claude Code]]**: a coding agent that integrates with locally running language servers.
- **[[OpenCode]]**: another coding agent with language server integration.
