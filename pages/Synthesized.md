- **Blip:** [Synthesized](https://www.thoughtworks.com/radar/platforms/synthesized)
- **Time:** ~40 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've worked with test environments and their databases.

---

## Current state (late 2026)

Test data is a perennial problem: tests need realistic data, but copying production exposes personal and sensitive information. The usual answers are masking (replacing sensitive values in a production copy), subsetting (taking a smaller, consistent slice of it) and synthesis (generating fake data with the same statistical shape). Synthesized is a commercial platform, from a London startup, that does all three, configured as code and run in build pipelines. Since the blip, it has repositioned itself for enterprise migrations, especially SAP, and for testing AI agents: it now calls itself "the safe-state layer for enterprise AI agents", giving agents a production-like copy of the data to work on. Its main competitor in the Radar is [[Tonic.ai]].

## Level 1 — What it is (~15 min)

Know the three ways to get safe test data, and what Synthesized automates.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/synthesized) (~1 min) — masking, subsetting and synthetic data, and the integration with build pipelines.
- [ ] **~10 min** · Skim: [Synthesized documentation](https://docs.synthesized.io/home/) (Synthesized docs) — what the platform does today, and how a masking or generation job is configured.

## Level 2 — Plan your test data (~20 min)

Decide how a real system's test data should be produced.

- [ ] **~20 min** · **Do:** Pick a database you know, and list its main tables. For each, decide whether test environments should get it as is (reference data), masked, subsetted, or generated, and which columns need masking. Note where tables reference each other, since masking and subsetting must keep those references consistent. Done when you have a table you could hand to whoever sets up a tool like Synthesized, and you know which part is hardest.

## Wrap-up

This plan covers it. A competing platform has its own plan, [[Tonic.ai]].

## Review the blip

- [ ] **~5 min** · Re-read [Synthesized](https://www.thoughtworks.com/radar/platforms/synthesized) now that you know the topic.

## Related blips

- **[[Tonic.ai]]**: a similar platform for generating realistic, de-identified test data.
- **[[Synthetic Data Vault]]**: an open-source library for generating synthetic data, rather than a full platform.
