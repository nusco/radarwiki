- **Blip:** [GemJars](https://www.thoughtworks.com/radar/tools/gemjars)
- **Time:** ~15 minutes
- **Radar edition:** October 2012
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-11
- **Status:** #undone

GemJars was a short-lived prototype, so this is a quick, historical plan. It builds on [[JRuby]].

---

## Current state (late 2026)

In 2012, teams that mixed Ruby and Java on the JVM had two package worlds to reconcile: Ruby gems, resolved by RubyGems and Bundler, and Java JARs, resolved by Maven or Ivy. GemJars was a small proxy that repackaged gems as JARs on the fly, so a Java build could pull Ruby libraries like any other dependency. It never went past the prototype stage, and its author later marked it as deprecated. JRuby's own tooling later took the opposite approach, letting gems declare the JARs they need. Polyglot builds are still awkward today, but the usual answer is to keep each language in its own service, with its own package manager.

## Level 1 — Gems as JARs (~15 min)

What problem GemJars solved, and how.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/gemjars) (~1 min).
- [ ] **~10 min** · Read: [gemjar](https://github.com/akiellor/gemjar) (Andrew Kiellor, GitHub, 2012, ~3 min) — the project's README: how a Java build points Ivy at the proxy, and asks for a gem as if it were a JAR.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [GemJars](https://www.thoughtworks.com/radar/tools/gemjars) now that you know the topic.

## Related blips

- **[[JRuby]]**: the Ruby implementation on the JVM, which made mixed Ruby and Java applications possible.
- **[[Polyglot programming]]**: the practice of mixing languages in one codebase, which created the problem that GemJars solved.
