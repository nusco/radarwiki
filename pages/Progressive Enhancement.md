- **Blip:** [Progressive Enhancement](https://www.thoughtworks.com/radar/techniques/progressive-enhancement)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** January 2011 and July 2011
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-09
- **Status:** #undone

This plan assumes that you know the basics of HTML, CSS and JavaScript, and builds on [[Mobile web]], where the Radar first recommended this technique.

---

## Current state (late 2026)

Progressive enhancement means building a web page in layers: first content in plain HTML that works everywhere, then CSS for presentation, then JavaScript for richer behavior, each layer added only where the browser supports it. The term dates from 2003, and in 2011 the Radar recommended it to serve phones and desktops with a single site. During the 2010s, single-page applications pulled the industry the other way: many sites became blank pages without JavaScript. The pendulum then swung back. Frameworks like Remix and SvelteKit advertise forms that work before JavaScript loads, htmx and Hotwire build interactivity on top of server-rendered HTML, and server-side rendering is the default again in frameworks like Next.js. Accessibility rules and slow mobile networks keep the idea relevant.

## Level 1 — Layers, from content out (~30 min)

What progressive enhancement is, and why it works.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/progressive-enhancement) (~1 min) — the July 2011 version. Note the two goals it gives: clean code, and the best experience for each device.
- [ ] **~25 min** · Read: [Understanding Progressive Enhancement](https://alistapart.com/article/understandingprogressiveenhancement/) (Aaron Gustafson, *A List Apart*, Oct 2008, ~7 min) — the classic explanation, with the "peanut M&M" model of content, style and behavior, and the contrast with graceful degradation.

## Level 2 — Core functionality first (~45 min)

How to apply it to a real feature.

- [ ] **~30 min** · Read: [Resilient Web Design, Chapter 6: Steps](https://resilientwebdesign.com/chapter6/) (Jeremy Keith, 2016, ~10 min) — a three-step process: find the core functionality, make it work with the simplest technology, then enhance. Note his point that progressive enhancement doesn't mean avoiding new browser features.
- [ ] **~15 min** · **Do:** Turn off JavaScript in your browser, and visit three sites you use: one content site, one shop and one web app. Try the core task on each, like reading an article, adding an item to the cart or sending a message. Done when you've noted which sites still work, and for one that doesn't, what its core functionality would need in plain HTML.

## Wrap-up

This plan covers it. Designing for every screen size is in [[Responsive web design]], and a modern library built on server-rendered HTML is in [[htmx]].

## Review the blip

- [ ] **~5 min** · Re-read [Progressive Enhancement](https://www.thoughtworks.com/radar/techniques/progressive-enhancement) now that you know the topic.

## Related blips

- **[[Mobile web]]**: the January 2011 version of that blip recommends progressive enhancement to serve both desktop and mobile browsers from a single site.
- **[[Responsive web design]]**: a later technique to adapt one site to every screen.
- **[[htmx]]**: a library that adds interactivity on top of server-rendered HTML, in the spirit of progressive enhancement.
