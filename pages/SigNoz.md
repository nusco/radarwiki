- **Blip:** [SigNoz](https://www.thoughtworks.com/radar/platforms/signoz)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know the three signals of observability (logs, metrics and traces), and what [[OpenTelemetry]] is.

---

## Current state (late 2026)

SigNoz started in 2021 as an open-source alternative to commercial observability platforms like Datadog and New Relic: logs, metrics and traces in one tool, built natively on OpenTelemetry, and stored in ClickHouse, a fast columnar database. The April 2026 Radar put it in Trial, after teams saw it cut infrastructure and observability costs without losing performance, and noted that it's easy to self-host with Docker or Helm. There's also a managed cloud version. Like most observability tools in 2026, it's adding features for AI agents, like an MCP server. Its closest open-source competitor is ClickHouse's own [[ClickStack]]. SigNoz isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Know what SigNoz covers, and why OpenTelemetry and ClickHouse matter to it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/signoz) (~1 min) — one tool for all three signals, ClickHouse storage, and lower costs than commercial platforms.
- [ ] **~10 min** · Read: [Introduction to SigNoz](https://signoz.io/docs/introduction/) (SigNoz docs, ~2 min) — the features, and how SigNoz compares with the usual combination of separate tools for each signal.

## Level 2 — Run it (~50 min)

Self-host SigNoz, and send it telemetry from an application.

- [ ] **~50 min** · **Do:** Follow [Install SigNoz on Docker Standalone](https://signoz.io/docs/install/docker/) (SigNoz docs, ~5 min) to run SigNoz locally. Then instrument a small application of yours with OpenTelemetry and point it at SigNoz, or use an OpenTelemetry demo application if you don't have one. Find a slow request in the traces, jump to its logs, and set up an alert on its latency. Done when you can say what you'd miss, compared with the observability tool you use today.

## Wrap-up

This plan covers it for a generalist. Before running it in production, look at how ClickHouse is sized and operated, since that's where most of the work in self-hosting goes.

## Review the blip

- [ ] **~5 min** · Re-read [SigNoz](https://www.thoughtworks.com/radar/platforms/signoz) now that you know the topic.

## Related blips

- **[[ClickHouse]]**: the columnar database that SigNoz uses to store and query telemetry.
