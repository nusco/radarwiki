- **Blip:** [Clojure](https://www.thoughtworks.com/radar/languages-and-frameworks/clojure)
- **Time:** ~1 hour 50 minutes
- **Radar edition:** April 2010 to January 2014 (eight editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you've studied [[Functional languages]], which covers the ideas behind Clojure, such as immutable values. Clojure is a niche language today, so the plan is a tasting: why it was designed the way it is, and what it feels like to write.

---

## Current state (late 2026)

Rich Hickey released Clojure in 2007, as a Lisp for the JVM with immutable data structures and a strong story on concurrency. The Radar liked it from the start, and moved it to Adopt in 2012. It never became mainstream, but it kept a loyal community and a reputation for unusually stable releases, where old code keeps working. In 2020, the Brazilian bank Nubank, one of its biggest users, bought Cognitect, the company behind Clojure, and it still funds the language. ClojureScript compiles Clojure to JavaScript, and Datomic, a database from the same team, became free in 2023. Clojure's ideas, such as data-oriented programming and persistent data structures, influenced many languages and libraries that came after it.

## Level 1 — Why Clojure exists (~20 min)

What Clojure's designer wanted to fix in mainstream languages.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/clojure) (~3 min) — read the January 2014 and April 2010 versions. Note how the Radar's view grew from "the functional language we like the most" to Adopt.
- [ ] **~15 min** · Read: [Rationale](https://clojure.org/about/rationale) (Rich Hickey, clojure.org, ~4 min) — Hickey's short case for Clojure: Lisp, functional programming, a hosted platform, and skepticism about object orientation. For each point, note whether the language you use most today agrees with it.

## Level 2 — Writing Clojure (~1.5 hours)

Read and write basic Clojure code.

- [ ] **~1 hour** · Read: [Do Things: A Clojure Crash Course](https://www.braveclojure.com/do-things/) (Daniel Higginbotham, *Clojure for the Brave and True*, ~45 min) — the friendliest introduction to Clojure's syntax, data structures and functions, from a free online book. Read up to the end of "Functions", and try the examples in a REPL. The book's previous chapter, "Building, Running, and the REPL", explains how to install one, or you can use an online REPL.
- [ ] **~30 min** · **Do:** Write a Clojure function that takes a list of maps, such as `{:name "Ann" :age 31}`, and returns the names of the people over 30, sorted. Then write it again with the `->>` threading macro. Done when both versions give the same result, and you can say which one reads better to you.

## If you have extra time

- [ ] **~3 hours** · Watch: [Simple Made Easy](https://www.infoq.com/presentations/Simple-Made-Easy/) (Rich Hickey, Strange Loop, Oct 2011, 61 min) — Hickey's most famous talk, on the difference between "simple" (not intertwined) and "easy" (familiar). It explains the design choices behind Clojure without needing any Clojure, and it changed how many developers talk about complexity.

## Wrap-up

This plan gives you a taste of Clojure. To learn it for real, keep going with *Clojure for the Brave and True*, a few hours for the core chapters. Its JavaScript version has its own blip, [[ClojureScript]].

## Review the blip

- [ ] **~5 min** · Re-read [Clojure](https://www.thoughtworks.com/radar/languages-and-frameworks/clojure) now that you know the topic.

## Related blips

- **[[Scala, the good parts]]**: the other functional JVM language that the Radar tracked together with Clojure, and once compared with it.
- **[[F-sharp|F#]]**: the third functional language that the Radar introduced in the same edition as Clojure.
- **[[ClojureScript]]**: Clojure compiled to JavaScript, which the Radar tracked from 2012.
