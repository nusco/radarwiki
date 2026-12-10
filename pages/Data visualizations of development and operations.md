- **Blip:** [Data visualizations of development and operations](https://www.thoughtworks.com/radar/techniques/data-visualizations-of-development-and-operations)
- **Time:** ~35 minutes
- **Radar edition:** March 2012
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

This plan continues [[Visualization and metrics]], which covers metrics about code.

---

## Current state (late 2026)

The blip extends the Radar's interest in code metrics to running systems: profiling, monitoring and graphs of what happens in production, as part of the everyday toolset of a team that practices continuous delivery. Around 2011, Etsy showed what that looked like: graphs of everything, with deployments drawn as lines on the same charts, so that anyone could see whether a change made things better or worse. Its open-source tool StatsD, with the Graphite charting server, spread the practice. Today it's standard, with tools like Prometheus and Grafana, or services like Datadog, and the field is called observability. The open standard OpenTelemetry collects metrics, logs and traces from most languages and frameworks.

## Level 1 — Graph everything (~35 min)

What it means to make a running system visible.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/data-visualizations-of-development-and-operations) (~1 min) — note the link it draws to continuous delivery.
- [ ] **~15 min** · Read: [Measure Anything, Measure Everything](https://www.etsy.com/codeascraft/measure-anything-measure-everything) (Ian Malpass, Etsy, Feb 2011, ~5 min) — the post that introduced StatsD, and the "Church of Graphs": make it so easy to graph a number that engineers graph everything.
- [ ] **~15 min** · **Do:** For an application you work on, list five numbers you'd want on a dashboard: at least one technical (such as error rate), one about the business (such as orders per minute), and one about deployments. Done when you know which of them your team can see today, and how long it would take to add the others.

## Wrap-up

This plan covers it. Measuring everything in a system has its own later blip, [[Instrument all the things]].

## Review the blip

- [ ] **~5 min** · Re-read [Data visualizations of development and operations](https://www.thoughtworks.com/radar/techniques/data-visualizations-of-development-and-operations) now that you know the topic.

## Related blips

- **[[Visualization and metrics]]**: the earlier blip on making code and process metrics visible, which this one extends to operations.
- **[[Instrument all the things]]**: a later blip on collecting measurements from every part of a system.
- **[[Continuous Delivery (CD)]]**: the blip ties these visualizations to the broader focus of continuous delivery.
