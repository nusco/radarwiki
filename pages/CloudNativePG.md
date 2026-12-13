- **Blip:** [CloudNativePG](https://www.thoughtworks.com/radar/platforms/cloudnativepg)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know Kubernetes and PostgreSQL, and what an operator is, as covered in [[Kubernetes Operators]].

---

## Current state (late 2026)

Running a stateful database on Kubernetes was long considered risky: replication, failover and backups need knowledge of both Kubernetes and the database. Operators encode that knowledge, and CloudNativePG, an open-source operator started by EDB, one of the main PostgreSQL companies, is among the most popular for PostgreSQL. You declare a whole cluster as a single resource, and the operator runs a primary with standbys using PostgreSQL's native streaming replication, fails over automatically to the most up-to-date replica, and recreates failed instances. The November 2025 Radar put it in Assess, as a solid place to start for PostgreSQL on Kubernetes. Whether to run databases on Kubernetes at all, rather than a managed cloud service, is still a choice to make case by case. It isn't in the 2026 Radars.

## Level 1 — How it works (~25 min)

Explain how the operator keeps a PostgreSQL cluster available.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/cloudnativepg) (~1 min) — a cluster as one declarative resource, streaming replication, and automated failover.
- [ ] **~20 min** · Read: [Architecture](https://cloudnative-pg.io/docs/current/architecture/) (CloudNativePG docs, the first sections, ~6 min) — why it uses PostgreSQL's own replication instead of shared storage, and how reads and writes reach the right instance.

## Level 2 — Run a cluster (~40 min)

Create a cluster, and watch it heal.

- [ ] **~40 min** · **Do:** On a local cluster, like kind, follow the [Quickstart](https://cloudnative-pg.io/docs/current/quickstart/) (CloudNativePG docs) to install the operator and create a three-instance PostgreSQL cluster. Write some data, then delete the primary's pod and watch a standby get promoted and the old instance come back as a replica. Check that the data is still there. Done when you can explain what the operator did, in order.

## Wrap-up

This plan covers it for a generalist. Before using it in production, plan backups and recovery, which the docs cover in depth.

## Review the blip

- [ ] **~5 min** · Re-read [CloudNativePG](https://www.thoughtworks.com/radar/platforms/cloudnativepg) now that you know the topic.

## Related blips

- **[[Kubernetes Operators]]**: CloudNativePG is an operator, encoding PostgreSQL operations knowledge in Kubernetes.
