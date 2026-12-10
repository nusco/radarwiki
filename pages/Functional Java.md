- **Blip:** [Functional Java](https://www.thoughtworks.com/radar/languages-and-frameworks/functional-java)
- **Time:** ~15 minutes
- **Radar edition:** March 2012
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-10
- **Status:** #undone

Java itself absorbed most of what these libraries offered, so this is a quick historical plan. It assumes that you know what higher-order functions are, as covered in [[Functional languages]].

---

## Current state (late 2026)

Before Java 8, Java had no lambdas, so passing a function to another function took a verbose anonymous class. Libraries like Functional Java, TotallyLazy and LambdaJ brought functional tools to Java anyway: higher-order functions, immutable collections, and types like `Option` and `Either`. The blip liked them as a preview of features to come, for developers who wanted to stay in Java. The preview came true: Java 8 (2014) added lambdas and streams, and later versions added records and pattern matching. Functional Java is still maintained for its more advanced abstractions, and Vavr took over as the most popular library of its kind, but most Java code now does functional programming with the standard library.

## Level 1 — Functional programming before lambdas (~15 min)

What these libraries offered, and what replaced them.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/functional-java) (~1 min) — note why the Radar liked the trend: it lets developers stay in their comfort zone.
- [ ] **~10 min** · Skim: [Functional Java](https://github.com/functionaljava/functionaljava) (Functional Java contributors, README) — the list of abstractions it provides. Note which of them are now part of the standard Java library, such as `Optional` and streams, and which are still missing.

## Wrap-up

This plan covers it. The Java release that made these libraries less necessary has its own blip, [[Java 8]].

## Review the blip

- [ ] **~5 min** · Re-read [Functional Java](https://www.thoughtworks.com/radar/languages-and-frameworks/functional-java) now that you know the topic.

## Related blips

- **[[Java 8]]**: the release that brought lambdas and streams to Java itself.
- **[[Functional languages]]**: the earlier blip on languages built around functional programming, like those the blip mentions.
- **[[Future of Java]]**: a blip from the same edition that watched where Java was going.
