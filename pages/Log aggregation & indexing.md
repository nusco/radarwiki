- **Blip:** [Log aggregation & indexing](https://www.thoughtworks.com/radar/tools/log-aggregation-indexing)
- **Time:** ~25 minutes
- **Radar edition:** March 2012
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

The blip has no text of its own, so this is a quick plan.

---

## Current state (late 2026)

Once an application runs on many servers, reading log files on each machine stops working. Log aggregation collects all logs in one place, and indexing makes them searchable. In 2012, the options were the commercial Splunk, which the Radar had covered, and new open-source tools like Logstash, Graylog2 and Fluentd. Logstash joined Elasticsearch and Kibana in the "ELK stack", which became the standard open-source setup. Today, cloud providers and observability services, such as Datadog and Grafana's Loki, offer log aggregation as a service, and OpenTelemetry provides a standard way to collect logs along with metrics and traces. The main challenge is now cost: storing and indexing every log line from every service is expensive.

## Level 1 — All the logs in one place (~25 min)

The parts of a log aggregation system, and what each one does.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/log-aggregation-indexing) (~1 min) — it only says that the tool was included for visibility.
- [ ] **~20 min** · Read: [Centralized Logging Architecture](http://jasonwilder.com/blog/2013/07/16/centralized-logging-architecture/) (Jason Wilder, Jul 2013, ~5 min) — the four parts of any such system: collection, transport, storage and analysis, with the tools of the time for each. Map each part to the tools that a system you know uses today.

## Wrap-up

This plan covers it. The commercial tool of the time is covered in [[Splunk]], and the open-source ones in [[Logstash & Graylog2]].

## Review the blip

- [ ] **~5 min** · Re-read [Log aggregation & indexing](https://www.thoughtworks.com/radar/tools/log-aggregation-indexing) now that you know the topic.

## Related blips

- **[[Splunk]]**: the commercial log search tool that the Radar covered a year earlier.
- **[[Logstash & Graylog2]]**: the open-source log aggregation tools that the Radar covered later.
- **[[Logs as data]]**: a later blip on treating log entries as structured data, which makes indexing more useful.
