- **Blip:** [GitHub Spec Kit](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what [[Spec-driven development]] is.

---

## Current state (late 2026)

GitHub released Spec Kit as open source in September 2025, at the height of the spec-driven development (SDD) trend: a set of templates, scripts and agent commands that take a feature from a *constitution* (the project's ground rules) through a spec, a technical plan and a task list, before the agent writes code. It works with many coding agents. The April 2026 Radar put it in Assess, after teams used it mostly on existing codebases: it surfaced unclear intent and constraints earlier, but produced a lot of verbose Markdown, and the growing constitution caused instruction bloat. Teams got better results by customizing the templates and moving guidance into skills. Lighter alternatives, like [[OpenSpec]], exist. It isn't in the November 2026 Radar.

## Level 1 — What it is (~25 min)

Know Spec Kit's workflow, and what teams learned using it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit) (~3 min) — what a useful constitution contains, the problems teams hit, and how they fixed them.
- [ ] **~20 min** · Read: [Spec-driven development with AI: Get started with a new open source toolkit](https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/) (Den Delimarsky, GitHub, Sep 2025, ~8 min) — the launch post: why "vibe coding" falls short on real projects, and the phases Spec Kit walks an agent through.

## Level 2 — Use it on a real change (~55 min)

Make one change to an existing codebase with Spec Kit, and judge the overhead.

- [ ] **~10 min** · Skim: [Spec Kit](https://github.com/github/spec-kit) (README) — the installation, the commands for each phase, and the section on the constitution.
- [ ] **~45 min** · **Do:** Install Spec Kit in an existing project of yours. Write a short constitution: scope, domain context, technology versions and the architectural boundaries. Then take one small feature through spec, plan and tasks before letting your coding agent implement it. Count the Markdown it produced, and note what you actually read. Done when you can say whether the process caught anything you'd otherwise have found late, and what you'd trim from the templates.

## Wrap-up

This plan covers it. Keeping a growing constitution lean is covered in [[Agent instruction bloat]], and moving guidance into on-demand instructions in [[Agent Skills]].

## Review the blip

- [ ] **~5 min** · Re-read [GitHub Spec Kit](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit) now that you know the topic.

## Related blips

- **[[Spec-driven development]]**: the technique that Spec Kit implements.
- **[[Agent instruction bloat]]**: the problem teams hit as their constitution kept growing.
- **[[Agent Skills]]**: where one team moved reusable guidance to keep the agent's instructions lean.
