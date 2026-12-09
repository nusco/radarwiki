- **Blip:** [GWT](https://www.thoughtworks.com/radar/platforms/gwt)
- **Time:** ~20 minutes
- **Radar edition:** April 2010 to March 2012 (five editions)
- **Quadrant:** Platforms
- **Ring:** Caution
- **Updated:** 2026-12-07
- **Status:** #undone

Few teams start new projects with GWT, so this is a quick historical plan. Its lesson about leaky abstractions still applies.

---

## Current state (late 2026)

The Google Web Toolkit (GWT, 2006) let developers write web front ends in Java and compiled them to JavaScript. Google used it for products like AdWords, and many enterprises liked the idea of never touching JavaScript. The Radar put it on Hold (currently Caution) from the start: hiding the web behind desktop metaphors, it argued, creates more problems than it solves. In 2012, Google handed GWT to an open-source steering committee, and it later moved its own apps to J2CL, a leaner Java-to-JavaScript compiler. GWT still gets occasional releases for the applications that depend on it. Meanwhile, the industry went the other way, writing front ends in JavaScript and TypeScript. The idea of compiling another language for the browser came back in a different form with WebAssembly.

## Level 1 — Why the Radar said no (~20 min)

The case against hiding the web behind Java.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/gwt) (~3 min) — read the April 2010 and March 2012 versions. The first lists practical problems, and the second the deeper argument: "a reasonable implementation of a poor architectural choice".
- [ ] **~10 min** · Read: [The future of GWT?](https://eclipsesource.com/blogs/2012/08/15/the-future-of-gwt/) (Jochen Krause, EclipseSource, Aug 2012, ~3 min) — written when Google stepped back from GWT. Notice the advice at the end: keep your GWT apps running, but think twice about starting new ones.

## Wrap-up

This plan covers it. The approach that won, writing for the web in its own language, is in [[JavaScript as a first class language]].

## Review the blip

- [ ] **~5 min** · Re-read [GWT](https://www.thoughtworks.com/radar/platforms/gwt) now that you know the topic.

## Related blips

- **[[JavaScript as a first class language]]**: the blip argues that JavaScript is more powerful than the Java that GWT generates it from.
- **[[RIA]]**: another way to avoid the web's own technologies, which the Radar put on Hold at the same time.
