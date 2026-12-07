- **Blip:** [Restfulie](https://www.thoughtworks.com/radar/tools/restfulie)
- **Time:** ~35 minutes
- **Radar edition:** April 2010 to January 2011 (three editions)
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you've studied [[Web as platform]], and in particular the Richardson Maturity Model, where hypermedia is the top level. Restfulie itself is long abandoned, so this is a short plan about its idea.

---

## Current state (late 2026)

Restfulie was a framework from the Brazilian company Caelum, for Ruby, Java and .NET, built around hypermedia: services send representations with links to the next possible steps, and clients follow those links to reach a goal, like a person clicking through a website. The Radar saw it as a proof that the web could run complex business processes. Restfulie faded within a few years, and so did the idea of hypermedia in machine-to-machine APIs: most JSON APIs today are documented with OpenAPI, and clients hard-code the URLs. Hypermedia came back from another direction, in web pages rather than APIs: htmx (2020) builds interactive web apps by having the server send HTML with the next actions built in.

## Level 1 — Hypermedia for machines (~15 min)

What Restfulie tried to do.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/restfulie) (~2 min) — the January 2011 version. Note the "business protocols" that clients drive by following links.
- [ ] **~10 min** · Read: [RESTfulie - A Gem To Create Hypermedia Aware Services And Clients](https://www.infoq.com/news/2009/11/restfulie-hypermedia-services/) (Dilip Krishnan, InfoQ, Nov 2009, ~2 min) — the release of the first version, with an order that moves through states, such as from unpaid to paid, by following links.

## Level 2 — Why hypermedia stayed in HTML (~20 min)

Why the idea works for browsers better than for programs.

- [ ] **~20 min** · Read: [HATEOAS](https://htmx.org/essays/hateoas/) (htmx essays, ~5 min) — hypermedia explained with HTML instead of JSON, and contrasted with typical JSON APIs. Ask yourself why a person reading a web page can follow new links, but a program calling an API usually can't.

## Wrap-up

This plan covers it. The return of hypermedia in web front ends has its own blip, [[htmx]].

## Review the blip

- [ ] **~5 min** · Re-read [Restfulie](https://www.thoughtworks.com/radar/tools/restfulie) now that you know the topic.

## Related blips

- **[[Web as platform]]**: Restfulie implements the top level of the RESTful design that the blip promotes.
- **[[Service choreography]]**: a blip from the same editions, which recommends hypermedia-driven protocols for business processes.
- **[[htmx]]**: a later blip, where hypermedia returns to web applications.
