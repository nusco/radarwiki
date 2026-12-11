- **Blip:** [Logs as data](https://www.thoughtworks.com/radar/techniques/logs-as-data)
- **Time:** ~40 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This plan builds on [[Log aggregation & indexing]], which covers collecting logs in one place.

---

## Current state (late 2026)

The blip argues that logs aren't only for debugging failures: kept in full and indexed with tools like Splunk, they can answer business questions nobody thought of in advance. Two things happened since. First, logs became structured: instead of free text, each entry is a set of named fields, usually JSON, so tools can query it like a database. Second, the observability movement, led by people like Charity Majors of Honeycomb, took the idea to its conclusion: emit one wide, structured event per request, with every detail you might need, and explore it later. OpenTelemetry now standardizes logs, metrics and traces together. The tension the blip glossed over remains: keeping everything is expensive, and log volumes are a major cost for many companies.

## Level 1 — From log lines to events (~40 min)

Why structured events beat log lines.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/logs-as-data) (~1 min) — the May 2013 version. Note the point about answering questions you couldn't anticipate.
- [ ] **~20 min** · Read: [Logs vs Structured Events](https://charity.wtf/2019/02/05/logs-vs-structured-events/) (Charity Majors, Feb 2019, ~7 min) — why she'd replace log lines with one wide event per request.
- [ ] **~15 min** · **Do:** Pick a request handled by a service you know, and find all the log lines it produces. Rewrite them as a single structured event, with a field for each detail. Done when you can name one question that your event can answer and the log lines can't.

## Wrap-up

This plan covers it. Structured logs have their own blip, [[Structured logging]], and the standard for logs, metrics and traces is in [[OpenTelemetry]].

## Review the blip

- [ ] **~5 min** · Re-read [Logs as data](https://www.thoughtworks.com/radar/techniques/logs-as-data) now that you know the topic.

## Related blips

- **[[Log aggregation & indexing]]**: collecting logs in one place, which treating them as data requires.
- **[[Splunk]]**: the tool that the blip names for indexing and retrieving log events.
- **[[Structured logging]]**: a later blip on writing logs as structured data from the start.
