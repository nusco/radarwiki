- **Blip:** [Gremlin](https://www.thoughtworks.com/radar/languages-and-frameworks/gremlin)
- **Time:** ~45 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-11
- **Status:** #undone

This plan builds on [[Neo4J]], which covers graph databases and their best-known query language, Cypher.

---

## Current state (late 2026)

Gremlin (2009) is a language for walking a graph step by step: start at some vertices, follow edges, filter, and collect what you find. It came from the TinkerPop project, which set out to give graph databases a common interface, and it became an Apache project in 2016. Gremlin found a solid place: Amazon Neptune, Azure Cosmos DB, JanusGraph and other databases support it. Neo4j, the most popular graph database, went its own way with Cypher, a declarative language that describes patterns instead of steps. In 2024, ISO published GQL, a standard graph query language based mainly on Cypher, so the field is moving toward declarative queries, and Gremlin is most useful today when you work with a database that speaks it.

## Level 1 — Walking a graph (~45 min)

What a traversal looks like, and how it differs from a pattern query.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/gremlin) (~1 min) — the October 2012 version.
- [ ] **~40 min** · **Do:** Follow "The First Five Minutes" and "The Next Fifteen Minutes" of the [Getting Started](https://tinkerpop.apache.org/docs/current/tutorials/getting-started/) tutorial (Apache TinkerPop docs, ~12 min for the part), which runs in the Gremlin Console on a small sample graph. You need Java installed. Done when you can write a traversal that finds the people that a given person knows, and say how you'd ask the same question in Cypher.

## Wrap-up

This plan covers it. If you need Gremlin for real work, [Practical Gremlin](https://kelvinlawrence.net/book/Gremlin-Graph-Guide.html) by Kelvin Lawrence is a free, thorough book.

## Review the blip

- [ ] **~5 min** · Re-read [Gremlin](https://www.thoughtworks.com/radar/languages-and-frameworks/gremlin) now that you know the topic.

## Related blips

- **[[Neo4J]]**: the graph database that the Radar recommended at the time, which once offered Gremlin through a plugin, but made Cypher its own language.
- **[[Polyglot Persistence]]**: graph databases are one of the options that a system can mix with others.
