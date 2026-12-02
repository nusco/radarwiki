- **Blip:** [Web as platform](https://www.thoughtworks.com/radar/techniques/web-as-platform)
- **Time:** ~1 hour
- **Radar edition:** January 2010 to January 2011 (four editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you've called or built an HTTP API.

---

## Current state (late 2026)

In 2010, enterprise integration meant SOAP web services and heavy middleware, such as enterprise service buses. The blip argued that the web itself, with plain HTTP, caches and RESTful design, was a better platform for building distributed systems. That argument won so completely that it's hard to see it as a position: HTTP and JSON APIs are now the default way for systems to talk, from microservices to the protocols that connect AI agents. Only one part of the blip's vision didn't catch on: hypermedia, where responses tell the client what it can do next, is still rare. GraphQL and gRPC became popular alternatives for some uses.

## Level 1 — What it is (~10 min)

Use the web's own protocols and infrastructure to integrate systems.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/web-as-platform) (~2 min) — read the January 2011 and January 2010 versions. Note the list of "commodity" pieces in 2011: caches, web servers, HTTP, AtomPub and OAuth.

## Level 2 — How RESTful is it? (~50 min)

Tell how much of the web an API really uses.

- [ ] **~30 min** · Read: [Richardson Maturity Model](https://www.martinfowler.com/articles/richardsonMaturityModel.html) (Martin Fowler, Mar 2010, ~10 min) — written at the time of the blip: the steps from "HTTP as a tunnel" to resources, HTTP verbs, and finally hypermedia controls, with a worked example.
- [ ] **~20 min** · **Do:** Pick two HTTP APIs that you use, such as a public API and one from your own work. Place each on the model's levels, with an example request as evidence. Done when you can say what each API would gain, or lose, by moving up one level.

## If you have extra time

- [ ] **~2.5 hours** · Watch: [Jim Webber on "Guerilla SOA"](https://www.infoq.com/presentations/webber-guerilla-soa/) (Jim Webber, QCon, Jan 2008, 53 min) — a funny talk by a Thoughtworker from the blip's time, against the enterprise service bus and for lightweight integration. Watch it to understand what the web was being proposed as an alternative to.

## Wrap-up

This plan covers it. The blip's view of the web led straight to [[Microservices]], which have their own blip.

**Left out from the blip:** AtomPub, which the January 2011 version lists. It's an almost forgotten publishing protocol. OAuth is still everywhere, but it's a security topic of its own.

## Review the blip

- [ ] **~5 min** · Re-read [Web as platform](https://www.thoughtworks.com/radar/techniques/web-as-platform) now that you know the topic.

## Related blips

- **[[Evolutionary architecture]]**: the January 2010 versions of the two blips share the same text, which links lighter, evolutionary architectures to the web as an enterprise platform.
- **[[Microservices]]**: the architecture that grew from building systems out of small services that talk over the web.
- **[[REST without PUT]]**: a later Radar take on RESTful design, from the same line of thinking.
