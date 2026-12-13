- **Blip:** [Reverse engineering for design system](https://www.thoughtworks.com/radar/techniques/reverse-engineering-for-design-system)
- **Time:** ~1 hour
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what a design system is.

---

## Current state (late 2026)

Many organizations have no real design system, just years of inconsistent web pages, marketing material and screenshots. Turning that into a design system used to mean a long manual audit. Since 2025, multimodal LLMs and tools built on them can extract the colors, type scales, spacing and recurring components from existing interfaces, and output them as design tokens in a standard format. The April 2026 Radar put the technique in Assess, as a starting point for a redesign rather than a finished design system. It isn't in the November 2026 Radar.

## Level 1 — Design tokens (~20 min)

Explain what design tokens are, since they're what this technique extracts.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/reverse-engineering-for-design-system) (~1 min) — the problem (scattered "design standards"), what gets extracted, and the advice to treat the result as a baseline.
- [ ] **~15 min** · Read: [Design tokens overview](https://design.gitlab.com/product-foundations/design-tokens/) (GitLab Pajamas Design System, ~5 min for the first sections) — a real design system's explanation of tokens: names for design decisions, and the layers from raw values to semantic tokens. Read the first few sections, and skip the long reference that follows.

## Level 2 — Extract a design system (~40 min)

Pull the tokens and patterns out of an existing interface, and judge the result.

- [ ] **~10 min** · Skim: [Dembrandt](https://github.com/dembrandt/dembrandt) (README) — one of the tools the blip links to. It opens a site in a headless browser, reads the computed styles, and exports them as tokens in the W3C Design Tokens format.
- [ ] **~30 min** · **Do:** Pick a website you know whose design feels inconsistent, perhaps your company's. Run Dembrandt on it (`npx dembrandt <domain>`), and separately give a vision-capable model three or four screenshots of different pages, asking it for the color palette, type scale, spacing rules and recurring components. Compare the two results. Done when you can say which tokens are real design decisions, which are accidents worth consolidating, and what the AI missed.

## Wrap-up

This plan covers it. Turning the extracted tokens into a component library is the work of a design system team, usually in a design tool such as [[Figma]].

## Review the blip

- [ ] **~5 min** · Re-read [Reverse engineering for design system](https://www.thoughtworks.com/radar/techniques/reverse-engineering-for-design-system) now that you know the topic.

## Related blips

- **[[Figma]]**: the extracted design system usually ends up as a component library in Figma.
