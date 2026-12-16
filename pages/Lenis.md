- **Blip:** [Lenis](https://www.thoughtworks.com/radar/languages-and-frameworks/lenis)
- **Time:** ~45 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you build web front ends with JavaScript and CSS.

---

## Current state (late 2026)

Lenis is a small open-source JavaScript library from Darkroom Engineering for smooth scrolling: instead of the browser's native, stepwise scroll, the page glides, which makes it easier to sync scroll-driven effects such as parallax, WebGL scenes and animations. It's popular on marketing and portfolio sites with rich visual design, and it's actively maintained. The blip's caveat matters most: overriding native scrolling can hurt accessibility, from confusing keyboard and screen reader users to triggering discomfort in people sensitive to motion. Meanwhile, browsers have added native features that cover part of the need, such as CSS scroll-driven animations, which don't take over scrolling at all.

## Level 1 — What it is (~10 min)

Know what Lenis does, and the accessibility risk.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/lenis) (~1 min) — smooth scrolling for fluid interactions, and the accessibility issues.
- [ ] **~5 min** · Skim: [Lenis](https://lenis.dev/) (Lenis site) — scroll through the demo page, and compare the feel with a normal page.

## Level 2 — Use it responsibly (~30 min)

Add smooth scrolling to a page, and keep it accessible.

- [ ] **~10 min** · Read: [Understanding Success Criterion 2.3.3: Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) (W3C, ~4 min) — why motion triggered by scrolling can harm some users, and what accessible sites do about it.
- [ ] **~20 min** · **Do:** Add Lenis to a page of yours, or a test page, following the [README](https://github.com/darkroomengineering/lenis) (GitHub). Then disable it when the user asks for reduced motion, using [prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion) (MDN), and check that keyboard scrolling and in-page links still work. Done when the page scrolls smoothly by default and natively with reduced motion turned on in your system settings.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Lenis](https://www.thoughtworks.com/radar/languages-and-frameworks/lenis) now that you know the topic.

## Related blips

- **[[Three.js]]**: a library for WebGL scenes, a common companion to smooth scrolling for scroll-synced 3D effects.
