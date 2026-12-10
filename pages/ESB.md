- **Blip:** [ESB](https://www.thoughtworks.com/radar/tools/esb)
- **Time:** ~30 minutes
- **Radar edition:** April 2010 to October 2012 (six editions)
- **Quadrant:** Tools
- **Ring:** Caution
- **Updated:** 2026-12-07
- **Status:** #undone

Few teams buy an enterprise service bus today, so this is a quick plan. Its lesson, keep the logic out of the middleware, is still current.

---

## Current state (late 2026)

In the 2000s, Service-Oriented Architecture (SOA) was the big idea in enterprise IT, and vendors such as IBM, Oracle and TIBCO sold the enterprise service bus (ESB) as its heart: a central product that routed, transformed and orchestrated messages between all of a company's systems. The Radar kept ESBs on Hold (currently Caution) for years, because putting business logic in the middleware made it a bottleneck that only specialists could change. The microservices movement turned that view into a slogan, "smart endpoints and dumb pipes", and ESBs faded, though many still run in banks and governments. The temptation never went away: in 2017, the Radar warned teams about rebuilding ESBs on top of Kafka, and API gateways and integration platforms can attract the same kind of central logic.

## Level 1 — Smart endpoints, dumb pipes (~30 min)

Why the Radar wanted the intelligence out of the bus.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/esb) (~2 min) — the October 2012 version. Note the three reasons it gives for using a bus at all, and how it says ESBs undermine them.
- [ ] **~20 min** · Read: [Microservices](https://martinfowler.com/articles/microservices.html) (James Lewis and Martin Fowler, Mar 2014) — read only the sections "Smart endpoints and dumb pipes" and "Microservices and SOA" (~6 min). They explain the alternative to the ESB, from two Thoughtworkers, and why "SOA" got a bad name.

## If you have extra time

- [ ] **~2.5 hours** · Watch: [Jim Webber on "Guerilla SOA"](https://www.infoq.com/presentations/webber-guerilla-soa/) (Jim Webber, QCon, Jan 2008, 53 min) — a funny talk by a Thoughtworker from the blip's time, against the enterprise service bus and for lightweight integration. Watch it to see the arguments that put ESBs on Hold.

## Wrap-up

This plan covers it. What the Radar suggested instead is in [[Message buses without smarts]], and the web as an integration platform is in [[Web as platform]]. The architecture described in the article on microservices is covered in full in [[Microservices]].

## Review the blip

- [ ] **~5 min** · Re-read [ESB](https://www.thoughtworks.com/radar/tools/esb) now that you know the topic.

## Related blips

- **[[Message buses without smarts]]**: the simple message buses that the Radar recommended instead, with the integration logic in the endpoints.
- **[[Recreating ESB antipatterns with Kafka]]**: a later warning that the same mistake can happen with modern tools.
- **[[WS-star|WS-*]]**: the web services standards that usually came with ESBs, also on Hold.
