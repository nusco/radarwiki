- **Blip:** [Polyglot Persistence](https://www.thoughtworks.com/radar/techniques/polyglot-persistence)
- **Time:** ~45 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[Non-relational databases]], which covers the main kinds of NoSQL databases.

---

## Current state (late 2026)

Martin Fowler popularized polyglot persistence in 2011, a term that echoes Neal Ford's "polyglot programming": instead of putting all data in one relational database, use the store that fits each kind of data, such as a key-value store for sessions or a graph database for relationships. Microservices made the idea common, since each service can choose its own database. Its costs became clear too: each new database is one more thing to operate, back up, secure and keep consistent with the others. The pendulum swung partly back. PostgreSQL absorbed many NoSQL features, such as JSON documents, full-text search and vector search with pgvector, so many teams now start with one versatile database, and add a specialized one only when it earns its place.

## Level 1 — The right store for each job (~45 min)

The idea, and how to decide when it's worth the cost.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/polyglot-persistence) (~1 min) — the October 2012 version, with its example questions about sessions and relationships.
- [ ] **~15 min** · Read: [Polyglot Persistence](https://www.martinfowler.com/bliki/PolyglotPersistence.html) (Martin Fowler, Nov 2011, ~4 min) — the post that popularized the idea, with a diagram of an application that uses several kinds of stores. Note the costs he expects, and which projects he thinks should consider it at all.
- [ ] **~25 min** · **Do:** For a system you know, list the kinds of data it stores, such as user accounts, sessions, product catalog, logs and search indexes, and where each one lives. Done when you've marked one kind of data that would be better served by a different store, or decided that one database is enough, and why.

## Wrap-up

This plan covers it. The kinds of NoSQL databases are covered in [[Non-relational databases]] and [[NoSQL]], and the same idea applied to languages is in [[Polyglot programming]].

## Review the blip

- [ ] **~5 min** · Re-read [Polyglot Persistence](https://www.thoughtworks.com/radar/techniques/polyglot-persistence) now that you know the topic.

## Related blips

- **[[Polyglot programming]]**: the idea of mixing languages, from which polyglot persistence takes its name.
- **[[Riak]]**: one of the NoSQL databases that the blip names as an option.
- **[[Neo4J]]**: the graph database that the blip suggests for relationships between customers and products.
- **[[MongoDB]]**: the document database that the blip names first.
