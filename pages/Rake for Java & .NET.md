- **Blip:** [Rake for Java & .NET](https://www.thoughtworks.com/radar/tools/rake-for-java-net)
- **Time:** ~45 minutes
- **Radar edition:** October 2012
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This plan builds on [[Domain-Specific Languages]]. The case for build tools based on a real programming language is covered in [[Gradle]].

---

## Current state (late 2026)

Rake (2003), by Jim Weirich, is Ruby's build tool: a `Rakefile` is a Ruby program that declares tasks and their dependencies, so you get the full language whenever the build needs logic. In 2012, Java builds were mostly in XML, with Ant or Maven, and .NET builds in MSBuild's XML, so the blip suggested Rake, which runs on the JVM through JRuby, as a more expressive alternative. Few teams outside Ruby took that advice. Java teams moved to Gradle, with its Groovy and later Kotlin DSL, and .NET teams to tools like PSake, Cake and the `dotnet` CLI. Rake is still the standard task runner in Ruby, and its idea, builds as code in a real language, won everywhere.

## Level 1 — A build language inside Ruby (~45 min)

Why an internal DSL makes a good build tool.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/rake-for-java-net) (~1 min).
- [ ] **~40 min** · Read: [Using the Rake Build Language](https://www.martinfowler.com/articles/rake.html) (Martin Fowler, Aug 2005, ~12 min for the part) — read from the start up to and including "File Tasks", and the "Final Thoughts". Note how dependencies work in Rake, and what Fowler gains from being inside a real programming language.

## Wrap-up

This plan covers it. A similar tool for PowerShell is in [[PSake]].

## Review the blip

- [ ] **~5 min** · Re-read [Rake for Java & .NET](https://www.thoughtworks.com/radar/tools/rake-for-java-net) now that you know the topic.

## Related blips

- **[[Gradle]]**: the other language-based build tool from the same edition, which won in the Java world.
- **[[PSake]]**: a PowerShell build tool inspired by Rake, for .NET.
- **[[Maven]]**: the XML-based build tool that Rake was offered as an alternative to.
- **[[Domain-Specific Languages]]**: the blip describes Rake as an internal DSL on Ruby.
