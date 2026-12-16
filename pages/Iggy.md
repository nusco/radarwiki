- **Blip:** [Iggy](https://www.thoughtworks.com/radar/platforms/iggy)
- **Time:** ~55 minutes
- **Radar edition:** October 2024
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know the basics of [[Apache Kafka]]: topics, partitions and consumer groups. The exercise needs Docker.

---

## Current state (late 2026)

Iggy is an open-source, persistent message streaming platform written in Rust, with the same model as Kafka (streams, topics, partitions and consumer groups) in a single, lightweight binary that aims for high throughput and low, predictable latency. It started in 2023 as a side project, joined the Apache Software Foundation's incubator in February 2025, and became a top-level Apache project in 2026. Since the blip it has added clustering, based on the Viewstamped Replication consensus protocol, connectors, and a gateway that speaks Kafka's protocol, so existing Kafka clients can use it. It's still young, and Kafka, along with Kafka-compatible engines like Redpanda, remains the safe choice for production.

## Level 1 — What it is (~20 min)

Know how Iggy works, and how it compares with Kafka.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/iggy) (~1 min) — the features, the throughput of a single server, and the plans for clustering.
- [ ] **~15 min** · Read: [Introduction: Architecture](https://iggy.apache.org/docs/introduction/architecture/) (Apache Iggy docs, ~6 min for the first sections) — streams, topics, partitions and segments, and how messages are stored.

## Level 2 — Stream some messages (~30 min)

Run Iggy, and produce and consume messages.

- [ ] **~30 min** · **Do:** Follow [Introduction: Quickstart](https://iggy.apache.org/docs/introduction/quickstart/) (Apache Iggy docs) to run the server in Docker and use the CLI to create a stream and a topic, send messages and poll them. Then write a tiny producer and consumer with one of its SDKs, and run them together. Done when your consumer receives every message, and you can say what you'd miss from Kafka's ecosystem if you used Iggy instead.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Iggy](https://www.thoughtworks.com/radar/platforms/iggy) now that you know the topic.

## Related blips

- **[[Apache Kafka]]**: the established streaming platform that Iggy could become an alternative to.
