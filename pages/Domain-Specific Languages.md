- **Blip:** [Domain-Specific Languages](https://www.thoughtworks.com/radar/languages-and-frameworks/domain-specific-languages)
- **Time:** ~1.75 hours
- **Radar edition:** January 2010 to October 2012 (seven editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you program in at least one general-purpose language.

---

## Current state (late 2026)

A domain-specific language (DSL) is a small language for one kind of problem, such as SQL for queries, CSS for styling, or a build tool's configuration. The Radar kept the blip in Trial for three years, saying the technique was old but under-used, and hoped that Martin Fowler and Rebecca Parsons's book *Domain-Specific Languages* (2010) would change that. Today DSLs are everywhere, even if few people call them that: Gradle's Kotlin DSL, Terraform's HCL, CI pipelines in YAML, and fluent APIs in most languages. Building your own external DSL, with its own parser, is still rare: most teams write internal DSLs, inside a host language like Kotlin or Ruby.

## Level 1 — What it is (~15 min)

A computer language of limited expressiveness, focused on one domain.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/domain-specific-languages) (~2 min) — read the October 2012 and August 2010 versions. Note the two kinds of DSL the 2010 version names: internal and external.
- [ ] **~10 min** · Read: [Domain Specific Language](https://martinfowler.com/bliki/DomainSpecificLanguage.html) (Martin Fowler, May 2008, ~2 min) — the short definition, and the difference between internal and external DSLs.

## Level 2 — One example, many forms (~1 hour)

See the same problem expressed as several kinds of DSL.

- [ ] **~1 hour** · Read: [Domain-Specific Languages: An Introductory Example](https://www.informit.com/articles/article.aspx?p=1592379) (Martin Fowler, InformIT, Sep 2010, seven short pages, ~25 min) — the first chapter of the book: a state machine for a secret compartment, configured with Java code, with XML, and with a custom syntax. Read sections 1.1 to 1.4 closely. They show why a DSL sits on top of a "semantic model", the most useful idea in the book.

## Level 3 — Try it (~30 min)

Design a tiny internal DSL.

- [ ] **~30 min** · **Do:** Pick something in a project you know that's written as repetitive code or long configuration, such as test data, validation rules or a workflow. Write a small internal DSL for it in your language, with a fluent API or builder, and rewrite one example with it. Done when someone who knows the domain, but not the code, could read your example.

## If you have extra time

- [ ] **~1 hour** · Watch: [Introduction to Domain Specific Languages](https://www.infoq.com/presentations/domain-specific-languages/) (Martin Fowler, JAOO, Oct 2006, 25 min) — an earlier talk version of the same example, with the trade-offs of internal and external DSLs. Watch it if you prefer talks to reading.
- [ ] **~25 min** · Read: [An Interview with Martin Fowler and Rebecca Parsons on Domain-Specific Languages](https://www.informit.com/articles/article.aspx?p=1637532) (Neal Ford, InformIT, Sep 2010, ~10 min) — the authors on why general-purpose languages aren't enough, and how DSLs differ from polyglot programming.

## Wrap-up

This plan covers DSLs for a generalist. If you want to build external DSLs with their own parsers, the book is the next step. Tools for building DSLs are covered in [[Language workbenches]].

**Left out from the blip:** ANTLR, the parser generator that the August 2010 version mentions. You only need it to build an external DSL, which is beyond this plan.

## Review the blip

- [ ] **~5 min** · Re-read [Domain-Specific Languages](https://www.thoughtworks.com/radar/languages-and-frameworks/domain-specific-languages) now that you know the topic.

## Related blips

- **[[Language workbenches]]**: tools for building DSLs and their editors.
- **[[Gradle Kotlin DSL]]**: a widely used internal DSL, for build scripts.
- **[[Next-generation test tools]]**: tools like Cucumber, whose scenarios are a DSL for describing behavior.
