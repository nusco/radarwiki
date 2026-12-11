- **Blip:** [Datomic](https://www.thoughtworks.com/radar/platforms/datomic)
- **Time:** ~35 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-11
- **Status:** #undone

This plan builds on [[Clojure]]: you don't need the language, but Datomic comes from the same ideas about immutable values.

---

## Current state (late 2026)

Datomic (2012) was designed by Rich Hickey, the creator of Clojure. It treats a database as a growing set of immutable facts: nothing is ever overwritten, so you can query the database as it was at any moment in the past. It also separates reads from writes, so applications query a local copy of the data, and it uses Datalog, a logic-based query language, instead of SQL. Datomic stayed a niche product, used mostly by Clojure teams. Its biggest user, the Brazilian bank Nubank, bought the company behind it in 2020, and made Datomic free in 2023. Its ideas spread further than the product: immutable, time-aware data is central to event sourcing, to XTDB, and to the "bitemporal" features of some newer databases.

## Level 1 — A database of facts (~35 min)

How Datomic models data, and why it makes migrations and history easier.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/datomic) (~1 min) — the May 2013 version.
- [ ] **~25 min** · Read: [Datomic Data Model](https://docs.datomic.com/whatis/data-model.html) (Datomic docs, ~7 min) — datoms, the universal schema, and the time model. Note how a change becomes a new fact instead of an update.
- [ ] **~5 min** · Read: [Datomic is Free](https://blog.datomic.com/2023/04/datomic-is-free.html) (Datomic blog, Apr 2023, ~2 min) — the announcement that ended Datomic's licensing fees.

## If you have extra time

- [ ] **~3 hours** · Watch: [Deconstructing the Database](https://www.youtube.com/watch?v=Cym4TZwTCNU) (Rich Hickey, JaxConf, 2012, 66 min) — the designer's own argument for taking the database apart into separate services and treating it as a value. It's the best explanation of why Datomic is built the way it is, but long.

## Wrap-up

This plan covers it. Recording every change as a fact is also the idea behind [[Event Sourcing]].

## Review the blip

- [ ] **~5 min** · Re-read [Datomic](https://www.thoughtworks.com/radar/platforms/datomic) now that you know the topic.

## Related blips

- **[[Clojure]]**: the language Datomic was built with, by the same designer.
- **[[Event Sourcing]]**: another approach that keeps every change instead of overwriting data.
- **[[XTDB]]**: a later open-source database with immutable, time-aware data, inspired by Datomic.
