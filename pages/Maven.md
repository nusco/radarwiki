- **Blip:** [Maven](https://www.thoughtworks.com/radar/tools/maven)
- **Time:** ~1 hour
- **Radar edition:** March 2012 to May 2013 (three editions)
- **Quadrant:** Tools
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

This plan is the other side of [[Gradle]], which covers the Radar's argument against XML and plug-in based build tools. It assumes that you know a little Java.

---

## Current state (late 2026)

Maven (2004) gave Java projects a standard layout, a standard build lifecycle, and a central repository of libraries with dependency management. The Radar put it on Hold (currently Caution) in 2012, preferring build tools where the build is code, such as Gradle. Many Java teams disagreed, and Maven is still one of the two main Java build tools, next to Gradle, because its rigidity is also its strength: every Maven project looks the same, and builds are easy to understand. Its biggest legacy is beyond dispute: the Maven Central repository and its coordinates (group, artifact, version) are used by every JVM build tool, Gradle included.

## Level 1 — Convention over configuration (~1 hour)

See what Maven's conventions give you, and where they constrain you.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/maven) (~1 min) — the October 2012 version. Note what it says Maven lacks for continuous delivery.
- [ ] **~15 min** · Skim: [Maven in 5 Minutes](https://maven.apache.org/guides/getting-started/maven-in-five-minutes.html) (Apache Maven docs, ~5 min) — create a project from an archetype, and the build lifecycle phases.
- [ ] **~40 min** · **Do:** Install Maven and follow the guide to create and build a small project. Then try to add a step that prints the name and size of every file in `src`, as in the exercise in [[Gradle]]. Done when you've either found a plug-in that does it, or decided why you wouldn't do it in Maven, and can say which of the two builds you'd rather hand over to a new team member.

## Wrap-up

This plan covers it. The Radar's preferred alternative is covered in [[Gradle]].

## Review the blip

- [ ] **~5 min** · Re-read [Maven](https://www.thoughtworks.com/radar/tools/maven) now that you know the topic.

## Related blips

- **[[Gradle]]**: the language-based build tool that the blip recommends instead.
- **[[Rake for Java & .NET]]**: another language-based build tool that the May 2013 version names.
