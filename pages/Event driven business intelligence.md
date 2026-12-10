- **Blip:** [Event driven business intelligence](https://www.thoughtworks.com/radar/techniques/event-driven-business-intelligence)
- **Time:** ~40 minutes
- **Radar edition:** July 2011
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-10
- **Status:** #undone

The blip has no text of its own, so this is a quick plan.

---

## Current state (late 2026)

In 2011, business intelligence mostly ran in batches: every night, data was copied into a warehouse, and reports showed yesterday's business. Event-driven BI meant reacting to business events as they happen, such as an order, a payment or a shipment, to update dashboards and trigger alerts. Vendors sold it as complex event processing and business activity monitoring. The Radar listed the topic only for visibility. The idea won, under other names: stream processing with Kafka, Flink and similar tools turned events into the normal input for analytics, and real-time dashboards are now ordinary.

## Level 1 — From batches to streams (~40 min)

What it means to analyze events as they arrive, instead of in nightly batches.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/event-driven-business-intelligence) (~1 min) — it only says that the topic was included for visibility, so the next resource explains the idea.
- [ ] **~35 min** · Read: [Streaming 101: The world beyond batch](https://www.oreilly.com/radar/the-world-beyond-batch-streaming-101/) (Tyler Akidau, O'Reilly, Aug 2015, ~12 min for the sections) — an engineer behind Google's stream processing explains what streaming really is. Read the introduction and the "Background" section, which ends with "Event time vs. processing time". Note why a stream of events never "ends", and what that does to a report.

## Wrap-up

This plan covers it. Today's tools for analytics on fresh data are covered in [[Real-time business intelligence]].

## Review the blip

- [ ] **~5 min** · Re-read [Event driven business intelligence](https://www.thoughtworks.com/radar/techniques/event-driven-business-intelligence) now that you know the topic.

## Related blips

- **[[Real-time business intelligence]]**: an earlier blip on shrinking the delay between a business event and the report that shows it.
- **[[Event Sourcing]]**: a technique from the same edition that stores every change as an event, which analytics can then read.
- **[[Decision driven BI]]**: another BI technique that the same edition placed in Assess.
