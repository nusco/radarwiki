- **Blip:** [Scala, the good parts](https://www.thoughtworks.com/radar/languages-and-frameworks/scala-the-good-parts)
- **Time:** ~1.5 hours
- **Radar edition:** April 2010 to July 2014 (nine editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you've studied [[Functional languages]], and that you can read Java or a similar language. It focuses on the blip's point, choosing a subset of a large language, rather than on learning Scala.

---

## Current state (late 2026)

Scala, created by Martin Odersky in 2004, mixes object-oriented and functional programming on the JVM. The Radar followed it for nine editions, first as "Scala", and from 2014 as "Scala, the good parts", with the advice to pick a subset and stick to it. Around that time, Scala was hot: Twitter, LinkedIn and many banks used it, and Apache Spark and Akka were written in it. Then Kotlin (2011) took over the role of "a better Java", especially after Google adopted it for Android in 2017, and Java itself gained lambdas, records and pattern matching. Scala 3 (2021) redesigned the features the blip warned about, such as implicits. Scala is still used for data engineering and in some large codebases, and in 2022 Akka switched to a commercial license, which led to the open-source fork Apache Pekko.

## Level 1 — A banquet of features (~15 min)

Why a team using Scala has to choose its own subset.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/scala-the-good-parts) (~3 min) — read the July 2014, May 2013 and April 2010 versions. Note the risks the blip names: implicit conversions, and code that reads like "Java without semicolons" or like Perl.
- [ ] **~10 min** · Read: [Contextual Abstractions](https://docs.scala-lang.org/scala3/reference/contextual/) (Scala 3 Reference, ~4 min) — read only the "Critique of the Status Quo" section. The language's own designers list what went wrong with implicits in Scala 2, the feature the blip warns about first.

## Level 2 — One company's good parts (~1.2 hours)

See what "the good parts" looked like in practice, at a company that ran on Scala.

- [ ] **~45 min** · Read: [Effective Scala](https://twitter.github.io/effectivescala/) (Marius Eriksen, Twitter, 2012) — Twitter's internal guide to Scala, a famous example of a company defining its own good parts. It's long, so read the Introduction, then "Implicits" under Types and Generics, and the "Functional programming" and "Object oriented programming" sections. You'll see the rules a large team needed to keep Scala readable.
- [ ] **~30 min** · **Do:** Pick a language you use at work that has more features than your team needs, such as C++, TypeScript or Kotlin. Write five "good parts" rules for it, in the style of Effective Scala: what to use, what to avoid, and why. Done when each rule has a one-line reason, and you can name a feature you'd turn off with a linter or a compiler flag.

## Wrap-up

This plan covers the blip's point. To learn Scala itself, the [Tour of Scala](https://docs.scala-lang.org/tour/tour-of-scala.html) on the official site is a good next step of a few hours. The blip's July 2014 version mentions turning off features with "feature flags": these are the `scala.language` imports, which Scala 3 still uses for some features.

## Review the blip

- [ ] **~5 min** · Re-read [Scala, the good parts](https://www.thoughtworks.com/radar/languages-and-frameworks/scala-the-good-parts) now that you know the topic.

## Related blips

- **[[Clojure]]**: the other functional JVM language that the Radar tracked together with Scala, and once preferred to it.
- **[[F-sharp|F#]]**: like Scala, F# combines the object and functional paradigms, on .NET instead of the JVM.
- **[[Kotlin]]**: the JVM language that took over much of Scala's role as a "better Java".
