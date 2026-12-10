- **Blip:** [JavaScript micro frameworks](https://www.thoughtworks.com/radar/tools/javascript-micro-frameworks)
- **Time:** ~25 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This is a quick plan, because the idea survives but the libraries of the time don't.

---

## Current state (late 2026)

In 2012, phones were slow and mobile networks slower, and big libraries like jQuery added weight to every page. Micro frameworks were the answer: tiny libraries, often under a kilobyte, each doing one thing, that developers combined as needed. The microjs.com catalog collected them. Two things made most of them unnecessary. Browsers standardized what jQuery and its smaller cousins had papered over, such as `querySelector` and `fetch`, and build tools like webpack and esbuild started removing unused code automatically. The worry about JavaScript size came back stronger, though: today's frameworks often ship hundreds of kilobytes, and lightweight alternatives like Preact, Alpine.js and htmx carry on the spirit of the blip.

## Level 1 — Small libraries, and the platform that replaced them (~25 min)

What micro frameworks offered, and what the browser does today without them.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/javascript-micro-frameworks) (~1 min) — the October 2012 version. Note the reason it gives: mobile.
- [ ] **~5 min** · Skim: [Microjs](http://microjs.com/) (Microjs contributors) — the catalog that the blip links to, still online. Browse a category or two and note the sizes.
- [ ] **~15 min** · Skim: [You Might Not Need jQuery](http://youmightnotneedjquery.com/) (Zack Bloom and Adam Schwartz) — common jQuery tasks next to their plain JavaScript equivalents, for several browser versions. Pick five tasks, and note how much shorter the code got as browsers improved.

## Wrap-up

This plan covers it. The wider explosion of JavaScript tools is covered in [[JavaScript tooling]].

## Review the blip

- [ ] **~5 min** · Re-read [JavaScript micro frameworks](https://www.thoughtworks.com/radar/tools/javascript-micro-frameworks) now that you know the topic.

## Related blips

- **[[JavaScript tooling]]**: a blip from the same edition on the growing ecosystem of JavaScript tools.
- **[[Zepto.js]]**: a small, jQuery-compatible library that the Radar covered later.
- **[[Mobile web]]**: the blip on mobile websites, whose slow devices motivated micro frameworks.
