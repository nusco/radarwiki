- **Blip:** [ClojureScript](https://www.thoughtworks.com/radar/languages-and-frameworks/clojurescript)
- **Time:** ~25 minutes
- **Radar edition:** March 2012 to May 2013 (three editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-10
- **Status:** #undone

This is a quick plan, because ClojureScript is a niche language. It builds on [[Clojure]].

---

## Current state (late 2026)

Rich Hickey and the Clojure team released ClojureScript in 2011: Clojure compiled to JavaScript, so that the same language could run in the browser and on Node.js. In Hickey's words, "Clojure rocks, and JavaScript reaches." It found a devoted community. Its immutable data structures made it a natural fit for React, and libraries like Om and Reagent influenced how the wider JavaScript world thought about state, for example in Redux. Tools like shadow-cljs made it easier to use with npm packages. It never became mainstream, though, and stayed a choice mostly for teams that already use Clojure on the server.

## Level 1 — Clojure where JavaScript runs (~25 min)

Why ClojureScript exists.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/clojurescript) (~1 min) — the May 2013 version. Note the idea of sending code as data.
- [ ] **~10 min** · Read: [Introducing ClojureScript](https://clojure.org/news/2011/07/22/introducing-clojurescript) (Clojure team, Jul 2011, ~4 min) — the announcement, with what ClojureScript keeps from Clojure, and its use of Google's Closure compiler.
- [ ] **~10 min** · Read: [Rationale](https://clojurescript.org/about/rationale) (ClojureScript docs, ~2 min) — the short argument: JavaScript's reach, and its lack of robustness for large programs.

## Wrap-up

This plan covers it. The language behind it is covered in [[Clojure]], and a ClojureScript library for React has its own blip, [[Om]].

## Review the blip

- [ ] **~5 min** · Re-read [ClojureScript](https://www.thoughtworks.com/radar/languages-and-frameworks/clojurescript) now that you know the topic.

## Related blips

- **[[Clojure]]**: the language that ClojureScript brings to JavaScript platforms.
- **[[Om]]**: a ClojureScript interface to React, which the Radar covered later.
- **[[CoffeeScript]]**: another language of the same editions that compiles to JavaScript.
