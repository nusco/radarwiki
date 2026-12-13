- **Blip:** [Cleanlab](https://www.thoughtworks.com/radar/tools/cleanlab)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know the basics of supervised machine learning, and can run a Python notebook.

---

## Current state (late 2026)

Data-centric AI is the idea that improving a dataset often helps a model more than tuning the model. Cleanlab grew out of research at MIT on *confident learning*, a method that uses a model's own predicted probabilities to find labels that are probably wrong. The open-source library applies it, and related checks for outliers and duplicates, to text, images, tables and audio, with any model. Its authors estimated that even famous benchmark datasets like ImageNet contain many thousands of wrong labels. The November 2025 Radar put it in Trial, after production use. A company of the same name also sells commercial products built on it. It isn't in the 2026 Radars.

## Level 1 — Confident learning (~30 min)

Explain how a model can help find the errors in its own training labels.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/cleanlab) (~1 min) — the data-centric idea, and what Cleanlab detects.
- [ ] **~25 min** · Read: [An Introduction to Confident Learning](https://l7.curtisnorthcutt.com/confident-learning) (Curtis Northcutt, ~9 min) — the method explained by its lead author, with examples of label errors it found in real datasets. Skim the math, and focus on the intuition.

## Level 2 — Clean a dataset (~45 min)

Find the problems in a real dataset, and see whether fixing them helps.

- [ ] **~45 min** · **Do:** Run the [Detecting Issues in Tabular Data](https://docs.cleanlab.ai/stable/tutorials/datalab/tabular.html) tutorial (Cleanlab docs) in a notebook. Then point it at a labeled dataset you know, even a small one. Look at the ten examples it ranks as most likely mislabeled, and decide for each whether it's really wrong. Done when you've estimated how many of its flags were right, and whether retraining on the corrected data improved the model.

## Wrap-up

This plan covers it. Checking data against explicit rules, rather than with a model, is the job of tools like [[Great Expectations]].

## Review the blip

- [ ] **~5 min** · Re-read [Cleanlab](https://www.thoughtworks.com/radar/tools/cleanlab) now that you know the topic.

## Related blips

- **[[Great Expectations]]**: a data quality tool based on explicit rules, which complements Cleanlab's model-based checks.
