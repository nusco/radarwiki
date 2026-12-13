- **Blip:** [Google Mainframe Assessment Tool](https://www.thoughtworks.com/radar/tools/google-mainframe-assessment-tool)
- **Time:** ~40 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

A short plan: this is a specialized tool for mainframe modernization projects, and its main lesson applies to any legacy codebase.

---

## Current state (late 2026)

Mainframes still run core systems in banking, insurance and government, often in COBOL that few people still understand. Google made its Mainframe Assessment Tool (MAT) generally available in April 2025, as part of its mainframe modernization offering on Google Cloud: it parses mainframe code deterministically to map call flows and data dependencies, then uses Gemini to summarize the code, document it, extract business rules and generate test cases. The April 2026 Radar put it in Assess, as a good example of a broader pattern: AI understands legacy code much better when it builds on a structural analysis of the system. It doesn't support every mainframe stack yet. It isn't in the November 2026 Radar.

## Level 1 — What it is (~25 min)

Explain how MAT combines deterministic parsing with generative AI, and why the combination matters.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/google-mainframe-assessment-tool) (~1 min) — deterministic parsers as the foundation, generative AI on top.
- [ ] **~10 min** · Read: [Mainframe Assessment Tool overview](https://docs.cloud.google.com/mainframe-assessment-tool/docs/overview) (Google Cloud docs, ~4 min) — what the tool analyzes, the supported languages and environments, and where it fits in a migration.
- [ ] **~10 min** · Read: [Accelerate mainframe modernization with Google Cloud AI](https://cloud.google.com/blog/products/infrastructure-modernization/accelerate-mainframe-modernization-with-google-cloud-ai) (Nirav Mehta and David Yahalom, Google Cloud, Apr 2025, ~4 min) — the announcement of MAT and its companion tools for rewriting code. It's a product announcement, so read it for the workflow.

## Level 2 — Apply the idea (~15 min)

Split the understanding of a legacy system between parsers and interpretation.

- [ ] **~15 min** · **Do:** Think of a legacy system you know, mainframe or not. List what a newcomer would need to understand it: call flows, data dependencies, business rules, batch schedules. For each, write whether a parser could extract it reliably, or whether it needs interpretation by a person or an AI. That split is the design behind MAT.

## Wrap-up

This plan covers it for a generalist. The broader technique is covered in [[Using GenAI to understand legacy codebases]].

## Review the blip

- [ ] **~5 min** · Re-read [Google Mainframe Assessment Tool](https://www.thoughtworks.com/radar/tools/google-mainframe-assessment-tool) now that you know the topic.

## Related blips

- **[[Using GenAI to understand legacy codebases]]**: the broader technique that MAT implements for mainframes, with structural insight as the foundation for AI.
