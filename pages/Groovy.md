- **Blip:** [Groovy](https://www.thoughtworks.com/radar/languages-and-frameworks/groovy)
- **Time:** ~1 hour
- **Radar edition:** April 2010 to January 2011 (three editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you can read Java. Groovy is no longer a language that teams pick for new applications, but you'll still meet it in build scripts and CI pipelines, so the plan teaches you to read it.

---

## Current state (late 2026)

Groovy (2003) is a dynamic language for the JVM, designed to feel natural to Java developers: most Java code is also valid Groovy. Around 2010, it was one of the main alternatives to Java, with the Grails web framework, and the Radar suggested it for Java shops that found Ruby too foreign. Groovy moved to the Apache Software Foundation in 2015, and it's still alive: Groovy 5 came out in 2025. But its role changed. Teams that wanted a modern JVM language went to Kotlin, and Groovy survived mostly as a language for scripts and configuration. Its best-known uses are Gradle build scripts (though Gradle made Kotlin its default in 2023), Jenkins pipelines, and the Spock testing framework.

## Level 1 — What it is (~10 min)

A dynamic language for the JVM that Java developers can read at a glance.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/groovy) (~2 min) — read the January 2011 version. The text is shared with other blips: look for the comparison between Groovy and Ruby/JRuby.
- [ ] **~5 min** · **Do:** Find a `build.gradle` file in an open-source Java project on GitHub, or a `Jenkinsfile`. Both are Groovy. Note the parts that don't look like Java. You'll decode them in the next level.

## Level 2 — From Java to Groovy (~50 min)

Read idiomatic Groovy, and see what it adds to Java.

- [ ] **~35 min** · Read: [Style guide](https://groovy-lang.org/style-guide.html) (Apache Groovy documentation, ~15 min) — a short guide for Java developers learning Groovy, one feature at a time: optional semicolons and parentheses, closures, native lists and maps, GStrings and the safe navigation operator. Each item shows Java-style code next to the Groovy idiom.
- [ ] **~15 min** · **Do:** Go back to the build file or pipeline from Level 1. Explain each line that doesn't look like Java, using the features from the style guide. For example, a block like `dependencies { ... }` is a method call that takes a closure. Done when no line of the file is a mystery.

## Wrap-up

This plan covers it. If you work with Gradle, its build language is covered in [[Gradle]], and the JVM as a home for many languages is in [[JVM as platform]].

## Review the blip

- [ ] **~5 min** · Re-read [Groovy](https://www.thoughtworks.com/radar/languages-and-frameworks/groovy) now that you know the topic.

## Related blips

- **[[JRuby]]**: the blip compares Groovy with Ruby and JRuby, and suggests Groovy for Java shops.
- **[[Gradle]]**: the build tool whose scripts made Groovy part of many developers' daily work.
- **[[JVM as platform]]**: Groovy was one of the languages that made the JVM a platform for more than Java.
