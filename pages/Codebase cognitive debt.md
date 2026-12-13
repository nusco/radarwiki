- **Blip:** [Codebase cognitive debt](https://www.thoughtworks.com/radar/techniques/codebase-cognitive-debt)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-12
- **Status:** #undone

---

## Current state (late 2026)

Technical debt lives in the code. Cognitive debt lives in people's heads: it's the gap between what a system does and what its team understands about how and why. The idea is old (Peter Naur argued in 1985 that a program's real "theory" lives in its developers, not in its code), but the term caught on in early 2026, as coding agents made changes faster than teams could follow them. The April 2026 Radar put it in Caution as an anti-pattern to watch for. It isn't in the November 2026 Radar, but several of its newer blips deal with the same worry, like [[Agent skill cognitive surrender]].

## Level 1 — What it is (~20 min)

Tell cognitive debt apart from technical debt, and say why AI makes it grow faster.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/codebase-cognitive-debt) (~1 min) — the reinforcing loop between cognitive and technical debt, and the countermeasures it lists.
- [ ] **~15 min** · Read: [How Generative and Agentic AI Shift Concern from Technical Debt to Cognitive Debt](https://margaretstorey.com/blog/2026/02/09/cognitive-debt/) (Margaret-Anne Storey, Feb 2026, ~4 min) — cited by the blip. A software engineering researcher on why the debt from going fast now lives in developers' minds, and what teams can do about it.

## Level 2 — The theory behind it (~45 min)

Understand why knowledge of a program can't be fully written down.

- [ ] **~45 min** · Read: [Programming as Theory Building](https://pages.cs.wisc.edu/~remzi/Naur.pdf) (Peter Naur, 1985, ~15 min) — a classic essay. Naur argues that programming is building a theory of how the program meets the world, that this theory lives in the programmers, and that a program dies when its team leaves, even if the code survives. Read it with AI-written code in mind: who holds the theory when an agent wrote the code?

## Level 3 — Check your own codebase (~25 min)

Measure the gap in a codebase you work on, and pick a countermeasure.

- [ ] **~25 min** · **Do:** Pick a part of a codebase you work on that changed a lot recently, ideally with AI help. Without looking at the code, write down how it works and why it's built that way. Then check your notes against the code, and mark what you got wrong or couldn't explain. Finally, choose one countermeasure from the blip for that part, like an architectural fitness function or a feedback sensor for your agent, and write what it would check.

## Wrap-up

This plan covers it. The countermeasures the blip lists have their own plans: [[Feedback sensors for coding agents]], [[Team cognitive load]] and [[Architectural fitness function]].

## Review the blip

- [ ] **~5 min** · Re-read [Codebase cognitive debt](https://www.thoughtworks.com/radar/techniques/codebase-cognitive-debt) now that you know the topic.

## Related blips

- **[[Coding agent swarms]]**: many agents changing code in parallel make cognitive debt grow even faster.
- **[[Complacency with AI-generated code]]**: accepting AI code without understanding it is how cognitive debt builds up.
- **[[Team cognitive load]]**: tracking how much a team must understand is one of the countermeasures.
- **[[Architectural fitness function]]**: automated checks that enforce key constraints, even when nobody remembers why they matter.
