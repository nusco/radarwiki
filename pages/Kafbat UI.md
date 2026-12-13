- **Blip:** [Kafbat UI](https://www.thoughtworks.com/radar/tools/kafbat-ui)
- **Time:** ~50 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know [[Apache Kafka]]: topics, partitions, consumer groups.

---

## Current state (late 2026)

Kafbat UI carries on *UI for Apache Kafka*, an open-source tool originally backed by the company Provectus. The Kafbat team includes key contributors from the original project. The April 2026 Radar put it straight into Adopt, for a specific reason: its pluggable serializers and deserializers (SerDes) let teams read messages that are encrypted or in custom formats, instead of writing one-off debug scripts. It's one of several Kafka web UIs, free and actively maintained. It isn't in the November 2026 Radar.

## Level 1 — What it is (~10 min)

Know what Kafbat UI does, and why the Radar recommends it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/kafbat-ui) (~1 min) — debugging hard-to-read payloads with built-in and pluggable SerDes.
- [ ] **~5 min** · Skim: [Kafbat UI](https://github.com/kafbat/kafka-ui) (README) — the features: browsing topics and messages, consumer groups, schema registry and Kafka Connect, and the quick start with Docker.

## Level 2 — Try it (~40 min)

Run Kafbat UI against a Kafka cluster, and read messages in a custom format.

- [ ] **~10 min** · Skim: [Serialization / SerDe](https://ui.docs.kafbat.io/configuration/serialization-serde) (Kafbat UI docs, ~2 min) — the built-in SerDes, and how to plug in your own to decode or decrypt messages.
- [ ] **~30 min** · **Do:** Start Kafka locally, or use a development cluster you have access to, and run Kafbat UI next to it with Docker, following the README's quick start. Produce a few messages in a format the UI can't read out of the box, like Protobuf or Base64-encoded JSON. Then configure a SerDe that makes them readable, and browse the topic. Done when you can read the messages in the UI, and you've compared that with how you'd debug them without it.

## Wrap-up

This plan covers it. Before you deploy it for a team, check its authentication and role-based access control, since it can read and change everything in a cluster.

## Review the blip

- [ ] **~5 min** · Re-read [Kafbat UI](https://www.thoughtworks.com/radar/tools/kafbat-ui) now that you know the topic.

## Related blips

- **[[Apache Kafka]]**: the event streaming platform that Kafbat UI monitors and manages.
