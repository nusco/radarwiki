- **Blip:** [Data Mesh Manager](https://www.thoughtworks.com/radar/tools/data-mesh-manager)
- **Time:** ~35 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[Data product thinking]] and [[Open Data Contract Standard (ODCS)]].

---

## Current state (late 2026)

Data Mesh Manager is a commercial platform, built by people who worked for years as data consultants at the German consultancy INNOQ, for the metadata side of a data mesh: a catalog of data products, the data contracts between them, and federated governance with quality rules. Its makers also created the open-source [[Data Contract CLI]], so the platform is built around contracts rather than retrofitted to them. Since the blip, it has been renamed [Entropy Data](https://www.entropy-data.com/), and repositioned as a data marketplace "for people and AI agents", with an MCP server that lets agents discover and query data products under their contracts.

## Level 1 — What it is (~15 min)

Know what a data mesh platform tracks, and how it uses contracts.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/data-mesh-manager) (~1 min) — the metadata layer of a data mesh, data contracts, the catalog, and federated governance.
- [ ] **~10 min** · Skim: [Entropy Data](https://www.entropy-data.com/) (Entropy Data's site) — what the renamed product offers today, including its focus on AI agents.

## Level 2 — List a data product (~15 min)

Decide what a consumer needs to know before using a data product.

- [ ] **~15 min** · **Do:** For one data product you designed in [[Data product thinking]], write the entry you'd want in a data marketplace: owner, purpose, output ports, contract, quality guarantees and how to get access. Then list who would keep each part up to date. Done when the entry would let a consumer decide whether to use the product without asking anyone, and you know which parts a tool like this would automate.

## Wrap-up

This plan covers it. Checking data against its contract in a pipeline is covered in [[Data Contract CLI]].

## Review the blip

- [ ] **~5 min** · Re-read [Data Mesh Manager](https://www.thoughtworks.com/radar/tools/data-mesh-manager) now that you know the topic.

## Related blips

- **[[Data mesh]]**: the architecture whose metadata layer Data Mesh Manager provides.
