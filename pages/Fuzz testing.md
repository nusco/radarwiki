- **Blip:** [Fuzz testing](https://www.thoughtworks.com/radar/techniques/fuzz-testing)
- **Time:** ~2 hours
- **Radar edition:** April 2025
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you write automated tests. The Level 2 exercise uses Go, but you don't need to know it well.

---

## Current state (late 2026)

Fuzzing dates back to 1989, when Barton Miller's students crashed Unix utilities by feeding them random input. Coverage-guided fuzzers such as AFL and libFuzzer made it far more effective in the 2010s, and Google's OSS-Fuzz has run them on open-source projects continuously since 2016. Fuzzing is now built into some toolchains, like Go's since 1.18. Two things have changed recently. LLMs can write the fuzz targets that used to take a specialist: in November 2024, Google [reported](https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html) 26 new vulnerabilities found this way, including one in OpenSSL. And AI-generated code makes it more needed, which is why the Radar put fuzzing straight into Adopt in April 2025.

## Level 1 — What it is (~25 min)

Know what fuzzing is, and what kinds of bugs it finds.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/fuzz-testing) (~1 min) — the HTTP example, and the link with AI-generated code.
- [ ] **~20 min** · Read: [Fuzzing: Breaking Things with Random Inputs](https://www.fuzzingbook.org/html/Fuzzer.html) (Andreas Zeller et al., The Fuzzing Book, ~7 min for these sections) — a free textbook chapter by researchers who teach the subject. Read "A Testing Assignment", "A Simple Fuzzer" and "Bugs Fuzzers Find", and skip the code details. You'll get the story of the original experiment, and the main classes of bugs: buffer overflows, missing error checks and rogue numbers.

## Level 2 — Write a fuzz test (~50 min)

Write and run a coverage-guided fuzz test, and fix what it finds.

- [ ] **~10 min** · Read: [Go Fuzzing](https://go.dev/doc/security/fuzz/) (Go docs, ~5 min for the overview) — read "Overview" and the annotated example: the fuzz target, the seed corpus and the fuzzing arguments. These ideas are the same in most coverage-guided fuzzers.
- [ ] **~40 min** · **Do:** Work through [Tutorial: Getting started with fuzzing](https://go.dev/doc/tutorial/fuzz) (Go docs, ~15 min of bare work). You write a function that reverses a string, fuzz it, and fix two bugs that the fuzzer finds. Done when your fuzz test runs for a minute without failures, and you can explain both bugs.

## Level 3 — Fuzz AI-generated code (~45 min)

Use fuzzing to check code that you didn't write yourself.

- [ ] **~45 min** · **Do:** Ask a coding assistant to write a small parser in Go, such as a function that parses durations like "1h30m" or a simple CSV line splitter, together with its unit tests. Check that the tests pass. Then write a fuzz test for it, with two properties: it never panics, and for valid output, formatting and parsing again gives the same result. Run it for a few minutes. Done when you have a list of the failures that the fuzzer found and the unit tests missed, or a fuzz run of 10 minutes without failures.

## If you have extra time

- [ ] **~20 min** · Read: [Leveling Up Fuzzing: Finding more vulnerabilities with AI](https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html) (Oliver Chang, Dongge Liu and Jonathan Metzman, Google Security Blog, Nov 2024, ~7 min) — how Google uses LLMs to write fuzz targets for OSS-Fuzz projects, and the OpenSSL bug that this found.

## Wrap-up

This plan covers the technique for a generalist. Fuzzing REST APIs, the blip's HTTP example, is covered in [[WuppieFuzz]].

## Review the blip

- [ ] **~5 min** · Re-read [Fuzz testing](https://www.thoughtworks.com/radar/techniques/fuzz-testing) now that you know the topic.

## Related blips

- **[[Complacency with AI-generated code]]**: one reason fuzzing matters more now, as a check on code that nobody reviewed closely.
