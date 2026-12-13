- **Blip:** [Graft](https://www.thoughtworks.com/radar/platforms/graft)
- **Time:** ~1 hour
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know what a local-first application is, as covered in [[Local-first application]].

---

## Current state (late 2026)

Apps that work offline, or replicas at the edge, usually need to sync data with a server, and most sync systems either copy everything or impose their own data model. Graft, an open-source storage engine in Rust by Carl Sverre, takes another route: it stores data as pages in object storage, like S3, and lets each client fetch only the pages it needs, when it needs them, while still guaranteeing consistent transactions. It doesn't care what the pages contain, and its first main use is as a SQLite extension that syncs a database. The November 2025 Radar put it in Assess, for local-first mobile apps, cross-platform sync and stateless replicas in serverless or embedded systems. It's a young, actively developed project. It isn't in the 2026 Radars.

## Level 1 — Why lazy, partial sync (~45 min)

Explain what Graft does differently from syncing whole datasets.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/graft) (~1 min) — lazy and partial replication with strong consistency, and the comparison with Electric.
- [ ] **~40 min** · Read: [Stop syncing everything](https://sqlsync.dev/posts/stop-syncing-everything/) (Carl Sverre, Mar 2025, ~15 min) — the author's explanation of the problem and of Graft's design, from pages and volumes to how consistency works.

## Level 2 — Try it with SQLite (~15 min)

Open a SQLite database stored in Graft.

- [ ] **~15 min** · **Do:** Following the [Graft docs](https://graft.rs/) for your language, install the SQLite extension, open a Graft volume as a database, create a table and check `pragma graft_status`. Then think of an app of yours with offline users, and write down which data each user would actually need on their device. Done when you can say whether lazy, partial sync would fit it better than syncing everything.

## Wrap-up

This plan covers it for a generalist. A sync engine with a different approach, built around PostgreSQL, is covered in [[Electric]].

## Review the blip

- [ ] **~5 min** · Re-read [Graft](https://www.thoughtworks.com/radar/platforms/graft) now that you know the topic.

## Related blips

- **[[Electric]]**: another sync engine for local-first apps, which syncs data from PostgreSQL instead of working at the storage level.
- **[[Local-first application]]**: the kind of application Graft is well suited to power.
