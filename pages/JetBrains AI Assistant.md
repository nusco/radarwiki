- **Blip:** [JetBrains AI Assistant](https://www.thoughtworks.com/radar/tools/jetbrains-ai-assistant)
- **Time:** ~45 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you use a JetBrains IDE, such as IntelliJ IDEA, PyCharm or WebStorm.

---

## Current state (late 2026)

JetBrains AI Assistant is the AI coding assistant built into JetBrains IDEs: completion, chat with the project as context, generating tests and commit messages, and explaining code. When the blip came out, it ran on third-party models from OpenAI and Google, which some clients couldn't accept. Much has changed since. In 2025 JetBrains added Junie, a coding agent, a free tier with unlimited local code completion and a quota of cloud credits, support for local models, and "bring your own key" for third-party model providers. Claude Code and other agents can also run inside its IDEs. Its competition is fierce: AI-first editors like [[Cursor]], and agents that work in any editor, like [[Claude Code]]. Its strength is the depth of JetBrains' code analysis and refactoring.

## Level 1 — What it is (~10 min)

Know what AI features JetBrains IDEs offer today.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/jetbrains-ai-assistant) (~1 min) — test generation, style consistency, and the concern about third-party models.
- [ ] **~5 min** · Skim: [About AI Assistant](https://www.jetbrains.com/help/ai-assistant/about-ai-assistant.html) (JetBrains docs) — the features, the models it can use, and how it relates to Junie.

## Level 2 — Try it (~30 min)

Use it on a real task, and compare it with what you use now.

- [ ] **~30 min** · **Do:** In your JetBrains IDE, enable AI Assistant with the free tier, or with your own model provider's key. Use it to generate tests for a class you know well, then ask the chat to explain a piece of code you don't. Try a small multi-file change with Junie, the agent. Done when you can say how it compares with the coding assistant or agent you use today, and whether its model options fit your organization's rules on code confidentiality.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [JetBrains AI Assistant](https://www.thoughtworks.com/radar/tools/jetbrains-ai-assistant) now that you know the topic.

## Related blips

- **[[GitHub Copilot]]**: the coding assistant that JetBrains AI Assistant is most often compared with, also available in JetBrains IDEs.
