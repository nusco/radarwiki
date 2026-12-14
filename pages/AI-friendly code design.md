- **Blip:** [AI-friendly code design](https://www.thoughtworks.com/radar/techniques/ai-friendly-code-design)
- **Time:** ~1 hour 25 minutes
- **Radar edition:** April 2025
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-14
- **Status:** #undone

This plan assumes that you use a coding agent, for example [[Claude Code]].

---

## Current state (late 2026)

As coding agents got better at large changes, a tempting argument spread: if AI writes and changes the code, why care whether humans can read it? In April 2025 the Radar answered that agents also work better on well-factored code, and that the AI-friendly patterns so far are the old good practices: expressive names, modularity, no duplication. Since then, the evidence has grown. Research from CodeScene found that AI refactorings fail more often on unhealthy code, and practitioners measured that agents spend fewer tokens on well-structured code. The blip isn't in the newer Radars, but the idea lives on in blips like [[CodeScene]] and [[Codebase cognitive debt]].

## Level 1 — What it is (~20 min)

Know why code quality still matters when an agent writes the code.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/ai-friendly-code-design) (~2 min) — the argument, and the three practices that help both humans and agents.
- [ ] **~15 min** · Read: [I still care about the code](https://martinfowler.com/articles/exploring-gen-ai/i-still-care-about-the-code.html) (Birgitta Böckeler, martinfowler.com, Jul 2025, ~4 min) — a short answer to "we won't need to look at the code anymore": LLMs aren't compilers, so using them is constant risk assessment. Try her on-call question on your current project.

## Level 2 — The evidence (~35 min)

See what good design saves an agent, in tokens and in mistakes.

- [ ] **~35 min** · Read: [The Economic Benefit of Refactoring](https://martinfowler.com/articles/exploring-gen-ai/refactoring-economic-benefit.html) (Giles Edwards-Alexander, martinfowler.com, Jul 2026, ~12 min) — a Thoughtworks CTO had agents write a 150,000-line app, then refactored a 17,000-line file step by step, asking a fresh agent to make the same change after each step. The input tokens dropped by 83%. Note why: the agent read less code, not because there was less code, but because it could find the part it needed.

For the research on code health and AI refactoring, see [[CodeScene]].

## Level 3 — Try it (~30 min)

Measure the difference design makes on your own code.

- [ ] **~30 min** · **Do:** In one of your projects, pick a file that's hard to change: long, badly named, or full of duplication. Ask your coding agent for a small change in it, in a fresh session, and note how much it read, how many tokens it used, and whether the change was right. Undo the change. Then refactor the file with the blip's practices (or let the agent do it, under your review), and ask a fresh session for the same change. Done when you can say whether the refactoring paid off.

## If you have extra time

- [ ] **~30 min** · Read: [Assessing internal quality while coding with an agent](https://martinfowler.com/articles/exploring-gen-ai/ccmenu-quality.html) (Erik Doernenburg, martinfowler.com, Jan 2026, ~9 min) — the other side of the topic: what an agent does to the internal quality of a codebase, as an experienced developer reviews an agent's code in a real Swift app.

## Wrap-up

This plan covers it. Showing the agent working examples of good code is covered in [[Anchoring coding agents to a reference application]], and Armin Ronacher's advice on keeping code simple for agents in [[Claude Code]].

## Review the blip

- [ ] **~5 min** · Re-read [AI-friendly code design](https://www.thoughtworks.com/radar/techniques/ai-friendly-code-design) now that you know the topic.

## Related blips

- **[[Software engineering agents]]**: they're increasingly able to make large changes, and they work best on well-structured codebases.
- **[[Complacency with AI-generated code]]**: developers reluctant to review large AI-made changes is the reason the blip gives for caring about design.
