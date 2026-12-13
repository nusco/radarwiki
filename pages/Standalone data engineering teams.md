- **Blip:** [Standalone data engineering teams](https://www.thoughtworks.com/radar/techniques/standalone-data-engineering-teams)
- **Time:** ~1 hour
- **Radar edition:** November 2025
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what a data pipeline is.

---

## Current state (late 2026)

Many organizations still run a central data engineering team that builds and owns pipelines and data products for the whole business, far from the people who understand the data. The Radar has seen this pattern fail before, with separate DevOps, testing and deployment teams: it creates silos, queues and products nobody uses. In November 2025 it put standalone data engineering teams on Hold (currently Caution), recommending the data mesh split instead: a platform team runs the shared infrastructure, and the business domains own their data products. The pressure for domain-rich, AI-ready data makes the case stronger. It isn't in the 2026 Radars.

## Level 1 — What it is (~5 min)

Know the anti-pattern, and why it keeps coming back.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/standalone-data-engineering-teams) (~1 min) — the comparison with other siloed teams, and the alternative.

## Level 2 — The alternative (~30 min)

Explain why data products should be owned by the domains that understand them.

- [ ] **~30 min** · Read: [Data Mesh Principles and Logical Architecture](https://martinfowler.com/articles/data-mesh-principles.html) (Zhamak Dehghani, martinfowler.com, Dec 2020, ~20 min in full, ~10 min for these sections) — the article that defined data mesh. Read "The great divide of data" and "Domain Ownership": why centralized data teams become a bottleneck, and what moves to the domains. Skim the other principles.

## Level 3 — Look at your organization (~25 min)

Check whether your organization has a standalone data team, and what would change.

- [ ] **~25 min** · **Do:** For an organization you know, list who builds and owns its main data pipelines and reports, and who understands the data they contain. Note where those are different teams, and pick one dataset where that causes delays or mistakes. Write down what would move to the business team, and what would stay with a platform team. Done when you can say whether the change would be worth the disruption.

## Wrap-up

This plan covers it. The building blocks of the alternative have their own plans: [[Data mesh]] and [[Data product thinking]].

## Review the blip

- [ ] **~5 min** · Re-read [Standalone data engineering teams](https://www.thoughtworks.com/radar/techniques/standalone-data-engineering-teams) now that you know the topic.

## Related blips

- **[[Data product thinking]]**: the approach where domain teams build and own their data products.
- **[[Testing as a separate organization]]**: an earlier siloed pattern the blip compares this to.
- **[[Separate DevOps team]]**: another siloed pattern the Radar warned against.
- **[[Separate code and pipeline ownership]]**: a third example of the same mistake, separating ownership from the people who build.
