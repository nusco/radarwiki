- **Blip:** [Mapping code smells to refactoring techniques](https://www.thoughtworks.com/radar/techniques/mapping-code-smells-to-refactoring-techniques)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what [[Agent Skills]] and an [[AGENTS-md|AGENTS.md]] are.

---

## Current state (late 2026)

Code smells and the refactorings that fix them go back to Martin Fowler and Kent Beck's *Refactoring* (1999), whose second edition (2018) is still the standard catalog. The new part, in April 2026, is giving that map to a coding agent: left alone, an agent fixes a smell with whatever generic pattern its training data suggests, which often clashes with old stacks or a team's own standards. The technique isn't in the November 2026 Radar, but its idea lives on in tools like [[Habit Hooks]], which turn linter findings into smell-specific coaching for the agent.

## Level 1 — Smells and their refactorings (~20 min)

Name a few common smells, and the refactorings that usually fix them.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/mapping-code-smells-to-refactoring-techniques) (~1 min) — note the layers: a generic reference for common smells, and team-specific mappings in skills or AGENTS.md, triggered by linters.
- [ ] **~5 min** · Read: [Code Smell](https://martinfowler.com/bliki/CodeSmell.html) (Martin Fowler, 2006, ~2 min) — what a smell is: a quick hint that something might be wrong, not a rule that's always broken.
- [ ] **~10 min** · Skim: [Code Smells](https://refactoring.guru/refactoring/smells) (Refactoring.Guru) — a catalog of smells grouped by kind, each with the refactorings that treat it. This is the kind of map the blip means. Open two or three smells you've met recently.

## Level 2 — Give the map to your agent (~50 min)

Make your coding agent fix a smell your team's way, not the generic way.

- [ ] **~10 min** · Read: [Continuous Refactoring With Coding Agents](https://medium.com/@adrianbooth/continuous-refactoring-with-coding-agents-89fcc1653b90) (Adrian Booth, Aug 2026, 3 min) — a practitioner runs custom skills over freshly generated code to look for smells like feature envy and data clumps, and to propose a refactoring plan.
- [ ] **~40 min** · **Do:** Pick a smell that keeps showing up in a codebase of yours, ideally one your team fixes in a specific way (for example, long methods in a legacy framework that has its own conventions). Write a short skill, or a section of your AGENTS.md, that names the smell, how to recognize it, and the refactoring steps your team prefers, with a small before-and-after example. If a linter rule detects the smell, mention the rule's name. Then ask your agent to fix an instance of the smell, with and without the instructions, and compare the results.

## Wrap-up

This plan covers it. For the full catalog of refactorings, see Fowler's [*Refactoring*](https://martinfowler.com/books/refactoring.html) (second edition, 2018). Wiring linters into the agent's loop is covered in [[Feedback sensors for coding agents]].

## Review the blip

- [ ] **~5 min** · Re-read [Mapping code smells to refactoring techniques](https://www.thoughtworks.com/radar/techniques/mapping-code-smells-to-refactoring-techniques) now that you know the topic.

## Related blips

- **[[Agent Skills]]**: a skill is a natural place for a team's map from smells to refactorings, loaded only when it's needed.
- **[[AGENTS-md|AGENTS.md]]**: the simplest place for the generic part of the map, such as a pointer to *Refactoring*.
