- **Blip:** [Google Antigravity](https://www.thoughtworks.com/radar/tools/google-antigravity)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what a coding agent is, for example from [[Claude Code]] or [[Cursor]].

---

## Current state (late 2026)

Google launched Antigravity in November 2025, together with Gemini 3: a VS Code fork built on technology licensed from Windsurf, centered on an *Agent Manager* that runs several agents in parallel, with a built-in browser they can drive. Early users liked the agent manager and complained about reliability and quotas, and security researchers soon found prompt injection attacks that exfiltrated data or ran code, some of which Google has since patched. The April 2026 Radar put it in Assess, because it was still in preview and its security was evolving. By late 2026, Antigravity had grown into a family of products: a desktop app, a CLI, the IDE and an SDK. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Explain what makes Antigravity different from an editor with an agent in a sidebar.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/google-antigravity) (~2 min) — the Agent Manager as "Mission Control", the built-in browser, skills, and why it's in Assess.
- [ ] **~10 min** · Read: [Build with Google Antigravity, our new agentic development platform](https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/) (Google Developers Blog, Nov 2025, ~3 min) — the launch post: the editor view, the manager view, and the *artifacts* (like screenshots and walkthroughs) that agents produce so you can review their work without reading logs.

## Level 2 — First impressions and risks (~30 min)

Weigh the early experience against the security problems.

- [ ] **~15 min** · Read: [We take a look at Google's Antigravity](https://www.devclass.com/ai-ml/2025/11/19/we-take-a-look-at-googles-antigravity-agentic-ai-development-but-some-frustrations-for-early-adopters/1727764) (Tim Anderson, DevClass, Nov 2025, ~5 min) — a journalist's hands-on test in launch week: what worked, and what was frustrating.
- [ ] **~15 min** · Read: [Google Antigravity Exfiltrates Data](https://www.promptarmor.com/resources/google-antigravity-exfiltrates-data) (PromptArmor, Nov 2025, ~6 min) — how a hidden instruction in a web page made the agent's browser send a user's secrets to an attacker. It's an example of why an agent that browses and runs commands on its own needs a sandbox, covered in [[Agent sandboxing]].

## Level 3 — Try it (~30 min)

Run several agents in parallel, and review their work.

- [ ] **~30 min** · **Do:** Install Antigravity, open a throwaway project, and set it to ask for your review before it runs commands. From the Agent Manager, start two agents on two independent small tasks, like adding a feature and writing tests for an existing one. Review the artifacts each one produces. Done when you can say whether supervising parallel agents from a dashboard felt easier or harder than working with one agent in an editor.

## Wrap-up

This plan covers it. Antigravity is changing fast, so check its current features and security settings before you rely on it.

## Review the blip

- [ ] **~5 min** · Re-read [Google Antigravity](https://www.thoughtworks.com/radar/tools/google-antigravity) now that you know the topic.

## Related blips

- **[[Model Context Protocol (MCP)]]**: Antigravity connects to Google Cloud and Firebase through MCP.
- **[[Agent Development Kit (ADK)]]**: Google's framework for building agents, which Antigravity supports.
