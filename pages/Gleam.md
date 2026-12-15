- **Blip:** [Gleam](https://www.thoughtworks.com/radar/languages-and-frameworks/gleam)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know at least one functional language feature, like pattern matching, and what the Erlang VM (BEAM) is known for.

---

## Current state (late 2026)

Gleam is a statically typed functional language for the Erlang virtual machine, the BEAM, created by Louis Pilfold, with version 1.0 out in March 2024. It brings a friendly syntax, a strict type system and helpful compiler errors to the BEAM's famous strengths: lightweight processes, fault tolerance and distribution. It can call Erlang and Elixir code, and it also compiles to JavaScript, so the same language can run in the browser. It's growing steadily: new releases come every month or two, the first all-Gleam conference took place in London in 2026, and its tooling, such as the language server, keeps improving. Meanwhile [[Elixir]] is adding a gradual type system of its own, so typed code on the BEAM is no longer only Gleam's niche.

## Level 1 — What it is (~25 min)

Know what Gleam is, and what it adds to the BEAM.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/gleam) (~1 min) — type safety on the BEAM, and interoperability with Erlang and Elixir.
- [ ] **~20 min** · Read: [Frequently asked questions](https://gleam.run/frequently-asked-questions/) (Gleam, ~6 min) — short answers to what you'd ask first: what Gleam compiles to, whether it will get type classes, how message passing is typed, and what Elixir's new type system means for Gleam.

## Level 2 — Write some Gleam (~1 hour)

Learn the language basics, interactively.

- [ ] **~1 hour** · **Do:** Work through the [Gleam Language Tour](https://tour.gleam.run/) (Gleam), which runs in the browser, up to the end of the chapter on data types, including custom types and pattern matching. If you know Elixir, keep [Gleam for Elixir users](https://gleam.run/cheatsheets/gleam-for-elixir-users/) (Gleam) open next to it. Done when you can write a function that pattern-matches on a custom type, and you can say what the compiler caught that a dynamic language wouldn't.

## Wrap-up

This plan covers it for a generalist. To build something real, the next step is a Gleam web server on the BEAM, or a front end with Lustre, a Gleam web framework.

## Review the blip

- [ ] **~5 min** · Re-read [Gleam](https://www.thoughtworks.com/radar/languages-and-frameworks/gleam) now that you know the topic.

## Related blips

- **[[Elixir]]**: the other main modern language on the BEAM, whose ecosystem Gleam can use.
