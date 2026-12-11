- **Blip:** [Responsive web design](https://www.thoughtworks.com/radar/techniques/responsive-web-design)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This plan assumes that you know the basics of HTML and CSS. It builds on [[Mobile first]].

---

## Current state (late 2026)

Ethan Marcotte coined "responsive web design" in 2010: one website whose layout adapts to any screen, through fluid grids, flexible images and CSS media queries. Within a few years it replaced the separate "m." sites for phones, and frameworks like Bootstrap made it the default. Since then, CSS has grown much better tools for the job. Flexbox and CSS Grid make fluid layouts easy, container queries let a component adapt to the space it's given instead of the screen, and responsive images serve the right file size to each device. The term itself is used less, because every website is expected to be responsive.

## Level 1 — One site for every screen (~40 min)

The article that started it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/responsive-web-design) (~1 min) — the May 2013 version.
- [ ] **~35 min** · Read: [Responsive Web Design](https://alistapart.com/article/responsive-web-design/) (Ethan Marcotte, *A List Apart*, May 2010, ~13 min) — the article that coined the term, with its three ingredients: fluid grids, flexible images and media queries.

## Level 2 — Make a page responsive (~30 min)

Put the three ingredients to work.

- [ ] **~30 min** · **Do:** Write a simple HTML page with a header, a main column and a sidebar, styled for phones first. Add one media query that puts the sidebar next to the main column on wide screens, and make an image scale with its container. Done when the layout changes as you resize the browser window, without any horizontal scrolling on a narrow screen.

## Wrap-up

This plan covers the technique. Checking how real sites handle phones is in [[Mobile web]], and a modern CSS tool for layouts is in [[CSS Grid Layout]].

## Review the blip

- [ ] **~5 min** · Re-read [Responsive web design](https://www.thoughtworks.com/radar/techniques/responsive-web-design) now that you know the topic.

## Related blips

- **[[Mobile first]]**: the May 2013 version presents responsive design as a way to achieve mobile first.
- **[[Progressive Enhancement]]**: the blip describes responsive design as enhancing a basic presentation for more capable browsers.
- **[[Twitter Bootstrap]]**: the framework from the same edition that made responsive layouts easy.
