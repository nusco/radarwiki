- **Blip:** [Aggregates as documents](https://www.thoughtworks.com/radar/techniques/aggregates-as-documents)
- **Time:** ~30 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-11
- **Status:** #undone

This plan assumes that you know what a document database is, as covered in [[MongoDB]].

---

## Current state (late 2026)

The blip connects two ideas: the aggregate, a pattern from Eric Evans' *Domain-Driven Design* (2003) for a cluster of objects that change together, and document databases, which store a whole cluster as one document. Martin Fowler and Pramod Sadalage made the same point in *NoSQL Distilled* (2012), where they grouped key-value, document and column-family stores as "aggregate-oriented" databases. The idea held up, and it's now the standard advice for modeling data in document stores. It also became central to microservices, where each service usually owns a few aggregates. The catch is the one the blip implies: aggregates fit well when you always load data the same way, and poorly when you need to slice it across aggregates, which is still where relational databases shine.

## Level 1 — One aggregate, one document (~30 min)

What an aggregate is, and why it maps well to a document.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/aggregates-as-documents) (~1 min) — the May 2013 version.
- [ ] **~5 min** · Read: [DDD_Aggregate](https://martinfowler.com/bliki/DDD_Aggregate.html) (Martin Fowler, Apr 2013, ~2 min) — the pattern in a few paragraphs, with an order and its line items as the example.
- [ ] **~10 min** · Read: [Aggregate Oriented Database](https://www.martinfowler.com/bliki/AggregateOrientedDatabase.html) (Martin Fowler, Jan 2012, ~3 min) — how aggregates group the different NoSQL data models, and when they're the wrong fit.
- [ ] **~10 min** · **Do:** Take an entity from a system you know that sits in several relational tables, such as an order or a user profile. Sketch it as a single JSON document. Done when you can name one query that gets easier with the document and one that gets harder.

## Wrap-up

This plan covers it. Choosing the right database for each kind of data is in [[Polyglot Persistence]].

## Review the blip

- [ ] **~5 min** · Re-read [Aggregates as documents](https://www.thoughtworks.com/radar/techniques/aggregates-as-documents) now that you know the topic.

## Related blips

- **[[MongoDB]]**: the document database that the blip names.
- **[[NoSQL]]**: the family of databases that Fowler groups as aggregate-oriented.
- **[[Polyglot Persistence]]**: aggregate-oriented stores are one option among the databases a system can mix.
