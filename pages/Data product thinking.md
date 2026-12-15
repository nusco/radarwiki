- **Blip:** [Data product thinking](https://www.thoughtworks.com/radar/techniques/data-product-thinking)
- **Time:** ~1.5 hours
- **Radar edition:** September 2023 and April 2025
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what a data pipeline and a data warehouse are.

---

## Current state (late 2026)

"Data as a product" comes from Zhamak Dehghani's data mesh (2019), but the Radar separated the two: in April 2025 it moved data product thinking to Adopt as default advice for managing data, whether or not an organization adopts a mesh or a lakehouse. The idea has become mainstream vocabulary, and data catalogs and data platforms now sell "data products" as a feature. The push for AI-ready data has made it more relevant: an AI system needs data that is discoverable, documented and trustworthy, which is what a data product promises. It isn't in the later Radars, which reads as "settled" rather than "abandoned".

## Level 1 — What it is (~25 min)

Know what makes data a product, and who it's for.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/data-product-thinking) (~2 min) — read both versions. The April 2025 one adds consumer-centricity, metadata and AI-ready data.
- [ ] **~20 min** · Read: [Shifting mindsets: why you should treat data as a product](https://www.thoughtworks.com/insights/e-books/modern-data-engineering-playbook/data-as-a-product) (Keith Schulze and Kunal Tiwary, Thoughtworks, ~7 min) — the chapter of the Modern Data Engineering Playbook that the blip links. Note the qualities of a data product (discoverable, addressable, self-describing, trustworthy, secure) and the role of the data product owner.

## Level 2 — Design data products (~1 hour 5 min)

Identify the data products a use case needs, working backward from it.

- [ ] **~45 min** · Read: [Designing data products](https://martinfowler.com/articles/designing-data-products.html) (Kiran Prakash, martinfowler.com, Dec 2024, ~15 min) — the article the blip links for "working backward from use cases". It walks one example from a use case to data products, then generalizes them with more use cases, assigns owners and defines SLOs. Pay attention to "What they are not": dashboards and reports aren't data products.
- [ ] **~20 min** · **Do:** Pick a report or ML model in an organization you know. Following the article's steps, write down the data products it needs, the domain that should own each one, and one or two SLOs for each (for example, freshness and completeness). Done when you could hand the list to a team and they'd know what to build.

## If you have extra time

- [ ] **~1 hour** · Read: [How to Move Beyond a Monolithic Data Lake to a Distributed Data Mesh](https://martinfowler.com/articles/data-monolith-to-mesh.html) (Zhamak Dehghani, martinfowler.com, May 2019, ~30 min) — the article where "data as a product" was born, as one of the principles of data mesh. Read it for the origin of the idea, and for why it pairs with domain ownership.

## Wrap-up

This plan covers it for a generalist. The architectures that the blip mentions have their own plans: [[Data mesh]] and [[Lakehouse architecture]].

The blip names data catalogs (DataHub, Collibra, Atlan and Informatica) as the tools for metadata and discoverability. I left out the catalogs themselves: two of them have their own plans, linked below.

## Review the blip

- [ ] **~5 min** · Re-read [Data product thinking](https://www.thoughtworks.com/radar/techniques/data-product-thinking) now that you know the topic.

## Related blips

- **[[Data mesh]]**: the architecture where data product thinking started, though the blip recommends it with or without a mesh.
- **[[Lakehouse architecture]]**: another architecture where data product thinking applies.
- **[[DataHub]]**: a data catalog for managing data products' business and technical metadata.
- **[[Collibra]]**: another data catalog for making data products discoverable.
