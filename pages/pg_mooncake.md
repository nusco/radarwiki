- **Blip:** [pg_mooncake](https://www.thoughtworks.com/radar/platforms/pg-mooncake)
- **Time:** ~50 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know PostgreSQL, and the difference between row storage for transactions and columnar storage for analytics. The exercise needs Docker.

---

## Current state (late 2026)

pg_mooncake is an open-source PostgreSQL extension from Mooncake Labs, a startup founded by former SingleStore engineers, that lets you run fast analytical queries inside Postgres, so you don't need a separate data warehouse for them. The version the blip describes stored columnstore tables as Iceberg or Delta Lake files. Since then, the extension has been redesigned: it now keeps a columnstore mirror of your ordinary Postgres tables, updated in about half a second, stored as Iceberg so other engines can read it too, and queries it with DuckDB. In October 2025, Databricks [acquired Mooncake Labs](https://www.databricks.com/blog/mooncake-labs-joins-databricks-accelerate-vision-lakebase) for Lakebase, its Postgres database for AI agents, after buying the Postgres provider Neon earlier that year. The extension is still open source and maintained.

## Level 1 — What it is (~15 min)

Know what pg_mooncake adds to Postgres, and how it works today.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/pg-mooncake) (~1 min) — columnar storage and vectorized execution inside Postgres.
- [ ] **~10 min** · Read: [pg_mooncake](https://github.com/Mooncake-Labs/pg_mooncake) (README, ~4 min for the overview) — how the current version mirrors Postgres tables into Iceberg, and the role of DuckDB. Skip the build instructions.

## Level 2 — Use it (~35 min)

Mirror a table into a columnstore, and compare query times.

- [ ] **~35 min** · **Do:** Run the Docker image and follow the Quick Start in the same README to create a table and its columnstore mirror. Load a few million rows into the table with `generate_series`, then run the same aggregate query against the table and against its mirror, and compare the times. Update some rows and check how fast the mirror sees them. Done when you can say for which queries the mirror is worth it, and what it costs in storage and write overhead.

## Wrap-up

This plan covers it. Other ways to add analytics to Postgres include [[DuckDB]] itself, through its Postgres extensions, and dedicated engines like [[ClickHouse]].

## Review the blip

- [ ] **~5 min** · Re-read [pg_mooncake](https://www.thoughtworks.com/radar/platforms/pg-mooncake) now that you know the topic.

## Related blips

- **[[DuckDB]]**: the analytical engine that pg_mooncake uses inside Postgres.
- **[[Apache Iceberg]]**: the table format in which pg_mooncake stores its columnstore.
