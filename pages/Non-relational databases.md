- **Blip:** [Non-relational databases](https://www.thoughtworks.com/radar/platforms/non-relational-databases)
- **Time:** ~2 hours
- **Radar edition:** January 2010
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you know relational databases and SQL. The blip is old, but the ideas behind NoSQL databases are still part of every system design, so the plan gets more time than most blips of its age.

---

## Current state (late 2026)

The blip came out just as "NoSQL" became a movement: Google's Bigtable and Amazon's Dynamo papers had inspired a wave of databases (MongoDB, Cassandra, Redis, CouchDB, Neo4j) that dropped the relational model to scale out or to fit data more naturally. The Radar later tracked many of them by name. The hype faded into a more balanced view: teams pick the right store for each job ("polyglot persistence"), relational databases absorbed many NoSQL features (PostgreSQL stores and indexes JSON), and distributed SQL databases now scale out while keeping SQL. The latest kind of non-relational store is the vector database, used for AI search.

## Level 1 — What it is (~5 min)

Databases that aren't built on tables and SQL.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/non-relational-databases) (~2 min) — the same text covers RDFa and the semantic web. Note the prediction that widespread adoption would take years.

## Level 2 — The NoSQL landscape (~2 hours)

The kinds of non-relational databases, and what you give up for them.

- [ ] **~2 hours** · Watch: [Introduction to NoSQL](https://www.youtube.com/watch?v=qI_g07C_Q5I) (Martin Fowler, GOTO Aarhus 2012, 55 min) — the clearest overview: why NoSQL appeared, the four data models (key-value, document, column-family and graph), aggregates, the trade-offs on consistency, and when to choose what. Take notes on which model fits a system you work on.

## If you have extra time

- [ ] **~30 min** · Skim: [Introductory Infodeck to NoSQL Databases](https://www.martinfowler.com/articles/nosql-intro) (Martin Fowler and Pramod Sadalage, Feb 2012, PDF) — a short deck on the same ideas, written for technical managers. Use it to review your notes.

## Wrap-up

This plan covers the ideas. Most of the databases the blip hints at have their own blips, such as [[MongoDB]] and [[Neo4J]], and mixing them in one system is covered in [[Polyglot Persistence]].

**Left out from the blip:** the semantic web, RDF and SPARQL, which share the blip's text. They're covered in [[RDFa]].

## Review the blip

- [ ] **~5 min** · Re-read [Non-relational databases](https://www.thoughtworks.com/radar/platforms/non-relational-databases) now that you know the topic.

## Related blips

- **[[NoSQL]]**: the later blip that tracked the same family of databases under its popular name.
- **[[Polyglot Persistence]]**: using different kinds of databases in the same system, each where it fits best.
- **[[Neo4J]]**: the graph database that the blip mentions by name.
