- **Blip:** [NoSQL](https://www.thoughtworks.com/radar/tools/nosql)
- **Time:** ~1.5 hours
- **Radar edition:** April 2010 to July 2011 (four editions)
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-07
- **Status:** #undone

This plan builds on [[Non-relational databases]], which covers the kinds of NoSQL databases and when to use each. Here, you go one level deeper, into the trade-off that shaped most of them: consistency.

---

## Current state (late 2026)

"NoSQL" started as the name of a 2009 meetup, and became the name of a movement: databases that dropped SQL and the relational model to scale across many machines. Many of them, like Amazon's Dynamo and the Cassandra database it inspired, chose "eventual consistency": replicas can disagree for a while, in exchange for staying available. The CAP theorem became the usual way to explain that choice. Since then, the term has faded, and the debate has matured. Relational databases added JSON and better scaling, NoSQL databases added transactions and SQL-like queries, and distributed SQL databases, like Google Spanner and CockroachDB, offer strong consistency at scale. Developers still need to understand the trade-offs, because every distributed database makes them.

## Level 1 — A movement, not a technology (~5 min)

What the Radar meant by "NoSQL".

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/nosql) (~2 min) — read the January 2011 version, which explains why NoSQL is hard to define, and the July 2011 version.

## Level 2 — Consistency, revisited (~1.5 hours)

Understand what "eventually consistent" means, and why the CAP theorem is a poor guide.

- [ ] **~40 min** · Read: [Eventually Consistent - Revisited](https://www.allthingsdistributed.com/2008/12/eventually_consistent.html) (Werner Vogels, Dec 2008, ~14 min) — Amazon's CTO explains the consistency models that NoSQL databases offer, from strong to eventual, and the variants in between, such as read-your-writes. Note which model you'd want for a shopping cart, and which for a bank balance.
- [ ] **~45 min** · Read: [Please stop calling databases CP or AP](https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html) (Martin Kleppmann, May 2015, ~15 min) — the author of *Designing Data-Intensive Applications* explains why the CAP theorem's labels mislead, and what to ask about a database instead. Compare his vocabulary with Vogels'.

## Wrap-up

This plan covers the ideas. If you want to go deeper, *Designing Data-Intensive Applications*, by Martin Kleppmann, is the standard book on the subject. Two NoSQL databases have their own plans: [[MongoDB]] and [[Neo4J]].

## Review the blip

- [ ] **~5 min** · Re-read [NoSQL](https://www.thoughtworks.com/radar/tools/nosql) now that you know the topic.

## Related blips

- **[[Non-relational databases]]**: the earlier blip on the same family of databases.
- **[[MongoDB]]**: one of the technologies that the July 2011 version names as powering NoSQL.
- **[[Polyglot Persistence]]**: using several kinds of databases in one system, which NoSQL made common.
