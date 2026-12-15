- **Blip:** [TabPFN](https://www.thoughtworks.com/radar/tools/tabpfn)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[Foundation models for structured data]], and its exercise that compares TabPFN with gradient-boosted trees.

---

## Current state (late 2026)

TabPFN is a transformer pretrained on millions of synthetic tables, which predicts on a new table in a single forward pass: the training rows go in as context, and the predictions come out, with no training or tuning. It came out of research at the University of Freiburg, and became widely known with a January 2025 paper in *Nature*, the version the Radar describes, limited to small datasets. Its authors founded Prior Labs to develop it, and it has grown fast: TabPFN-2.5 in November 2025, and [TabPFN-4](https://www.marktechpost.com/2026/12/02/prior-labs-tabpfn-4-tabular-foundation-model-10-million-rows/) in December 2026, which takes up to 10 million rows as context. Two caveats: the newer models' licenses restrict commercial use without a paid license, and TabPFN-4 is only available through Prior Labs' API until its weights are released in 2027.

## Level 1 — What it is (~35 min)

Know how TabPFN predicts without training.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/tabpfn) (~1 min) — in-context learning on small tables, and the limits on scale and regression.
- [ ] **~30 min** · Read: [Accurate predictions on small data with a tabular foundation model](https://www.nature.com/articles/s41586-024-08328-6) (Noah Hollmann, Samuel Müller, Frank Hutter et al., *Nature*, Jan 2025, ~10 min for these sections) — the paper behind the blip. Read the abstract and the first section, up to the description of how the model is pretrained on synthetic data, and look at the first figure. Skip the methods.

## Level 2 — Find its limits (~35 min)

Check how TabPFN behaves outside its comfort zone, and whether you could use it at work.

- [ ] **~35 min** · **Do:** Building on the exercise in [[Foundation models for structured data]], run TabPFN on a regression task, and on a dataset with tens of thousands of rows. Note the accuracy and the time, on CPU and, if you have one, on GPU. Then read the license of the version you used, in the [TabPFN README](https://github.com/PriorLabs/TabPFN) (Prior Labs). Done when you can say for which of your datasets TabPFN would be a good first model, and whether you could use it in production.

## Wrap-up

This plan covers it for a generalist. Tabular foundation models are a fast-moving field: before relying on one, check the current versions and benchmarks.

## Review the blip

- [ ] **~5 min** · Re-read [TabPFN](https://www.thoughtworks.com/radar/tools/tabpfn) now that you know the topic.

## Related blips

- **[[Foundation models for structured data]]**: the technique of using pretrained models like TabPFN on tables, which the Radar added in November 2026.
