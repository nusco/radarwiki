- **Blip:** [cargo-mutants](https://www.thoughtworks.com/radar/tools/cargo-mutants)
- **Time:** ~1 hour
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan builds on [[Mutation testing]], which covers the technique, and assumes that you write Rust.

---

## Current state (late 2026)

cargo-mutants is Martin Pool's mutation testing tool for Rust, developed in the open since 2021. Its main selling point is that it needs no configuration and no changes to the source tree: you run `cargo mutants`, and it tells you which deliberate bugs your tests didn't catch. The April 2026 Radar put it in Trial, as the Rust implementation of mutation testing, a technique the Radar was trialing in other languages at the same time. The main cost is time, since every mutant needs a build and a test run, so teams limit runs to changed code or run them in CI. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Know what cargo-mutants does, and what makes it easy to adopt.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/cargo-mutants) (~1 min) — zero configuration, the cost in test time, and the advice to target modules locally and run full suites in CI.
- [ ] **~10 min** · Read: [Goals](https://mutants.rs/goals.html) (cargo-mutants docs, ~3 min) — the tool's design priorities: easy to run on any Rust tree, and only report things worth your attention.

## Level 2 — Run it (~45 min)

Run cargo-mutants on a Rust project, and act on what it finds.

- [ ] **~10 min** · Read: [Using the results](https://mutants.rs/using-results.html) (cargo-mutants docs, ~4 min) — what "caught", "missed", "unviable" and "timeout" mean, and what to do with missed mutants.
- [ ] **~35 min** · **Do:** Install cargo-mutants (`cargo install --locked cargo-mutants`) and run it on a small Rust project of yours with tests, or one crate of a larger project. Pick two missed mutants, and decide for each whether it points to a missing test or to code that doesn't matter. Write a test that catches one of them, and run the tool again on that file. Then look at [testing only the code changed in a diff](https://mutants.rs/in-diff.html), which is how you'd keep runs short in CI.

## Wrap-up

This plan covers it. The technique, and tools for other languages, are covered in [[Mutation testing]].

## Review the blip

- [ ] **~5 min** · Re-read [cargo-mutants](https://www.thoughtworks.com/radar/tools/cargo-mutants) now that you know the topic.

## Related blips

- **[[Mutation testing]]**: the technique that cargo-mutants implements for Rust.
