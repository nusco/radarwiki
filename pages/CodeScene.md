- **Blip:** [CodeScene](https://www.thoughtworks.com/radar/tools/codescene)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know the idea of hotspots from version control history, as covered in [[Visualization and metrics]].

---

## Current state (late 2026)

CodeScene is the commercial tool of Adam Tornhill, who wrote *Your Code as a Crime Scene*: it combines code complexity with Git history to find hotspots, the complex code that changes most often. The Radar covered the idea in 2017, as social code analysis. In April 2026 it put CodeScene itself in Assess for a new reason: its CodeHealth metric seems to predict where coding agents can refactor safely, since AI refactorings fail more often on unhealthy code. Most of the evidence comes from CodeScene's own research, so treat the numbers with care. The tool has a free tier for open-source projects. It isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Explain what CodeScene measures, and why it matters for coding agents.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/codescene) (~1 min) — behavioral code analysis, hotspots, and CodeHealth as a guardrail for agents.
- [ ] **~15 min** · Skim: [Code Health](https://codescene.io/docs/guides/technical/code-health.html) (CodeScene docs) — what goes into the 1-to-10 score, and which code smells it looks for. Read the first sections, and skip the full list of smells.

## Level 2 — The evidence (~30 min)

See what the research says about code health and AI.

- [ ] **~15 min** · Read: [Producing Healthy Code with Artificial Intelligence Costs Fewer Tokens](https://www.infoq.com/news/2026/11/healthy-code-ai-tokens/) (Ben Linders, InfoQ, Nov 2026, 4 min) — a summary of Tornhill's talk on AI-friendly code: why agents' speed gains fade as complexity grows, and why healthy code takes fewer tokens to change.
- [ ] **~15 min** · Read: [Code for Machines, Not Just Humans](https://arxiv.org/abs/2601.02200) (Markus Borg, Nadim Hagatulah, Adam Tornhill and Emma Söderberg, Jan 2026, ~3 min for the abstract) — the study behind the claim: LLM refactorings of thousands of files were more often correct on code with higher CodeHealth. Read the abstract, and skim the conclusions in the [full text](https://arxiv.org/html/2601.02200v1). Note that some of the authors work at CodeScene.

## Level 3 — Try it (~30 min)

Look at a codebase through CodeScene, and decide where an agent can work safely.

- [ ] **~30 min** · **Do:** Run CodeScene on a repository, with its free trial or its free tier for an open-source project. Look at the hotspots and the CodeHealth of the files you know. Pick one file you'd let a coding agent refactor, and one you'd clean up by hand first. Then compare with your own judgment: did the tool tell you anything you didn't know?

## Wrap-up

This plan covers it. Prioritizing technical debt is covered in [[Categorization & prioritization of technical debt]].

## Review the blip

- [ ] **~5 min** · Re-read [CodeScene](https://www.thoughtworks.com/radar/tools/codescene) now that you know the topic.

## Related blips

- **[[Social code analysis]]**: the 2017 technique that CodeScene implements, now back in the spotlight with coding agents.
- **[[AI-friendly code design]]**: CodeScene now provides guidance on code that agents can change safely.
