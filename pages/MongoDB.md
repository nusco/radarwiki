- **Blip:** [MongoDB](https://www.thoughtworks.com/radar/platforms/mongodb)
- **Time:** ~1 hour 40 minutes
- **Radar edition:** April 2010 to January 2014 (five editions)
- **Quadrant:** Platforms
- **Ring:** Adopt
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you've studied [[Non-relational databases]], which introduces document databases. It focuses on the decision that matters most with MongoDB: whether your data fits documents at all.

---

## Current state (late 2026)

MongoDB (2009) became the most popular document database, as the blip noted in 2014: easy to start with, with drivers for every language. Its early versions also earned it a bad reputation, with unsafe defaults for writes and stories of teams that picked it for data that didn't fit. The company behind it went public in 2017, and in 2018 it switched to its own license, the SSPL, which open-source organizations don't recognize as open source, to stop cloud providers from offering it as a service. The same year, MongoDB 4.0 added multi-document transactions, answering a long-standing criticism. Today, most of its business is Atlas, its managed cloud service, and it competes with relational databases like PostgreSQL, which can also store and query JSON documents.

## Level 1 — Documents (~20 min)

How MongoDB stores data, and the rule behind its data models.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/mongodb) (~2 min) — read the January 2014 and August 2010 versions. Note the warning about teams who chose MongoDB when a document database was not a good fit.
- [ ] **~15 min** · Read: [Data Modeling in MongoDB](https://www.mongodb.com/docs/manual/data-modeling/) (MongoDB docs, ~6 min) — the core principle, "data that's accessed together should be stored together", with short examples of embedding and referencing.

## Level 2 — When documents don't fit (~1 hour 20 min)

Learn to spot data that's really a graph of relationships, before you pick a document database.

- [ ] **~1 hour** · Read: [Why You Should Never Use MongoDB](https://web.archive.org/web/20250418031711/http://www.sarahmei.com/blog/2013/11/11/why-you-should-never-use-mongodb/) (Sarah Mei, Nov 2013, archived copy, ~20 min) — the most famous MongoDB post-mortem, from the Diaspora social network. Despite the title, it's about when documents fit: the TV show example works, and the social network doesn't. Skip the comments.
- [ ] **~20 min** · **Do:** Take an application you know, such as a blog with authors, posts, comments and tags. Draw its data as MongoDB documents, deciding for each relationship whether to embed or to reference. Done when you've found the queries that become hard with your design, and decided whether you'd still use MongoDB for it.

## Wrap-up

This plan covers the essentials. To use MongoDB for real, MongoDB University's free courses are the next step, a few hours for the basics.

## Review the blip

- [ ] **~5 min** · Re-read [MongoDB](https://www.thoughtworks.com/radar/platforms/mongodb) now that you know the topic.

## Related blips

- **[[NoSQL]]**: the broader blip that names MongoDB among the technologies powering NoSQL.
- **[[Neo4J]]**: the graph database that tracked MongoDB on the Radar, a better fit for highly connected data.
- **[[Polyglot Persistence]]**: picking the right store for each kind of data, documents included.
