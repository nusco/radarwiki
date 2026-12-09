- **Blip:** [Splunk](https://www.thoughtworks.com/radar/tools/splunk)
- **Time:** ~40 minutes
- **Radar edition:** January 2011 and July 2011
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-09
- **Status:** #undone

Splunk is still big, but it's a commercial product that few developers use directly, so this plan is short and spends most of its time on how log analysis has evolved. It assumes that you've read application logs to debug a problem.

---

## Current state (late 2026)

Splunk (2003) was pitched as "Google for log files": it indexes logs from any source, and lets you search, chart and alert on them with its own query language, SPL. In 2011, when most teams grepped log files by hand, it was a revelation. It grew into one of the biggest data platforms in enterprises, especially for security monitoring, and Cisco bought it in 2024 for about $28 billion. Its high prices pushed many teams to open-source alternatives: first the ELK stack (Elasticsearch, Logstash and Kibana), then lighter log stores like Grafana Loki and VictoriaLogs. Meanwhile, the way teams use logs changed. Structured logs replaced free text, OpenTelemetry standardized how applications emit logs, metrics and traces, and "observability" tools encourage wide events that describe a whole request.

## Level 1 — Searching logs (~25 min)

What Splunk did, and where log analysis went next.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/splunk) (~2 min) — note the problem it starts from: digging data out of logs with AWK and sed.
- [ ] **~20 min** · Read: [Logs vs Structured Events](https://charity.wtf/p/logs-vs-structured-events) (Charity Majors, Feb 2019, ~6 min) — one of the founders of the observability movement argues that you should stop writing log lines and emit one wide, structured event per request instead.

## Level 2 — Your logs (~15 min)

Check what your logs can tell you.

- [ ] **~15 min** · **Do:** Take the logs of an application you work on, from a file, a container or a log service. Write down three questions you'd ask during an incident, such as "which users saw errors in the last hour?". Done when you know which questions the logs can answer, and what you'd change in the application's logging to answer the others.

## Wrap-up

This plan covers it. Writing logs that tools can query is covered in [[Structured logging]], and lighter log platforms in [[Grafana Loki]] and [[VictoriaLogs]].

## Review the blip

- [ ] **~5 min** · Re-read [Splunk](https://www.thoughtworks.com/radar/tools/splunk) now that you know the topic.

## Related blips

- **[[Logstash & Graylog2]]**: open-source tools for collecting and searching logs, a later alternative to Splunk.
- **[[Structured logging]]**: logs written as data, which make tools like Splunk much more useful.
- **[[Observability 2.0]]**: the later idea of wide, structured events as the base of observability.
