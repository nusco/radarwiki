- **Blip:** [Categorization & prioritization of technical debt](https://www.thoughtworks.com/radar/techniques/categorization-prioritization-of-technical-debt)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** January 2011 to March 2012 (three editions)
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-09
- **Status:** #undone

This plan assumes that you've worked on a codebase that was hard to change.

---

## Current state (late 2026)

Ward Cunningham coined "technical debt" in 1992: shortcuts in a codebase are like a loan, and the extra effort they cause on every later change is the interest. The metaphor became so popular that it lost precision, and "technical debt" came to mean any problem in the code. The blip's answer, to sort the debt into kinds and prioritize it like user stories, is now common practice, and tools help. Static analyzers estimate debt in hours, and tools like CodeScene find "hotspots", code that is both messy and changed often, where the interest is highest. The Radar later suggested tracking the health of a system rather than its debt. Coding agents add a new twist: they can produce code, and debt, much faster than people can understand it.

## Level 1 — The metaphor (~25 min)

What technical debt is, from the people who shaped the idea.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/categorization-prioritization-of-technical-debt) (~1 min) — the March 2012 version. Note the risk it starts from: the term has become a catch-all.
- [ ] **~10 min** · Watch: [Debt Metaphor](https://www.youtube.com/watch?v=pqeJFYwnkjE) (Ward Cunningham, Feb 2009, 4 min) — the inventor of the metaphor explains what he meant, which is not the same as writing bad code.
- [ ] **~10 min** · Read: [Technical Debt](https://martinfowler.com/bliki/TechnicalDebt.html) (Martin Fowler, May 2019, ~5 min) — principal and interest, and why the interest, not the size of the mess, decides what to fix first.

## Level 2 — Categorize and prioritize (~50 min)

Sort your own debt, and decide what to pay back.

- [ ] **~10 min** · Read: [Technical Debt Quadrant](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html) (Martin Fowler, Oct 2009, ~3 min) — a simple way to categorize debt: reckless or prudent, deliberate or inadvertent.
- [ ] **~40 min** · **Do:** List five pieces of technical debt in a codebase you know. For each, place it in Fowler's quadrant, and estimate its interest (how often you touch that code, and how much it slows you down) and its principal (what fixing it would cost). Done when you've ranked the five by interest compared to principal, and written the top one as a story that a product owner could prioritize.

## Wrap-up

This plan covers it. Finding hotspots automatically is in [[CodeScene]], and the newer kind of debt that comes from code nobody understands is in [[Codebase cognitive debt]].

## Review the blip

- [ ] **~5 min** · Re-read [Categorization & prioritization of technical debt](https://www.thoughtworks.com/radar/techniques/categorization-prioritization-of-technical-debt) now that you know the topic.

## Related blips

- **[[Tracking health over debt]]**: a later blip that suggests tracking the health of a system rather than its debt.
- **[[CodeScene]]**: a tool that finds the code where technical debt costs the most.
- **[[Codebase cognitive debt]]**: a recent blip on the debt of code that the team no longer understands, often written by agents.
