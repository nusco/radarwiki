- **Blip:** [Procedure oriented integration](https://www.thoughtworks.com/radar/techniques/procedure-oriented-integration)
- **Time:** ~45 minutes
- **Radar edition:** July 2011
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

Around 2010, many companies built their service-oriented architecture (SOA) by exposing the functions of old back-end systems as web services. The blip calls that "procedure oriented integration": remote procedure calls under a new name, which couple every consumer to the internals of the system behind them. The SOA label faded, replaced by REST APIs and then microservices, but the mistake survived every change of technology. It shows up as REST APIs that mirror database tables, as gRPC services that expose internal methods, and as MCP servers that wrap an API one call at a time. The advice of the blip is still the cure: design each interface around what it means to the business, not around the code that implements it.

## Level 1 — Calls that pretend the network isn't there (~45 min)

Why integrating through remote procedure calls goes wrong.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/procedure-oriented-integration) (~1 min) — note what it asks for instead: human-readable contracts, independent of the legacy system.
- [ ] **~5 min** · Read: [Service Oriented Ambiguity](https://martinfowler.com/bliki/ServiceOrientedAmbiguity.html) (Martin Fowler, Jul 2005, ~1 min) — the many things that "SOA" meant at the time, including the one the blip criticizes, which Fowler calls "CORBA with angle brackets".
- [ ] **~35 min** · Read: [Convenience Over Correctness](https://steve.vinoski.net/pdf/IEEE-Convenience_Over_Correctness.pdf) (Steve Vinoski, *IEEE Internet Computing*, Jul 2008, PDF, 4 pages) — a veteran of CORBA, the RPC technology of the 1990s, explains why making remote calls look like local ones is a trap: it hides latency, partial failure and the coupling of interfaces. Note his reason why developers keep choosing RPC anyway.

## Wrap-up

This plan covers it. The same mistake in today's agent tools is covered in [[Naive API-to-MCP conversion]].

## Review the blip

- [ ] **~5 min** · Re-read [Procedure oriented integration](https://www.thoughtworks.com/radar/techniques/procedure-oriented-integration) now that you know the topic.

## Related blips

- **[[WS-star|WS-*]]**: the web services stack that procedure-oriented SOA was usually built on.
- **[[ESB]]**: the enterprise service bus, which often carried these procedure calls between systems.
- **[[Web as platform]]**: the Radar's alternative for integration, built on resources and documents instead of procedures.
