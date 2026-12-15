- **Blip:** [kubenetmon](https://www.thoughtworks.com/radar/tools/kubenetmon)
- **Time:** ~50 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know the basics of Kubernetes, and that you've seen a cloud bill.

---

## Current state (late 2026)

Cloud providers charge for data transferred between availability zones, between regions and out to the internet, and in a Kubernetes cluster it's hard to tell which workload causes those charges. ClickHouse built kubenetmon for its own cloud service, and open-sourced it in January 2025. It reads the connections tracked by each node's Linux kernel, works out which pods and zones are at either end, and stores the records in ClickHouse, so you can see which service sends how much traffic where, on AWS, GCP and Azure. It's a small, focused project with modest activity since its release. Broader tools, such as eBPF-based network observability in Cilium, or cost tools like OpenCost, cover parts of the same problem.

## Level 1 — What it is (~35 min)

Know why data transfer is hard to attribute in Kubernetes, and how kubenetmon does it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/kubenetmon) (~1 min) — opaque data transfer costs across zones, regions and clouds.
- [ ] **~30 min** · Read: [Open sourcing kubenetmon: how we monitor data transfer in ClickHouse Cloud](https://clickhouse.com/blog/kubenetmon-open-sourced) (Ilya Andreev, ClickHouse, Jan 2025, ~10 min for these sections) — the engineering story behind the tool. Read "The goals", skim "Options we considered" for the alternatives they rejected and why, and read "How do we collect connection data?" and "How do we attribute connections to endpoints?".

## Level 2 — Look at your own costs (~15 min)

Find out whether data transfer is a problem worth solving where you work.

- [ ] **~15 min** · **Do:** Open the cost report of a cloud account you have access to, and find the data transfer charges: between zones, between regions and to the internet. Note how big they are compared with the total bill, and whether you can tell which services cause them. Done when you can say whether a tool like kubenetmon would be worth installing there.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [kubenetmon](https://www.thoughtworks.com/radar/tools/kubenetmon) now that you know the topic.

## Related blips

- **[[ClickHouse]]**: the company that built kubenetmon, and the database where it stores its connection records.
