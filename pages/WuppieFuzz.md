- **Blip:** [WuppieFuzz](https://www.thoughtworks.com/radar/tools/wuppiefuzz)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you build or test REST APIs described with OpenAPI.

---

## Current state (late 2026)

Fuzzing, throwing large numbers of unexpected inputs at a program to make it fail, has been around since the late 1980s, and coverage-guided fuzzers like AFL made it far more effective in the 2010s by favoring inputs that reach new code. WuppieFuzz brings that approach to REST APIs. TNO, the Dutch applied research organization, released it as open source and described it in a paper in December 2025: it builds request sequences from an OpenAPI definition, mutates them, and uses coverage of the server's code to steer the search. The April 2026 Radar put it in Assess, as a complement to example-based API tests, while noting that teams still need to see how it fits in CI. Code coverage feedback is limited to some server languages. It isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Explain what a coverage-guided API fuzzer finds that scripted tests miss.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/wuppiefuzz) (~1 min) — the kinds of issues it can uncover, and the open questions about CI and overhead.
- [ ] **~15 min** · Read: [WuppieFuzz: Coverage-Guided, Stateful REST API Fuzzing](https://arxiv.org/abs/2512.15554) (TNO, Dec 2025, ~5 min for the abstract and introduction) — the authors' description: why API fuzzing has to be stateful (requests depend on earlier responses), and how coverage guides the fuzzer. Read the abstract and the introduction in the full text.

## Level 2 — Fuzz an API (~45 min)

Run WuppieFuzz against an API, and triage what it finds.

- [ ] **~10 min** · Skim: [WuppieFuzz](https://github.com/TNO-S3/WuppieFuzz) (README) — how to run it, what it needs (an OpenAPI file, and optionally a coverage agent on the server), and which languages support code coverage.
- [ ] **~35 min** · **Do:** Pick an API with an OpenAPI definition that you can run locally: one of yours, or a sample like the Swagger Petstore. Run WuppieFuzz against it for about twenty minutes, without code coverage if your server's language isn't supported. Look through the failing requests it reports. Done when you've classified each finding as a real bug, a missing validation, or noise, and you can say whether you'd add it to your pipeline.

## Wrap-up

This plan covers it. Fuzzing is a broader technique, with its own plan in [[Fuzz testing]].

## Review the blip

- [ ] **~5 min** · Re-read [WuppieFuzz](https://www.thoughtworks.com/radar/tools/wuppiefuzz) now that you know the topic.

## Related blips

- **[[Fuzz testing]]**: the technique that WuppieFuzz applies to REST APIs.
- **[[Property-based unit testing]]**: another way to test with generated inputs instead of hand-picked examples, at the level of functions.
