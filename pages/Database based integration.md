- **Blip:** [Database based integration](https://www.thoughtworks.com/radar/techniques/database-based-integration)
- **Time:** ~45 minutes
- **Radar edition:** August 2010 to October 2012 (five editions)
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-09
- **Status:** #undone

This plan assumes that you know what a relational database is, and roughly how applications talk to each other.

---

## Current state (late 2026)

The easiest way to make two applications share data is to let them read and write the same database. For decades, that was the standard way to integrate enterprise systems, and the Radar kept it on Hold (currently Caution) for years, because it ties the applications together: nobody can change a table without checking every application that uses it. The industry's answer became the rule that microservices made famous: each service owns its data, and others reach it only through its API or its events. Patterns like the transactional outbox and change data capture, with tools like Debezium, help publish a database's changes without sharing the database itself. Shared databases are still common in older systems, and newer data tools bring back the same temptation, for example when several teams read the same tables in a data warehouse.

## Level 1 — One database, many owners (~20 min)

What database integration is, and why it couples applications.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/database-based-integration) (~1 min) — note the kinds of coupling it lists, beyond the schema.
- [ ] **~15 min** · Read: [Integration Database](https://martinfowler.com/bliki/IntegrationDatabase.html) and [Application Database](https://martinfowler.com/bliki/ApplicationDatabase.html) (Martin Fowler, 2004, ~1 min each) — the two names for the alternatives, and why Fowler prefers application databases integrated through services.

## Level 2 — Each service owns its data (~25 min)

The modern form of the rule, and its costs.

- [ ] **~15 min** · Read: [Pattern: Database per service](https://microservices.io/patterns/data/database-per-service.html) (Chris Richardson, microservices.io, ~5 min) — the rule as a pattern, with the problems it creates, like queries and transactions that span services, and the patterns that solve them.
- [ ] **~10 min** · **Do:** Pick a system you know that has several applications or services. List the tables or collections that more than one of them reads or writes. Done when you've picked the one most likely to cause trouble, and decided which application should own it.

## Wrap-up

This plan covers it. The integration approach that the Radar recommended instead, at the time, is in [[Web as platform]].

## Review the blip

- [ ] **~5 min** · Re-read [Database based integration](https://www.thoughtworks.com/radar/techniques/database-based-integration) now that you know the topic.

## Related blips

- **[[Web as platform]]**: the Radar's preferred way to integrate applications in the same editions.
- **[[ESB]]**: another integration approach that the Radar kept on Hold, for putting logic in a central component.
- **[[Microservices]]**: the architecture that made "each service owns its data" a common rule.
