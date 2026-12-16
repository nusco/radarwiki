- **Blip:** [Kedro](https://www.thoughtworks.com/radar/languages-and-frameworks/kedro)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** October 2020 and October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you write data science or data engineering code in Python, for example in notebooks.

---

## Current state (late 2026)

Kedro is an open-source Python framework for structuring data science and machine learning code as maintainable projects, instead of a tangle of notebooks. It gives you a standard project template, a "data catalog" that separates where data lives from the code that uses it, and pipelines built from pure Python functions, which Kedro wires together and can visualize. It was created at QuantumBlack, McKinsey's AI firm, open-sourced in 2019, and is now hosted by the Linux Foundation's LF AI & Data. It reached version 1.0 in 2025 and keeps releasing steadily. Kedro doesn't run or schedule pipelines in production by itself: it deploys onto orchestrators like Airflow or Databricks.

## Level 1 — What it is (~15 min)

Know what Kedro adds to a data science project.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/kedro) (~2 min) — read both versions: engineering practices for data science, and the separation of code and data.
- [ ] **~10 min** · Read: [Welcome](https://docs.kedro.org/en/stable/) (Kedro docs, ~2 min) and skim the page's links to the main concepts: projects, the data catalog, nodes and pipelines.

## Level 2 — Build a pipeline (~55 min)

Turn a small analysis into a Kedro project.

- [ ] **~55 min** · **Do:** Follow the [Spaceflight tutorial](https://docs.kedro.org/en/stable/tutorials/spaceflights_tutorial/) (Kedro docs) up to building and running the data processing pipeline, and open the pipeline in Kedro-Viz. Then add a node of your own, such as a new feature or a summary table, declared in the data catalog. Done when your pipeline runs end to end, and you can say what would be harder to do in a notebook.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Kedro](https://www.thoughtworks.com/radar/languages-and-frameworks/kedro) now that you know the topic.

## Related blips

- **[[Productionizing notebooks]]**: the opposite approach, running notebooks in production instead of restructuring their code as Kedro does.
