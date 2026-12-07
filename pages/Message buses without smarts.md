- **Blip:** [Message buses without smarts](https://www.thoughtworks.com/radar/tools/message-buses-without-smarts)
- **Time:** ~1 hour
- **Radar edition:** April 2010 to March 2012 (five editions)
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you've studied [[ESB]], the alternative that this blip argues against. The exercise needs Python, Docker and a terminal.

---

## Current state (late 2026)

The blip recommended simple message buses that only deliver messages, leaving the integration logic in the systems at each end. This became the normal way to connect systems. Open-source brokers like RabbitMQ (2007) and Apache Kafka (2011), and cloud queues like Amazon SQS, are now standard parts of the toolbox, and microservices made "dumb pipes" a principle. The tools grew more powerful, though, and that power brings back the old temptation: Kafka Streams, routing rules and schema registries can turn a simple bus into a smart one again. The Radar warned about it in 2017, in its blip on recreating ESB antipatterns with Kafka.

## Level 1 — What a message bus is (~20 min)

The pattern behind the blip: systems that talk through messages, decoupled from each other.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/message-buses-without-smarts) (~2 min) — the March 2012 version. Note where it says integration problems should be solved.
- [ ] **~15 min** · Read: [Message Bus](https://www.enterpriseintegrationpatterns.com/patterns/messaging/MessageBus.html) (Gregor Hohpe and Bobby Woolf, *Enterprise Integration Patterns*, 2003, ~4 min) — the pattern, from the classic book on messaging. Note its three parts: a common infrastructure, a common data model and a common command set. Which of them should stay simple, if the bus is to have no smarts?

## Level 2 — A bus in practice (~40 min)

Send messages through a real broker, and keep the logic at the edges.

- [ ] **~40 min** · **Do:** Start RabbitMQ with the one-line Docker command on its [download page](https://www.rabbitmq.com/docs/download). Then follow [RabbitMQ tutorial - Publish/Subscribe](https://www.rabbitmq.com/tutorials/tutorial-three-python) (RabbitMQ docs, ~7 min), which sends log messages to several receivers, in Python. Once it works, add a third receiver that only keeps error messages. Do the filtering in the receiver's code, not in the broker. Done when you can say what you'd have to change, and who would have to change it, if the filtering were configured in the broker instead.

## Wrap-up

This plan covers it. The most widely used message broker today has its own blip, [[Apache Kafka]].

## Review the blip

- [ ] **~5 min** · Re-read [Message buses without smarts](https://www.thoughtworks.com/radar/tools/message-buses-without-smarts) now that you know the topic.

## Related blips

- **[[ESB]]**: the blip offers simple message buses as the alternative to vendor ESBs.
- **[[Apache Kafka]]**: the message platform that became the default bus for many organizations.
- **[[Recreating ESB antipatterns with Kafka]]**: a later warning about putting the smarts back into the bus.
