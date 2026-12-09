- **Blip:** [Apache camel](https://www.thoughtworks.com/radar/tools/apache-camel)
- **Time:** ~35 minutes
- **Radar edition:** August 2010 and January 2011
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-09
- **Status:** #undone

Camel is still maintained, but it's a niche tool for Java integration work, so this plan is short. It builds on [[Message buses without smarts]], which introduces the *Enterprise Integration Patterns* that Camel implements.

---

## Current state (late 2026)

Apache Camel (2007) is a Java library for integrating systems. You write routes, like "take files from this folder, transform them and send them to that queue", in a small fluent language, and Camel provides connectors for hundreds of protocols and formats. Its building blocks are the patterns from Gregor Hohpe and Bobby Woolf's book *Enterprise Integration Patterns* (2003). The Radar liked it as a light library at the edges of a system, instead of a heavy central ESB. Camel is still an active Apache project, now at version 4, and runs inside Spring Boot or Quarkus applications. Red Hat builds commercial products on it. Much integration work has moved to cloud services, such as event buses and workflow engines, and to integration platforms, but Camel remains a common choice when a Java team needs to talk to many different systems.

## Level 1 — Integration as a library (~35 min)

What Camel does, and how its routes look.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/apache-camel) (~1 min) — note why the Radar calls Camel an effective anti-corruption layer.
- [ ] **~5 min** · Read: [What is Camel?](https://camel.apache.org/manual/faq/what-is-camel.html) (Apache Camel docs, ~1 min) — the one-paragraph definition: routing and mediation rules based on the integration patterns.
- [ ] **~25 min** · Read: [Open Source Integration With Apache Camel](https://dzone.com/articles/open-source-integration-apache) (Jonathan Anstey, DZone, ~8 min up to the Fuse IDE part) — one of Camel's developers solves a small integration problem, with routes in Camel's Java language. Stop when the article moves on to the Fuse IDE, an old commercial tool.

## Wrap-up

This plan covers it. The heavyweight alternative that Camel was meant to avoid is in [[ESB]].

## Review the blip

- [ ] **~5 min** · Re-read [Apache camel](https://www.thoughtworks.com/radar/tools/apache-camel) now that you know the topic.

## Related blips

- **[[Message buses without smarts]]**: the blip says Camel works together with simple message buses, keeping the integration logic at the edges.
- **[[ESB]]**: the central integration product that the Radar put on Hold, which libraries like Camel replaced.
