- **Blip:** [Delta Sharing](https://www.thoughtworks.com/radar/platforms/delta-sharing)
- **Time:** ~55 minutes
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what Delta Lake or another open table format is.

---

## Current state (late 2026)

Sharing data with partners usually meant exporting files, copying them to the partner's cloud, and keeping the copies in sync. Delta Sharing, an open protocol that Databricks announced in 2021 under the Linux Foundation's Delta Lake project, lets a provider share live tables instead: the recipient asks a sharing server over a simple REST API, gets short-lived signed URLs, and reads the data files directly from the provider's storage with pandas, Spark, Power BI or other clients, on any cloud. The November 2025 Radar put it in Trial, after an e-commerce company replaced a patchwork of partner data feeds with it. The main risk to watch is cloud egress costs. It isn't in the 2026 Radars.

## Level 1 — What it is (~20 min)

Explain how sharing works without copying the data.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/delta-sharing) (~1 min) — live sharing across clouds, the REST API with pre-signed URLs, and the egress warning.
- [ ] **~15 min** · Read: [Introducing Delta Sharing](https://www.databricks.com/blog/2021/05/26/introducing-delta-sharing-an-open-protocol-for-secure-data-sharing.html) (Databricks, May 2021, ~6 min) — the announcement: the problems with existing ways of sharing data, and how the protocol works. It's from the vendor that created it, so read it for the design.

## Level 2 — Read shared data (~35 min)

Connect to a share, and look at what moves over the network.

- [ ] **~35 min** · **Do:** Following the Quick Start in the [Delta Sharing README](https://github.com/delta-io/delta-sharing), install the Python connector, use a profile file to list the tables in a share, and load one into pandas. If you don't have a share from a data provider, start the reference server from the same README on your machine and share a small table to yourself. Done when you can say where the data was read from, and who would pay for that transfer.

## Wrap-up

This plan covers it for a generalist. Before you share large tables across clouds, estimate the egress costs, as the blip warns.

## Review the blip

- [ ] **~5 min** · Re-read [Delta Sharing](https://www.thoughtworks.com/radar/platforms/delta-sharing) now that you know the topic.

## Related blips

- **[[Delta Lake]]**: the open table format whose tables Delta Sharing was first designed to share.
