- **Blip:** [Couchbase](https://www.thoughtworks.com/radar/platforms/couchbase)
- **Time:** ~40 minutes
- **Radar edition:** October 2012 to March 2022 (three editions)
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This plan assumes that you know what a document database is, as covered in [[MongoDB]].

---

## Current state (late 2026)

Couchbase was born in 2011, when the company behind Membase, a persistent version of the memcached cache, merged with CouchOne, the company behind the CouchDB document database. The early Radar saw it mostly as a cache that you could drop in for memcached. Since then, Couchbase grew into a general distributed document database with a SQL-like query language, and a managed cloud service, Capella. When the Radar came back to it in 2022, it was for a different reason: Couchbase Mobile, which keeps an embedded database on the device in sync with the server, and lets apps work offline. That need grew with edge and IoT devices, and with the wider "local-first" movement. Couchbase remains a solid but niche choice, well behind MongoDB in adoption.

## Level 1 — From cache to document database (~20 min)

Where Couchbase came from, and how it differs from CouchDB.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/couchbase) (~2 min) — read the May 2013 and March 2022 versions. Note how the reason for recommending it changed.
- [ ] **~15 min** · Read: [CouchDB versus Couchbase: What are the differences, and what happened to Membase?](https://www.infoq.com/news/2012/05/couchdb-vs-couchbase-membase) (Rick Hightower, InfoQ, May 2012, ~6 min) — how the two products merged, and why Couchbase and CouchDB are different databases despite the name.

## Level 2 — Sync with the edge (~20 min)

The feature that brought Couchbase back to the Radar.

- [ ] **~20 min** · Skim: [Sync Gateway](https://docs.couchbase.com/sync-gateway/current/introduction.html) (Couchbase docs, ~4 min) — the architecture diagram shows how Couchbase Lite on the device, Sync Gateway and the server fit together. Then think of an app you use that must work offline, such as a field-service or note-taking app. Note which data you'd let each user sync, and what should happen when two devices change the same document while offline.

## Wrap-up

This plan covers it. The broader idea of apps that keep working without a server is in [[Local-first application]].

## Review the blip

- [ ] **~5 min** · Re-read [Couchbase](https://www.thoughtworks.com/radar/platforms/couchbase) now that you know the topic.

## Related blips

- **[[MongoDB]]**: the most popular document database, Couchbase's main competitor.
- **[[NoSQL]]**: the family of databases that Couchbase belongs to.
- **[[Local-first application]]**: a later blip on apps that keep their data on the device and sync it, as Couchbase Mobile does.
