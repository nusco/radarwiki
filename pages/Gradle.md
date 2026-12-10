- **Blip:** [Gradle](https://www.thoughtworks.com/radar/tools/gradle)
- **Time:** ~2 hours
- **Radar edition:** July 2011 to May 2013 (four editions)
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

This plan assumes that you know the basics of Java, and what a build tool such as Maven does.

---

## Current state (late 2026)

Hans Dockter started Gradle in 2008, as an alternative to the XML of Ant and Maven: build scripts written in a real language, Groovy, that could still use Maven's repositories. The Radar backed it for exactly that reason, and moved it to Adopt in 2013. The same year, Google made Gradle the build system of Android, which made it one of the most used build tools in the world. Gradle added a Kotlin DSL for build scripts, now the default for new builds, and its company sells Develocity, a service that speeds up and analyzes builds. Maven never went away, though, and the flexibility that the Radar praised turned out to be a double-edged sword: builds full of custom logic are hard to understand and maintain. Gradle's own answer, "Declarative Gradle", separates what a project is from how it's built.

## Level 1 — Builds as code (~25 min)

Why the Radar preferred a language to a configuration file.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/gradle) (~2 min) — read the July 2011, October 2012 and May 2013 versions. Note the argument against plug-ins as "the wrong level of abstraction".
- [ ] **~15 min** · Read: [Gradle's Evolution - A Conversation with Adam Murdoch](https://blog.gradle.org/gradles-evolution-a-conversation-with-adam-murdoch) (Laura Kassovic, Gradle blog, Jun 2024, ~5 min) — Gradle's co-creator on why it started, and how builds changed in the 15 years since, with a timeline of its versions.

## Level 2 — A first Gradle build (~1 hour)

Create a project, read its build scripts, and extend them with code.

- [ ] **~15 min** · Skim: [Part 1: Initializing the Project](https://docs.gradle.org/current/userguide/part1_gradle_init.html) (Gradle docs, ~6 min) — how `gradle init` creates a project, and what each generated file is for.
- [ ] **~45 min** · **Do:** Install Gradle, and use `gradle init` to create a small Java application with the Kotlin DSL. Build it and run its tests. Then add a task to the build script that prints the name and size of every file in the `src` folder, using a loop. Done when the task runs, and you can say how you'd do the same in Maven's `pom.xml`, or why you couldn't without a plug-in.

## Level 3 — Too much freedom (~25 min)

How the flexibility that the Radar liked became a problem of its own.

- [ ] **~25 min** · Read: [Declarative Gradle](https://blog.gradle.org/declarative-gradle) (Piotr Jagielski, Gradle blog, Nov 2023, ~8 min) — Gradle's plan to split builds into a simple declaration of the software, for developers, and build logic, for build engineers. Note which problems of language-based builds it admits, and compare them with the blip's arguments.

## Wrap-up

This plan covers Gradle for a generalist. The Groovy language that its scripts were first written in is covered in [[Groovy]], and the Kotlin build scripts that replaced it are in [[Gradle Kotlin DSL]].

## Review the blip

- [ ] **~5 min** · Re-read [Gradle](https://www.thoughtworks.com/radar/tools/gradle) now that you know the topic.

## Related blips

- **[[Maven]]**: the XML and plug-in based build tool that the blip compares Gradle with.
- **[[Rake for Java & .NET]]**: the other language-based build tool that the blip recommends.
- **[[Gradle Kotlin DSL]]**: a later blip on writing Gradle scripts in Kotlin instead of Groovy.
- **[[Groovy]]**: the language of Gradle's original build scripts.
