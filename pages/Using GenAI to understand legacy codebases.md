- **Blip:** [Using GenAI to understand legacy codebases](https://www.thoughtworks.com/radar/techniques/using-genai-to-understand-legacy-codebases)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** April 2024 to November 2025 (four editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you use a coding agent, such as [[Claude Code]].

---

## Current state (late 2026)

Most of the attention on AI in software goes to writing code, but understanding old code may be worth as much: large legacy systems with missing or misleading documentation are expensive to change because nobody knows what they really do. The Radar followed the technique from Assess (April 2024) to Adopt (November 2025), as Thoughtworks teams used it on many client systems, from simple prompting of coding agents to knowledge graphs of a whole codebase, as in their CodeConcise tool. Today any coding agent can explore a codebase and explain it, and specialized tools exist for harder cases, like mainframes. The open question is how much to trust the explanations. The technique isn't in the 2026 Radars, which for an Adopt technique most likely means it's now a given.

## Level 1 — What it is (~10 min)

Know how the technique evolved, and what tools it relies on.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/using-genai-to-understand-legacy-codebases) (~5 min for all versions) — read the November 2025 version, then skim the older ones to see the technique move from experiments to a default.

## Level 2 — A real modernization (~45 min)

See how a team used AI to understand a legacy system, and what made it work.

- [ ] **~45 min** · Read: [Legacy Modernization meets GenAI](https://martinfowler.com/articles/legacy-modernization-gen-ai.html) (Alessio Ferri and others, martinfowler.com, Sep 2024, ~23 min in full, ~15 min for these sections) — Thoughtworks' experience with CodeConcise. Read "Problems that make modernization expensive" and "The Architecture of CodeConcise": why a graph of the code's structure beats raw text search, and how it's combined with an LLM. Skim the rest.

## Level 3 — Explore a codebase you don't know (~35 min)

Use a coding agent to understand unfamiliar code, and check what it tells you.

- [ ] **~35 min** · **Do:** Pick an old codebase you don't know well, at work or an open-source project. Ask your coding agent to explain three things: the main business rules in one module, what depends on a central component, and how a request flows through the system. Then verify each answer against the code. Done when you know which kind of question the agent answered reliably, and which you'd still check by hand.

## Wrap-up

This plan covers it. Tools that build on this technique have their own plans, such as [[Google Mainframe Assessment Tool]] for mainframes, and [[Code intelligence as agentic tooling]] for giving agents a structural view of the code. Using AI to change legacy code, rather than understand it, is covered in [[AI for code migrations]].

## Review the blip

- [ ] **~5 min** · Re-read [Using GenAI to understand legacy codebases](https://www.thoughtworks.com/radar/techniques/using-genai-to-understand-legacy-codebases) now that you know the topic.

## Related blips

- **[[Cursor]]**: one of the coding agents the blip names for exploring legacy code.
- **[[Claude Code]]**: another coding agent used to surface business rules and dependencies.
- **[[GitHub Copilot]]**: GitHub's assistant, promoted for modernizing legacy code.
- **[[Windsurf]]**: another AI coding tool the blip lists.
- **[[aider]]**: an open-source coding assistant the blip lists.
- **[[GraphRAG]]**: the more advanced approach, retrieval over a knowledge graph of the codebase.
- **[[Unblocked]]**: a platform that answers questions about a codebase from its code and conversations.
