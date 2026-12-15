- **Blip:** [Metabase](https://www.thoughtworks.com/radar/tools/metabase)
- **Time:** ~1 hour
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you can write basic SQL. The exercise needs Docker.

---

## Current state (late 2026)

Metabase is an open-source business intelligence tool, started in 2015, for asking questions of a database and turning the answers into charts and dashboards, with a point-and-click query builder for people who don't write SQL. It belongs to the generation of open-source BI tools, together with Apache Superset, that replaced the 2010s suites described in [[Open source BI-ETL tools]]. Like them, it's "open core": the free version covers most needs, and paid plans add features like permissions at row level and white-label embedding. The Radar highlighted its embedding SDK, which lets you put Metabase charts and dashboards inside your own application. It's actively developed, and has added AI features for asking questions in natural language.

## Level 1 — What it is (~15 min)

Know what Metabase does, and who it's for.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/metabase) (~1 min) — a lightweight BI tool, and the SDK for embedding dashboards in applications.
- [ ] **~10 min** · Skim: [Getting started overview](https://www.metabase.com/docs/latest/getting-started/start) (Metabase docs) — the main concepts: questions, dashboards, collections and models.

## Level 2 — Build a dashboard (~45 min)

Connect Metabase to a database, and build a small dashboard.

- [ ] **~45 min** · **Do:** Run Metabase locally, following [Running Metabase on Docker](https://www.metabase.com/docs/latest/installation-and-operation/running-metabase-on-docker) (Metabase docs). Explore the sample database it ships with, or connect a database of yours. Ask three questions: one with the query builder, one in SQL, and one that filters a time series. Put them on a dashboard with a filter. Done when someone who doesn't know SQL could use the dashboard to answer a question you didn't anticipate.

## Wrap-up

This plan covers it. If you want to embed analytics in your own application, read Metabase's [Modular embedding SDK](https://www.metabase.com/docs/latest/embedding/sdk/introduction) docs.

## Review the blip

- [ ] **~5 min** · Re-read [Metabase](https://www.thoughtworks.com/radar/tools/metabase) now that you know the topic.

## Related blips

- **[[Apache Superset]]**: the other main open-source BI tool for dashboards and exploration.
- **[[Open source BI-ETL tools]]**: the earlier generation of open-source BI that tools like Metabase replaced.
