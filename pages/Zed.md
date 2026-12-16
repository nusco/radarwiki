- **Blip:** [Zed](https://www.thoughtworks.com/radar/tools/zed)
- **Time:** ~50 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you use a code editor such as Visual Studio Code daily.

---

## Current state (late 2026)

Zed is an open-source code editor written in Rust by the creators of Atom, the GitHub editor that Visual Studio Code eclipsed and that GitHub shut down in 2022. It draws its interface on the GPU, which makes it unusually fast, and has real-time collaboration built in: developers can join each other's workspace and edit together. It has invested heavily in AI: an agent panel, its own edit-prediction model, and the [[Agent Client Protocol (ACP)]], an open protocol it created so that any coding agent, such as Claude Code or Gemini CLI, can run inside an editor. It reached [version 1.0](https://zed.dev/blog/zed-1-0) in April 2026, on macOS, Linux and Windows, with a business plan for teams. The question the Radar asked remains open: whether teams will leave VS Code's huge ecosystem of extensions.

## Level 1 — What it is (~10 min)

Know what makes Zed different from VS Code.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/zed) (~1 min) — speed, built-in collaboration, and the pull of the VS Code ecosystem.
- [ ] **~5 min** · Read: [Zed is 1.0](https://zed.dev/blog/zed-1-0) (Zed blog, Apr 2026, ~3 min) — what the team means by 1.0, and where the editor is going.

## Level 2 — Work in it (~35 min)

Use Zed for real work, with its agent and its collaboration.

- [ ] **~35 min** · **Do:** Install Zed, open a project of yours, and do a small task in it, using the agent panel with a model or agent you already use. Then, if a colleague can join, start a shared session following [Collaboration](https://zed.dev/docs/collaboration/overview) (Zed docs) and edit together for ten minutes. Done when you know which VS Code extension you'd miss most, and whether Zed's speed and collaboration make up for it.

## Wrap-up

This plan covers it. Running coding agents inside an editor through an open protocol is covered in [[Agent Client Protocol (ACP)]].

## Review the blip

- [ ] **~5 min** · Re-read [Zed](https://www.thoughtworks.com/radar/tools/zed) now that you know the topic.

## Related blips

- **[[Visual Studio Code]]**: the dominant editor whose ecosystem Zed has to compete with.
