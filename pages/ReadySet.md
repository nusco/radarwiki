- **Blip:** [ReadySet](https://www.thoughtworks.com/radar/tools/readyset)
- **Time:** ~50 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know SQL, and how read replicas and caches are used to scale a database. The exercise needs Docker.

---

## Current state (late 2026)

ReadySet is a query cache that sits between an application and a MySQL or PostgreSQL database. It speaks the database's wire protocol, so the application only changes its connection string. You choose which queries to cache, and ReadySet keeps their results up to date by reading the database's replication stream, so there's no cache invalidation code to write: the results change as the data changes. It comes from Noria, a research database by Jon Gjengset and others at MIT, built on "partial view materialization". Its company sells a cloud version and newer AI-assisted tools for finding slow queries. It's an alternative to adding read replicas or writing application-level caches with Redis, for read-heavy workloads.

## Level 1 — What it is (~10 min)

Know how ReadySet keeps cached results fresh without invalidation code.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/readyset) (~1 min) — replication streams instead of manual invalidation, partial view materialization, and wire compatibility.
- [ ] **~5 min** · Skim: [ReadySet](https://github.com/readysettech/readyset) (README) — how it works, and which queries it can cache.

## Level 2 — Cache a slow query (~35 min)

Put ReadySet in front of a database, and cache a query.

- [ ] **~35 min** · **Do:** Following the quickstart in the [Readyset Docs](https://readyset.io/docs/) (ReadySet docs), run ReadySet in front of a PostgreSQL or MySQL database with some data, in Docker. Connect through it, find a slow aggregate query, cache it, and compare the times. Then update the underlying rows directly in the database, and check that the cached result changes. Done when you can say which of your application's queries it would help, and which it couldn't cache.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [ReadySet](https://www.thoughtworks.com/radar/tools/readyset) now that you know the topic.

## Related blips

- **[[pg_mooncake]]**: another way to speed up analytical reads on PostgreSQL, with a columnar copy of the data.
