- **Blip:** [Software engineering agents](https://www.thoughtworks.com/radar/tools/software-engineering-agents)
- **Time:** ~1 hour 35 minutes
- **Radar edition:** October 2024 and April 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-14
- **Status:** #undone

This plan assumes that you're a developer who has used an AI coding assistant, at least for code completion.

---

## Current state (late 2026)

This blip catches the moment when AI coding tools went from suggesting snippets to making changes on their own. In October 2024, the Radar doubted the promise of agents that take a ticket and deliver a pull request. By April 2025 it found that the real progress was in supervised agents: modes in IDEs like Cursor, Cline and Windsurf where a developer chats with an agent that edits many files, runs the tests and fixes its own errors. Things moved fast from there. Terminal agents like [[Claude Code]] (February 2025) and OpenAI Codex became the reference point, autonomous background agents became usable for small tasks, and today the Radar just calls them "coding agents", with many blips about how to steer them. The tools in this blip have changed, but its two modes, supervised and autonomous, still frame how teams use agents.

## Level 1 — From assistant to agent (~30 min)

Tell what makes an agent different from a coding assistant, and what the first supervised agent modes looked like.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/software-engineering-agents) (~4 min for both versions) — read October 2024 for the original promise, then April 2025 for what actually worked, and its advice: small problem scopes, low-abstraction prompts, disciplined review.
- [ ] **~20 min** · Read: [Expanding the solution size with multi-file editing](https://martinfowler.com/articles/exploring-gen-ai/11-multi-file-editing.html) (Birgitta Böckeler, martinfowler.com, Nov 2024, ~6 min) — a concrete walkthrough of the step just before agents: describe a change, let the tool edit several files, review the diffs. Note her thoughts on the right size of a change, which apply to agents too.

## Level 2 — Working with a supervised agent (~30 min)

Know where an agent needs a developer's steering, so you can work with one without losing control.

- [ ] **~30 min** · Read: [The role of developer skills in agentic coding](https://martinfowler.com/articles/exploring-gen-ai/13-role-of-developer-skills.html) (Birgitta Böckeler, martinfowler.com, Mar 2025, ~9 min) — months of daily use of the agentic modes in Cursor, Windsurf and Cline, the tools the blip names. She sorts the agent's missteps by their impact radius: on your own speed, on the team's flow, and on long-term maintainability. Note which ones you'd catch yourself.

## Level 3 — Autonomous background agents (~35 min)

See what happens when the agent works alone and hands you a pull request.

- [ ] **~35 min** · Read: [Autonomous coding agents: A Codex example](https://www.martinfowler.com/articles/exploring-gen-ai/autonomous-agents-codex-example.html) (Birgitta Böckeler, martinfowler.com, Jun 2025, ~11 min) — she follows one OpenAI Codex run step by step, from reading the repository to opening a pull request, and separates supervised agents from autonomous ones. Read it for what an unsupervised agent gets right, and what it gets wrong without anyone noticing.

## If you have extra time

- [ ] **~45 min** · Read: [The death of the junior developer](https://sourcegraph.com/blog/the-death-of-the-junior-developer) (Steve Yegge, Sourcegraph, Jun 2024, ~15 min) — the post that coined "chat-oriented programming" (CHOP), the name the April 2025 blip uses for supervised agents. It's deliberately provocative, and Yegge calls it speculative, but it shows how the shift felt at the time.
- [ ] **~10 min** · Skim: [SWE-bench](https://www.swebench.com/) — the benchmark that the October 2024 blip cites: agents try to resolve real GitHub issues. Look at what a task is and which tools are on the leaderboard, and, as the blip says, take the numbers with a grain of salt.

## Wrap-up

This plan covers the idea and its history. A single coding agent in depth is covered in [[Claude Code]], and the rest of the wiki's agent plans start there. The agent betas that the October 2024 blip lists (GitHub Copilot Workspace, qodo flow, Tabnine's Jira agents, Amazon Q Developer's agent) are left out: they were early experiments that today's agents replaced.

## Review the blip

- [ ] **~5 min** · Re-read [Software engineering agents](https://www.thoughtworks.com/radar/tools/software-engineering-agents) now that you know the topic.

## Related blips

- **[[Cursor]]**: one of the leading IDEs with a supervised agentic mode.
- **[[Cline]]**: an open-source agent in the IDE, another of the leading tools.
- **[[Windsurf]]**: an AI-first IDE with an agentic mode, another of the leading tools.
- **[[GitHub Copilot]]**: slightly behind in agentic modes in April 2025, but catching up.
- **[[Claude Sonnet]]**: the state-of-the-art model series for agentic coding in April 2025.
- **[[AI-friendly code design]]**: agents work best on well-structured, well-tested codebases.
- **[[Complacency with AI-generated code]]**: as agents get better, the risk grows that developers stop reviewing what they write.
