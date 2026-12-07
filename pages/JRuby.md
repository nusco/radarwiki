- **Blip:** [JRuby](https://www.thoughtworks.com/radar/platforms/jruby)
- **Time:** ~45 minutes
- **Radar edition:** April 2010 to July 2011 (four editions)
- **Quadrant:** Platforms
- **Ring:** Adopt
- **Updated:** 2026-12-07
- **Status:** #undone

JRuby is still maintained but rarely chosen for new projects, so this plan is short. It assumes that you've seen some Ruby code, even if you don't write Ruby.

---

## Current state (late 2026)

JRuby runs Ruby on the JVM, so Ruby code can use Java libraries and run on the same servers as Java code. Around 2010, it was how Ruby and Rails got into enterprises, and Thoughtworks was a big user: the blip says there was "no reason to not be using Ruby" in the enterprise. Since then, the standard Ruby interpreter got much faster, and most Rails teams deploy on it, with containers taking away much of the appeal of fitting into a Java server. JRuby lived on for long-running, multithreaded workloads and for companies tied to the JVM. Red Hat stopped sponsoring JRuby in 2024, but its core team kept the project going with sponsors and support contracts: JRuby 10 (2025) caught up with Ruby 3.4 and modern Java. Another Ruby for the JVM, TruffleRuby, is built on Oracle's GraalVM.

## Level 1 — Ruby on the JVM (~45 min)

What JRuby offers, and why enterprises cared.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/jruby) (~2 min) — read the July 2011 version, about JRuby and Rails 3.
- [ ] **~40 min** · Read: [JRuby 10, Part 1: What's New](https://blog.jruby.org/2025/04/jruby-10-part-1-whats-new) (Charles Oliver Nutter, JRuby blog, Apr 2025, ~12 min) — the JRuby lead's tour of the latest release. Read "Compatibility jump to Ruby 3.4", then skip to "Ruby on the JVM", "Calling into Java" and "Using JVM libraries": they show the reason JRuby exists, Ruby code calling Java libraries directly. If you have a JDK, follow the steps in "Install JRuby" and "Try it out", and call a Java class from the JRuby console.

## Wrap-up

This plan covers it. The bigger story of languages on the JVM is in [[JVM as platform]].

## Review the blip

- [ ] **~5 min** · Re-read [JRuby](https://www.thoughtworks.com/radar/platforms/jruby) now that you know the topic.

## Related blips

- **[[Groovy]]**: the January 2011 version compares JRuby with Groovy, the more Java-like choice.
- **[[JVM as platform]]**: JRuby was one of the languages that made the JVM a platform for more than Java.
