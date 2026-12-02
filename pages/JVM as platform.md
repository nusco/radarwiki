- **Blip:** [JVM as platform](https://www.thoughtworks.com/radar/platforms/jvm-as-platform)
- **Time:** ~30 minutes
- **Radar edition:** January 2010 to August 2010 (three editions)
- **Quadrant:** Platforms
- **Ring:** Adopt
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you know roughly what the Java Virtual Machine is. The blip's prediction came true long ago, so the plan is short.

---

## Current state (late 2026)

Around 2010, the Java language was stalled, but the JVM, the virtual machine under it, was fast, mature and everywhere. Developers started building new languages on it: Groovy, JRuby, Scala and Clojure, which could use all of Java's libraries. The Radar bet on the JVM as a platform for many languages, and it was right. The JVM added features for other languages (`invokedynamic`, in Java 7), Kotlin became the main language for Android, Scala and Clojure found their niches, and Groovy lives on in Gradle build scripts. Meanwhile, Java the language started moving fast again, which reduced the pressure to switch.

## Level 1 — One platform, many languages (~30 min)

Why developers in 2010 kept the JVM but wanted new languages on it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/jvm-as-platform) (~1 min) — the August 2010 version.
- [ ] **~25 min** · Read: [Language explorations](https://ola-bini.blogspot.com/2008/01/language-explorations.html) (Ola Bini, Jan 2008, ~5 min) — a Thoughtworker and JRuby core developer's vision of the time: large applications built in three layers of JVM languages, a stable layer, a dynamic layer and a domain layer. Read the post, then think about which parts came true: which language would you use today for each layer?

## Wrap-up

This plan covers it. The other half of the story, about Java itself, is in [[Java language end of life]].

## Review the blip

- [ ] **~5 min** · Re-read [JVM as platform](https://www.thoughtworks.com/radar/platforms/jvm-as-platform) now that you know the topic.

## Related blips

- **[[Java language end of life]]**: the blip contrasts the JVM's resilience with the Java language's stalling.
- **[[Polyglot programming]]**: the practice of mixing languages in one application, which the JVM made easy.
- **[[Clojure]]**: one of the JVM languages that the blip names.
