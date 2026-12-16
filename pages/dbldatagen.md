- **Blip:** [dbldatagen](https://www.thoughtworks.com/radar/languages-and-frameworks/dbldatagen)
- **Time:** ~45 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know Python and the basics of Spark DataFrames. The exercise needs Spark locally, or a Databricks workspace.

---

## Current state (late 2026)

Data engineering teams need test data that looks like production, in volume and shape, without copying production's sensitive contents. dbldatagen, the Databricks Labs Data Generator, is an open-source Python library that generates synthetic data as Spark DataFrames from a declarative spec: column types, value ranges, distributions, templates and dependencies between columns, at any scale, from a few rows to billions. It's procedural rather than learned from real data, which makes it cheap and predictable, as the blip points out, compared with the model-based [[Synthetic data for testing and training models]]. It's a Databricks Labs project, so it's maintained by Databricks engineers but without official support. It works in any Spark environment, though it's designed for Databricks.

## Level 1 — What it is (~10 min)

Know what dbldatagen generates, and how you describe it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/dbldatagen) (~1 min) — procedural generation as a cheaper alternative to synthetic data from models.
- [ ] **~5 min** · Skim: [dbldatagen](https://github.com/databrickslabs/dbldatagen) (README) — the features and the example spec.

## Level 2 — Generate test data (~30 min)

Generate a realistic dataset for a pipeline you know.

- [ ] **~30 min** · **Do:** Install dbldatagen with `pip install dbldatagen` in a Python environment with PySpark, or use a Databricks notebook. Using the README and the [documentation](https://databrickslabs.github.io/dbldatagen/public_docs/index.html), write a spec for a table your pipelines process, such as orders, with realistic types, ranges, a skewed distribution and a column that depends on another. Generate a million rows and check their statistics. Done when the data would exercise your pipeline's edge cases, and you know which ones it still misses.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [dbldatagen](https://www.thoughtworks.com/radar/languages-and-frameworks/dbldatagen) now that you know the topic.

## Related blips

- **[[Synthetic data for testing and training models]]**: the novel, model-based approach that dbldatagen's lower-cost procedural generation complements.
