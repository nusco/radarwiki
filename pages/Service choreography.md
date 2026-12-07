- **Blip:** [Service choreography](https://www.thoughtworks.com/radar/techniques/service-choreography)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2010 to January 2011 (three editions)
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you know what a service is, and roughly how services call each other over HTTP or messages.

---

## Current state (late 2026)

When a business process spans several systems, someone has to coordinate it. In orchestration, a central engine directs each step. In choreography, each service reacts to what the others do, with no conductor. Around 2010, the Radar preferred choreography, because the orchestration engines of the SOA era were expensive and hard to scale. Microservices and event-driven architecture made choreography common, often through events on a message broker rather than through the hypermedia that the blip suggests. Teams then found its cost: when a process is spread across many services, nobody can see it whole. Orchestration came back in a lighter form, with workflow engines like Temporal and AWS Step Functions. Today, most teams mix the two, and the choice between them is a standard design decision.

## Level 1 — Conductor or dancers? (~35 min)

The difference between orchestration and choreography, and what events have to do with it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/service-choreography) (~2 min) — the January 2011 version. Note why it says central orchestration fails.
- [ ] **~30 min** · Read: [What do you mean by "Event-Driven"?](https://martinfowler.com/articles/201701-event-driven.html) (Martin Fowler, Feb 2017, ~9 min) — four patterns that people mean by "event-driven", starting with event notification, the usual mechanism for choreography. Note what Fowler says about the risk of not being able to see the overall flow.

## Level 2 — A process without a center (~40 min)

Design a business process both ways, and compare them.

- [ ] **~20 min** · Read: [Pattern: Saga](https://microservices.io/patterns/data/saga.html) (Chris Richardson, microservices.io, ~6 min) — how to run a business transaction across several services, with an example of the same order process implemented both by choreography and by orchestration.
- [ ] **~20 min** · **Do:** Pick a process that spans several systems, from your work or an online shop: order, payment, stock, shipping. Sketch it once as choreography (which events each service publishes and reacts to) and once as orchestration (the steps a central coordinator runs). Done when you've decided which version you'd build, and you can name one failure that's easier to handle in the other version.

## Wrap-up

This plan covers it. The hypermedia approach that the blip recommends is in [[Restfulie]], and modern orchestration engines are in [[Temporal]].

## Review the blip

- [ ] **~5 min** · Re-read [Service choreography](https://www.thoughtworks.com/radar/techniques/service-choreography) now that you know the topic.

## Related blips

- **[[Web as platform]]**: the blip proposes the web, with hypermedia-driven protocols, as the platform for choreography.
- **[[Restfulie]]**: a framework from the same editions, for business protocols driven by hypermedia.
- **[[Temporal]]**: a modern workflow engine that brought orchestration back for long-running processes.
