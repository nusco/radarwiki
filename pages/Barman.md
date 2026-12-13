- **Blip:** [Barman](https://www.thoughtworks.com/radar/tools/barman)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know PostgreSQL, and are comfortable with the command line and Docker.

---

## Current state (late 2026)

Barman (Backup and Recovery Manager) is an open-source tool for PostgreSQL backups, developed for over a decade, now by EnterpriseDB. It takes physical backups, archives the database's write-ahead log (WAL) continuously, keeps a catalog of backups with retention policies, and restores a server to any point in time. The November 2025 Radar put it in Trial, after teams found it easy to use, with fast point-in-time recovery during migrations and flexible scheduling. On Kubernetes, the [[CloudNativePG]] operator covers similar ground with its own backup support. Barman isn't in the 2026 Radars.

## Level 1 — How PostgreSQL recovery works (~30 min)

Explain base backups, WAL archiving and point-in-time recovery, the mechanisms Barman manages.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/barman) (~1 min) — backup methods, the catalog, and point-in-time recovery.
- [ ] **~25 min** · Read: [Continuous Archiving and Point-in-Time Recovery (PITR)](https://www.postgresql.org/docs/current/continuous-archiving.html) (PostgreSQL docs, ~8 min for the introduction and first section) — the concepts underneath: a base backup plus the archived WAL lets you replay the database to any moment. Read the introduction and the section on setting up WAL archiving, and skip the rest.

## Level 2 — Back up and restore (~50 min)

Take a backup with Barman, and restore to a point in time.

- [ ] **~10 min** · Skim: [Concepts](https://docs.pgbarman.org/release/3.15.0/user_guide/concepts.html) (Barman docs) — the backup methods (rsync or `pg_basebackup`), WAL archiving and streaming, and the catalog.
- [ ] **~40 min** · **Do:** Follow the [Quick start](https://docs.pgbarman.org/release/3.15.0/user_guide/quickstart.html) (Barman docs) with a throwaway PostgreSQL server, for example two Docker containers on one network. Take a backup, insert some rows, note the time, then delete a table by mistake. Restore to just before the deletion, using the [recovery guide](https://docs.pgbarman.org/release/3.15.0/user_guide/recovery.html). Done when the table is back, and you know how long the restore took.

## Wrap-up

This plan covers it for a generalist. Before relying on any backup tool, schedule regular restore tests: a backup you haven't restored isn't proven.

## Review the blip

- [ ] **~5 min** · Re-read [Barman](https://www.thoughtworks.com/radar/tools/barman) now that you know the topic.

## Related blips

- **[[CloudNativePG]]**: a Kubernetes operator for PostgreSQL with its own backup and recovery features.
