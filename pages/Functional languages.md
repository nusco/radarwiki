- **Blip:** [Functional languages](https://www.thoughtworks.com/radar/languages-and-frameworks/functional-languages)
- **Time:** ~2.5 hours
- **Radar edition:** January 2010
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you know an object-oriented language. The blip itself is old, but functional programming changed how almost every language is written today, so the plan gets more time than most blips of its age.

---

## Current state (late 2026)

In 2010, functional programming was coming out of academia. Haskell had been around for years, but new languages like Scala, F# and Clojure brought it to the JVM and .NET, and the promise of easier concurrency on multi-core processors made developers curious. Few teams switched to a functional language, but the ideas won: lambdas, immutable data, map and filter, and pattern matching are now in Java, C#, JavaScript, Python, Kotlin, Swift and Rust. React made functional thinking normal in front-end code. Learning the ideas is worth more today than picking a functional language.

## Level 1 — What it is (~5 min)

Programs built from functions that don't change state.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/functional-languages) (~2 min) — the same text covers concurrent languages. Note why it says interest was rising: avoiding shared state makes multi-core programming easier.

## Level 2 — Why state is the problem (~2.5 hours)

Rethink state, identity and time, with the talk that explained the functional turn.

- [ ] **~2.5 hours** · Watch: [Are We There Yet?](https://www.infoq.com/presentations/Are-We-There-Yet-Rich-Hickey/) (Rich Hickey, JVM Language Summit, Sep 2009, 70 min) — the creator of Clojure on why mutable objects mix up values, identity and time, and how immutable values fix it. It's the most influential talk of the blip's era on this subject, and it needs no Clojure. Pause to note his definitions of value, identity and state. Then find one object in your code that changes over time, and think about how you'd model it as a series of immutable values.

## If you have extra time

- [ ] **~2 hours** · Read: [Why Functional Programming Matters](https://www.cse.chalmers.se/~rjmh/Papers/whyfp.html) (John Hughes, 1984, revised 1990, PDF, ~45 min) — the classic paper arguing that higher-order functions and lazy evaluation make programs more modular. It's dense and uses Miranda, a Haskell ancestor, so read it if you want the theory behind the practice.

## Wrap-up

This plan covers the ideas for a generalist. To go further, pick one functional language and learn it with a real project. Several have their own plans or blips: [[F-sharp|F#]], [[Clojure]] and [[Scala, the good parts]].

**Left out from the blip:** the part on concurrent languages, which shares the blip's text. It's covered in [[Concurrent languages]].

## Review the blip

- [ ] **~5 min** · Re-read [Functional languages](https://www.thoughtworks.com/radar/languages-and-frameworks/functional-languages) now that you know the topic.

## Related blips

- **[[Concurrent languages]]**: the two blips share their text, and the blip says that many concurrent languages are also functional.
- **[[Clojure]]**: one of the new functional languages that the blip names.
- **[[F-sharp|F#]]**: another of the new functional languages that the blip names.
