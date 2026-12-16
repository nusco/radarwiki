- **Blip:** [Astronomer Cosmos](https://www.thoughtworks.com/radar/tools/astronomer-cosmos)
- **Time:** ~55 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know [[dbt]] and the basics of [[Airflow]]. The exercise needs Docker or a local Airflow.

---

## Current state (late 2026)

Airflow is the most common orchestrator for data pipelines, and dbt is the most common tool for SQL transformations, so many teams run dbt from Airflow. The simple way is one Airflow task that runs the whole dbt project, which hides which model failed and forces you to rerun everything. Astronomer Cosmos, an open-source library from Astronomer, the main commercial company behind Airflow, turns each dbt model into its own Airflow task, with dependencies taken from dbt's graph. You see every model's status and logs in Airflow, and can retry just the one that failed. It's actively developed, and it now supports dbt Fusion, the new dbt engine, as well as dbt Core.

## Level 1 — What it is (~15 min)

Know what Cosmos changes in how dbt runs on Airflow.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/astronomer-cosmos) (~1 min) — dbt nodes as Airflow tasks, the dependency graph in the Airflow UI, and Airflow connections instead of dbt profiles.
- [ ] **~10 min** · Skim: [Astronomer Cosmos](https://astronomer.github.io/astronomer-cosmos/index.html) (Cosmos docs) — the before-and-after screenshots of a dbt project in Airflow, and the example code.

## Level 2 — Run dbt through it (~35 min)

Turn a dbt project into an Airflow DAG, and watch it run.

- [ ] **~35 min** · **Do:** Following [Getting Started with Cosmos on Open-source Apache Airflow](https://astronomer.github.io/astronomer-cosmos/getting_started/open-source.html) (Cosmos docs), add Cosmos to a local Airflow and wrap a small dbt project, such as dbt's jaffle shop example, in a `DbtDag`. Run it, and look at the task graph. Then break one model on purpose, fix it, and retry only that task. Done when you can say what Cosmos gives you over running `dbt build` in a single task.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Astronomer Cosmos](https://www.thoughtworks.com/radar/tools/astronomer-cosmos) now that you know the topic.

## Related blips

- **[[Airflow]]**: the orchestrator that Cosmos integrates dbt workflows into.
- **[[dbt]]**: the transformation tool whose models Cosmos turns into Airflow tasks.
