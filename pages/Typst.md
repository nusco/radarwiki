- **Blip:** [Typst](https://www.thoughtworks.com/radar/tools/typst)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

---

## Current state (late 2026)

Typst started as the master's theses of Laurenz Mädje and Martin Haug at TU Berlin, and its compiler was released as open source in March 2023, as a modern alternative to LaTeX: a simpler markup, a real scripting language instead of macros, readable error messages, and much faster, incremental compilation. It's written in Rust, and the compiler is free to self-host, while the company behind it also sells a collaborative online editor. The April 2026 Radar put it in Trial for programmatic document generation, such as bank statements produced at scale from data. LaTeX still dominates academic publishing, but Typst's ecosystem of packages and templates grows quickly. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Explain what Typst does better than LaTeX, and why it suits generated documents.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/typst) (~1 min) — faster compilation, simpler syntax, scripting, and data loading from JSON or CSV.
- [ ] **~10 min** · Skim: [Typst](https://github.com/typst/typst) (README) — the example at the top, which shows markup, math and a bit of scripting side by side, and the design principles.

## Level 2 — Generate a document (~1 hour)

Write a document in Typst, then generate one from data.

- [ ] **~25 min** · Read: [Writing in Typst](https://typst.app/docs/tutorial/writing-in-typst/) (Typst docs, ~8 min) — the first chapter of the official tutorial: markup, images, figures and math. Try the examples in the [online app](https://typst.app/) or with the CLI as you read.
- [ ] **~35 min** · **Do:** Install the Typst CLI, and write a small template for a monthly statement or a report. Load the data from a JSON or CSV file (see [json](https://typst.app/docs/reference/data-loading/json/) in the reference), loop over the records to build a table, and add a conditional, like highlighting negative amounts. Compile it with `typst compile`, change the data, and compile again. Done when one template produces correct documents from two different data files.

## If you have extra time

- [ ] **~45 min** · Read: [Guide for LaTeX Users](https://typst.app/docs/guides/for-latex-users/) (Typst docs, ~15 min) — if you know LaTeX, how its concepts map to Typst: commands, environments, packages, math. It's the fastest way to judge whether you could switch.

## Wrap-up

This plan covers it. For generated documents, the next step is a package from the [Typst Universe](https://typst.app/universe/) that matches your use case, such as a report or invoice template.

## Review the blip

- [ ] **~5 min** · Re-read [Typst](https://www.thoughtworks.com/radar/tools/typst) now that you know the topic.

## Related blips

- **[[pdfmake]]**: another way to generate PDF documents from data, defined in JavaScript instead of a markup language.
