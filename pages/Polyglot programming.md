- **Blip:** [Polyglot programming](https://www.thoughtworks.com/radar/techniques/polyglot-programming)
- **Time:** ~1 hour
- **Radar edition:** April 2010 to April 2019 (three editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-07
- **Status:** #undone

---

## Current state (late 2026)

In 2006, Neal Ford, a Thoughtworker, named the trend of writing one application in several languages, each where it fits best. The Radar put it in Trial in 2010, when new languages on the JVM and .NET made it easy. Since then, polyglot systems became normal: a web app might combine TypeScript, Python, SQL and a bit of Go, and microservices let each team pick its own language. The pendulum then swung back, as companies tried to limit the number of languages to keep hiring, tooling and maintenance under control. The Radar's 2019 version takes a middle position: support a few languages that serve different needs, not as many as possible. Coding agents shift the balance again, because they make an unfamiliar language cheaper to write, but not to maintain.

## Level 1 — One application, many languages (~15 min)

The idea, from the Thoughtworker who named it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/polyglot-programming) (~2 min) — read the April 2019 version, about the push to standardize languages.
- [ ] **~10 min** · Read: [Polyglot Programming](https://nealford.com/memeagora/2006/12/05/Polyglot_Programming.html) (Neal Ford, Dec 2006, ~2 min) — the post that named the trend: applications written in several languages at once, each for the part it suits.

## Level 2 — How many languages is too many? (~45 min)

Weigh the benefit of the right language against the cost of one more.

- [ ] **~25 min** · Read: [Choose Boring Technology](https://mcfunley.com/choose-boring-technology) (Dan McKinley, Mar 2015, ~8 min) — the best-known argument for restraint: every company has a few "innovation tokens", and each new technology spends one. It's about technology in general, so read it with languages in mind.
- [ ] **~20 min** · **Do:** List the languages used in a system or organization you know, including scripts, SQL and configuration languages. For each one, write what job it does that the others couldn't do as well. Done when you've decided which language you'd retire first, and which job you'd hand to a new language, if any.

## Wrap-up

This plan covers it. The tooling problem that polyglot programming created, editors that handle many languages, is in [[Polyglot development environments]]. The same idea applied to databases is in [[Polyglot Persistence]].

## Review the blip

- [ ] **~5 min** · Re-read [Polyglot programming](https://www.thoughtworks.com/radar/techniques/polyglot-programming) now that you know the topic.

## Related blips

- **[[Polyglot development environments]]**: the tools that a codebase in many languages needs, which the Radar was skeptical about at the time.
- **[[Polyglot Persistence]]**: the same idea, applied to choosing a different database for each job.
- **[[JVM as platform]]**: the platform that made mixing languages in one application easy, at the time of the blip.
- **[[Node overload]]**: the Radar's warning against using Node.js everywhere just to have one language.
