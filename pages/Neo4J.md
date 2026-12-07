- **Blip:** [Neo4J](https://www.thoughtworks.com/radar/platforms/neo4j)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2010 to January 2014 (five editions)
- **Quadrant:** Platforms
- **Ring:** Adopt
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you've studied [[Non-relational databases]], which introduces graph databases among the other kinds of NoSQL.

---

## Current state (late 2026)

Neo4j started in the 2000s as an embedded Java database for graphs: nodes connected by named relationships, queried by following the connections instead of joining tables. The Radar tracked it from 2010, and moved it to Adopt in 2012. It's still the best-known graph database, and its query language, Cypher, shaped GQL, the first new ISO database query language since SQL, published in 2024. Competitors include cloud services like Amazon Neptune, and relational databases that added graph queries. Graph databases got new attention with AI: knowledge graphs can feed facts to language models, in an approach called GraphRAG.

## Level 1 — Thinking in graphs (~15 min)

What a graph database is, and what its queries look like.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/neo4j) (~2 min) — read the January 2014 and August 2010 versions. Note the kind of domain that the blip says graphs fit.
- [ ] **~10 min** · Skim: [What is Cypher?](https://neo4j.com/docs/getting-started/cypher/) (Neo4j docs) — how Cypher draws patterns of nodes and relationships with ASCII art, like `(:Person)-[:ACTED_IN]->(:Movie)`. You'll write real queries in the next level.

## Level 2 — Querying a graph (~1 hour)

Write Cypher queries against a real dataset.

- [ ] **~1 hour** · **Do:** Take the first module, "Reading Data from Neo4j", of [Cypher Fundamentals](https://graphacademy.neo4j.com/courses/cypher-fundamentals/) (Neo4j GraphAcademy, free, 7 lessons), with its hands-on exercises on a movies dataset. You need a free account. Done when you can write a query for "actors who worked with someone who worked with Tom Hanks", and you can say how many joins it would take in SQL.

## If you have extra time

- [ ] **~1 hour** · **Do:** Take the second module of the same course, "Writing Data to Neo4j", to learn how to create and update nodes and relationships.

## Wrap-up

This plan covers the essentials. GraphAcademy has free follow-up courses on graph data modeling, the next step if you want to design your own graphs.

## Review the blip

- [ ] **~5 min** · Re-read [Neo4J](https://www.thoughtworks.com/radar/platforms/neo4j) now that you know the topic.

## Related blips

- **[[NoSQL]]**: the broader blip that names Neo4J among the technologies powering NoSQL.
- **[[MongoDB]]**: the document database that tracked Neo4J on the Radar, through the same rings.
- **[[Polyglot Persistence]]**: using a graph database next to other stores, for the data that's naturally a graph.
