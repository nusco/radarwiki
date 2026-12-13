- **Blip:** [TOON (Token-Oriented Object Notation)](https://www.thoughtworks.com/radar/languages-and-frameworks/toon-token-oriented-object-notation)
- **Time:** ~45 minutes
- **Radar edition:** April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you build applications that send structured data to an LLM.

---

## Current state (late 2026)

When an application puts a list of records into a prompt as JSON, much of the token budget goes to repeated keys, quotes and braces. TOON, released as open source in October 2025, encodes the same data more compactly for LLMs: arrays of uniform objects become a header with the field names, followed by one row per record, a bit like YAML and CSV combined. It went viral quickly. The April 2026 Radar put it in Assess as a "last-mile" optimization: keep JSON everywhere else, and convert only when building the prompt. It's the wrong choice for deeply nested or irregular data, and for flat tables CSV is often smaller still. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

See what TOON looks like, and where it saves tokens.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/toon-token-oriented-object-notation) (~2 min) — where TOON helps, and the many cases where it doesn't.
- [ ] **~10 min** · Read: [Getting Started](https://toonformat.dev/guide/getting-started) (TOON docs, ~4 min) — the syntax, with JSON and TOON side by side, and how to convert from the command line.

## Level 2 — Measure it on your data (~30 min)

Check whether TOON pays off for the data your application sends.

- [ ] **~30 min** · **Do:** Take a real piece of structured data your application puts in prompts, or a public dataset of records. Convert it with `npx @toon-format/cli input.json -o output.toon`, and also export it as CSV. Count the tokens of each with your model provider's tokenizer or token-counting API. Then ask the model the same few questions about the data in each format, and compare the answers. Done when you can say whether the savings justify adding a conversion step. The [repository](https://github.com/toon-format/toon) has the authors' own benchmarks, if you want to compare.

## Wrap-up

This plan covers it. Deciding what goes into the context in the first place usually saves more than encoding it more tightly, which is the subject of [[Context engineering]].

## Review the blip

- [ ] **~5 min** · Re-read [TOON (Token-Oriented Object Notation)](https://www.thoughtworks.com/radar/languages-and-frameworks/toon-token-oriented-object-notation) now that you know the topic.

## Related blips

- **[[Context engineering]]**: TOON is one small technique for fitting more useful data into a model's context.
