- **Blip:** [Spec-driven development](https://www.thoughtworks.com/radar/techniques/spec-driven-development)
- **Time:** ~1 hour 35 minutes
- **Radar edition:** November 2025
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you use a coding agent.

---

## Current state (late 2026)

Spec-driven development (SDD) became a trend in 2025: instead of prompting a coding agent directly, you first write a structured specification, then break it down into a plan and tasks, and only then let the agent implement it. Tools appeared fast, each with its own interpretation: Amazon's Kiro, GitHub's Spec Kit, Tessl, and later lighter ones like OpenSpec. The November 2025 Radar put the technique in Assess, intrigued but wary: the workflows are elaborate, they generate a lot of Markdown that's hard to review, and they may repeat the "bitter lesson" of AI, that handcrafted rules lose to more capable general methods. Teams that use SDD in 2026 tend to keep it light. The technique isn't in the 2026 Radars, but its tools are.

## Level 1 — What it is (~45 min)

Tell the three flavors of spec-driven development apart, and know their costs.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/spec-driven-development) (~2 min) — the three tools and their interpretations, and the warnings.
- [ ] **~40 min** · Read: [Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) (Birgitta Böckeler, martinfowler.com, Oct 2025, ~14 min) — linked from the blip. It sorts SDD into three levels (spec-first, spec-anchored, spec-as-source), tries each tool on a real task, and is frank about the costs.

## Level 2 — The skeptical view, and your own test (~50 min)

Weigh the warning about handcrafted rules, and try a light version of SDD.

- [ ] **~15 min** · Read: [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) (Rich Sutton, Mar 2019, ~5 min) — linked from the blip. A famous short essay: in AI research, general methods that scale with computation have always beaten approaches built on human knowledge. Ask yourself whether detailed specs for agents are an example.
- [ ] **~35 min** · **Do:** Pick a small feature in a project of yours. Write a one-page spec by hand: the behavior, the edge cases and the acceptance criteria, but no implementation details. Ask your coding agent to plan from it, review the plan, then let it implement. Compare the result with what you'd have got from a single prompt. Done when you can say what the spec caught, and whether it was worth the time.

## Wrap-up

This plan covers the technique. The tools have their own plans: [[GitHub Spec Kit]] and [[OpenSpec]]. Applying the same idea to legacy rewrites is covered in [[GenAI for forward engineering]].

## Review the blip

- [ ] **~5 min** · Re-read [Spec-driven development](https://www.thoughtworks.com/radar/techniques/spec-driven-development) now that you know the topic.

## Related blips

- **[[GitHub Spec Kit]]**: one of the three tools the blip describes, with a constitution of principles.
- **[[OpenSpec]]**: a lighter, spec-anchored tool for existing codebases.
- **[[GenAI for forward engineering]]**: spec-driven development applied to legacy modernization.
