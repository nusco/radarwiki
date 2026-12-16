- **Blip:** [CAP](https://www.thoughtworks.com/radar/languages-and-frameworks/cap)
- **Time:** ~1 hour
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you've built services that publish events to a message broker such as RabbitMQ or Kafka. The exercise uses .NET.

---

## Current state (late 2026)

A classic bug in event-driven systems: a service saves a change to its database and then publishes an event, but crashes in between, so the event is lost, or publishes first and then fails to save. The transactional outbox pattern fixes this by writing the event to an "outbox" table in the same database transaction as the change, and publishing it from there afterwards. CAP is an open-source .NET library, from the dotnetcore community, that implements the outbox and its counterpart on the consumer side, with retries and a dashboard, for several databases and brokers. It's mature and steadily maintained. In other ecosystems, the same pattern is provided by libraries like Eventuate or by change data capture tools like Debezium.

## Level 1 — The pattern (~20 min)

Know the problem the outbox pattern solves, and how.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/cap) (~1 min) — publishing events atomically with database updates.
- [ ] **~15 min** · Read: [Pattern: Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html) (Chris Richardson, microservices.io, ~5 min) — the problem, the solution, and its consequences, such as messages that may be published more than once.

## Level 2 — Use it (~35 min)

Publish events atomically from a .NET service.

- [ ] **~35 min** · **Do:** Following the [CAP README](https://github.com/dotnetcore/CAP) (GitHub), set up CAP in a small ASP.NET Core app with a database and a broker in Docker, such as PostgreSQL and RabbitMQ. Publish an event in the same transaction as a database change, and consume it in a subscriber. Then make the transaction fail, and check that no event is published. Done when you can see the outbox table, and explain why consumers must handle the same message twice.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [CAP](https://www.thoughtworks.com/radar/languages-and-frameworks/cap) now that you know the topic.

## Related blips

- **[[Apache Kafka]]**: one of the brokers that CAP can publish events to.
- **[[Debezium]]**: a change data capture tool, another way to publish events reliably from database changes.
