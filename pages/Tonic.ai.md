- **Blip:** [Tonic.ai](https://www.thoughtworks.com/radar/platforms/tonic-ai)
- **Time:** ~40 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[Synthesized]], which introduces masking, subsetting and synthetic data for testing.

---

## Current state (late 2026)

Tonic.ai is a commercial platform for safe, realistic data, founded in 2018. It started with structured data: masking and synthesizing production databases for development and testing, and spinning up disposable test databases on demand. It then moved into unstructured data with Tonic Textual, which finds and replaces personal information in documents, emails and chat logs. That's where its focus has shifted since the blip: preparing company data for AI, from RAG systems and fine-tuning to licensing data to AI labs, with each person replaced by a consistent fake identity across every document. For classic test data, it competes with [[Synthesized]].

## Level 1 — What it is (~15 min)

Know what Tonic.ai does for structured and unstructured data.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/tonic-ai) (~2 min) — structured and unstructured data, differential privacy, Tonic Ephemeral and Tonic Textual.
- [ ] **~10 min** · Skim: [Tonic Textual](https://www.tonic.ai/products/textual) (Tonic.ai) — how de-identification works for unstructured text, and why identities have to stay consistent across documents.

## Level 2 — De-identify documents (~20 min)

See how hard it is to remove personal data from free text.

- [ ] **~20 min** · **Do:** Take a short document with personal information, such as a made-up support ticket or email thread with names, emails, addresses and an account number. Before using any tool, mark every piece of personal data yourself. Then run it through the free trial of Tonic Textual, following the [Tonic Textual guide](https://docs.tonic.ai/textual) (Tonic.ai docs), and compare its findings with yours. Done when you know what it caught, what it missed, and whether the replacements kept the text readable.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Tonic.ai](https://www.thoughtworks.com/radar/platforms/tonic-ai) now that you know the topic.

## Related blips

- **[[Synthesized]]**: a similar platform for test data, with a comprehensive suite of tools.
- **[[Synthetic Data Vault]]**: a library-focused approach to generating synthetic data, in contrast to Tonic.ai's platform.
- **[[Retrieval-augmented generation (RAG)]]**: Tonic Textual helps prepare unstructured data for RAG systems.
