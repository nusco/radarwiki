- **Blip:** [Graphite](https://www.thoughtworks.com/radar/tools/graphite)
- **Time:** ~40 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan: Graphite's ideas live on, but most teams have moved to newer tools.

---

## Current state (late 2026)

Graphite was written by Chris Davis at the travel site Orbitz in 2006, and open-sourced in 2008. It does two things: it stores numbers that change over time, and draws graphs of them on demand. Its simple protocol, a line with a metric name, a value and a timestamp, let anyone send any metric, and it made "measure everything" a habit of the early DevOps years, together with tools like StatsD. Most teams later moved to Prometheus (2012), which pulls metrics from services and adds labels and alerting, or to hosted services. Grafana, which started as a nicer dashboard for Graphite, became the standard way to look at metrics from any of them. Graphite is still maintained, and its protocol is still widely supported.

## Level 1 — Storing and graphing numbers (~40 min)

How Graphite works, and why teams moved on.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/graphite) (~1 min) — the May 2013 version.
- [ ] **~30 min** · Read: [Graphite](https://aosabook.org/en/v1/graphite.html) (Chris Davis, The Architecture of Open Source Applications, 2011, ~10 min for the part) — the creator explains his design. Read the introduction and sections 7.1 to 7.4, on storage, the back end, graphs and dashboards. Note the trade-off behind a fixed-size, round-robin database.
- [ ] **~5 min** · Read: [Replacing Graphite with Prometheus](https://www.robustperception.io/replacing-graphite-with-prometheus/) (Brian Brazil, Robust Perception, Nov 2015, ~1 min) — a Prometheus developer on why many companies were moving off Graphite.

## Wrap-up

This plan covers it. The tools that followed have their own blips, such as [[Prometheus]] and [[Grafana]].

## Review the blip

- [ ] **~5 min** · Re-read [Graphite](https://www.thoughtworks.com/radar/tools/graphite) now that you know the topic.

## Related blips

- **[[Data visualizations of development and operations]]**: the earlier blip on making operational data visible, which Graphite did for metrics.
- **[[Riemann]]**: a tool from the same edition that processes events in real time and forwards them to Graphite.
- **[[Prometheus]]**: the monitoring system that replaced Graphite in many organizations.
