- **Blip:** [Microservices](https://www.thoughtworks.com/radar/techniques/microservices)
- **Time:** ~2.5 hours
- **Radar edition:** March 2012 to January 2014 (four editions)
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

Thoughtworkers such as James Lewis started talking about "micro services" around 2012: small applications, each deployed on its own and owning its data, that work together through lightweight protocols. James Lewis and Martin Fowler's 2014 article named and defined the style, and within a few years it became the default architecture for large web systems, helped by Docker, Kubernetes and the cloud. The backlash came as fast. Many teams paid the costs of a distributed system (network failures, data consistency, operations) without the scale that justified them, and the Radar warned against "microservice envy" in 2018. The current consensus is more nuanced: microservices pay off for large organizations where many teams need to deploy independently, while smaller teams often do better with a well-structured "modular monolith". The debate is really about team structure as much as code, a point the original article already made.

## Level 1 — What they are (~1.5 hours)

The definition of the style, from the article that named it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/microservices) (~2 min) — read the March 2012 and January 2014 versions. Note what the 2012 version says microservices trade away, and what it says they buy.
- [ ] **~1.5 hours** · Read: [Microservices](https://martinfowler.com/articles/microservices.html) (James Lewis and Martin Fowler, Mar 2014, ~30 min) — the article that defined the style, through nine common characteristics, from "organized around business capabilities" to "evolutionary design". If you've read some sections already, skim them. Note how many of the characteristics are about teams and organization, not technology.

## Level 2 — When not to use them (~55 min)

The costs that the early enthusiasm skipped over.

- [ ] **~10 min** · Read: [Microservice Premium](https://martinfowler.com/bliki/MicroservicePremium.html) (Martin Fowler, May 2015, ~3 min) — microservices only pay off above a certain level of complexity.
- [ ] **~15 min** · Read: [Monolith First](https://www.martinfowler.com/bliki/MonolithFirst.html) (Martin Fowler, Jun 2015, ~5 min) — why most successful microservice systems started as monoliths.
- [ ] **~30 min** · **Do:** Take a system you know, whether it's a monolith or already split into services. List its main business capabilities, and the teams that change each one. Done when you can say which capabilities, if any, would benefit from being deployed on their own, and what that would cost in operations and data consistency.

## If you have extra time

- [ ] **~2 hours** · Watch: [Micro Services: Java, the Unix Way](https://www.infoq.com/presentations/Micro-Services) (James Lewis, QCon, 2012, 44 min) — the talk from the year of the first blip: a real system built from small applications about a thousand lines each. It shows the original idea, before the hype.

## Wrap-up

This plan covers the style for a generalist. The topic is large: the techniques that make microservices work, such as health checks, consumer-driven contracts, and observability, have their own blips. The bus-based integration that microservices replaced is in [[ESB]].

## Review the blip

- [ ] **~5 min** · Re-read [Microservices](https://www.thoughtworks.com/radar/techniques/microservices) now that you know the topic.

## Related blips

- **[[Microservice envy]]**: a later blip that warns against adopting microservices without the need for them.
- **[[Capability modeling]]**: microservices are best built around business capabilities, as the March 2012 version says.
- **[[Embedded servlet containers]]**: the March 2012 version says microservices are often deployed with an embedded HTTP server.
- **[[Dropwizard]]**: one of the frameworks that the January 2014 version names as a sign of maturity.
