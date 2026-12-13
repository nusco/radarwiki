- **Blip:** [AI Design Reviewer](https://www.thoughtworks.com/radar/tools/ai-design-reviewer)
- **Time:** ~45 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know [[Figma]].

---

## Current state (late 2026)

A heuristic evaluation, where experts review a design against established usability principles, is a classic way to find problems before users do, but it takes time and experienced reviewers. AI Design Reviewer is a Figma plugin that runs this kind of audit with an LLM: it flags UX problems, inconsistencies, accessibility gaps, weak copy and missing edge cases, and explains its recommendations. The November 2025 Radar put it in Trial, after teams used it to audit legacy designs before a redesign and as an early peer review before handing designs to developers. Its name has since grown to cover design-system linting and prototypes. Like any AI reviewer, it complements human review rather than replacing it. It isn't in the 2026 Radars.

## Level 1 — Heuristic evaluation (~20 min)

Know what a heuristic evaluation checks, so you can judge an AI that does one.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/ai-design-reviewer) (~1 min) — what the plugin audits, and how teams used it.
- [ ] **~15 min** · Read: [10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/) (Jakob Nielsen, Nielsen Norman Group, ~9 min) — the classic list of principles that heuristic evaluations, human or AI, are built on.

## Level 2 — Audit a design (~25 min)

Run the plugin on a real design, and compare its findings with your own.

- [ ] **~25 min** · **Do:** In Figma, install [AI Design Reviewer](https://www.figma.com/community/plugin/1339202278007297015/ai-design-reviewer-detect-ui-ux-accessibility-copy-issues) from the Figma Community, and pick a screen from a product you know. First, spend ten minutes reviewing it yourself against Nielsen's heuristics. Then run the plugin and compare. Done when you've sorted its findings into useful, already known and wrong, and you can say whether you'd use it before a design handoff.

## Wrap-up

This plan covers it. Automated accessibility checks on the built product are covered in [[Axe-core]].

## Review the blip

- [ ] **~5 min** · Re-read [AI Design Reviewer](https://www.thoughtworks.com/radar/tools/ai-design-reviewer) now that you know the topic.

## Related blips

- **[[Figma]]**: the design tool that AI Design Reviewer runs in, as a plugin.
