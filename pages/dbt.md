- **Blip:** [dbt](https://www.thoughtworks.com/radar/languages-and-frameworks/dbt)
- **Time:** ~1 hour 50 minutes
- **Radar edition:** November 2019, April 2021, September 2023 and October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you can write SQL, and that you know what a data warehouse is.

---

## Current state (late 2026)

dbt ("data build tool") lets analysts and engineers write data transformations as SQL `select` statements, organized as models that reference each other, and handles the rest: running them in dependency order inside the warehouse, testing the results, and generating documentation and lineage. It brought software engineering practices, such as version control, modularity, tests and code review, to analytics, and it became the standard for the "T" in ELT. Two big changes since the 2024 blip: dbt Labs rewrote dbt's engine in Rust ("Fusion", 2025), much faster and able to understand SQL, and in June 2026 it merged with Fivetran, the leading data ingestion company. The new engine's core is open source as dbt Core v2, while some of its features are under a source-available license. dbt remains the default choice for SQL transformations.

## Level 1 — What it is (~25 min)

Know what dbt does, and the ideas behind it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/dbt) (~4 min for all versions) — engineering rigor for SQL transformations, adapters, and the trade-offs of dbt Cloud versus dbt Core.
- [ ] **~20 min** · Read: [The dbt Viewpoint](https://docs.getdbt.com/community/resources/viewpoint) (dbt Labs, ~5 min) — the manifesto behind dbt: analytics is code, and should be built with the practices of software engineering.

## Level 2 — Build a project (~1 hour 20 min)

Build a small dbt project on your machine, with tests and documentation.

- [ ] **~1 hour 20 min** · **Do:** Follow [Quickstart for dbt v1 using DuckDB](https://docs.getdbt.com/guides/duckdb) (dbt docs), which runs entirely on your laptop. Build the models, look at the compiled SQL and the dependency graph, add a test that fails, then fix it. Generate and open the documentation site. Done when you can explain what `ref()` does, and how dbt decided the order in which to run your models.

## Wrap-up

This plan covers it for a generalist. Tools that build on dbt have their own plans, such as [[Astronomer Cosmos]] for running it in Airflow, and [[Power user for dbt]] for editing it in VS Code.

## Review the blip

- [ ] **~5 min** · Re-read [dbt](https://www.thoughtworks.com/radar/languages-and-frameworks/dbt) now that you know the topic.

## Related blips

- **[[Snowflake]]**: one of the cloud data warehouses that dbt integrates with.
- **[[BigQuery]]**: another data warehouse that dbt supports through an adapter.
