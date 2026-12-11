- **Blip:** [Edge Side Includes for page composition](https://www.thoughtworks.com/radar/techniques/edge-side-includes-for-page-composition)
- **Time:** ~40 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This plan builds on [[Microservices]].

---

## Current state (late 2026)

Edge Side Includes (ESI) is a small markup language from 2001: a page contains tags like `<esi:include src="/basket"/>`, and a cache in front of the servers, such as Varnish or a CDN, fetches each fragment and stitches the page together. Each fragment can have its own cache policy, and in a microservice system, each can come from a different service. The blip's idea grew into micro frontends, the practice of splitting a web frontend among teams, which got its own blip in 2016. ESI is one of several ways to compose such pages, and it's no longer the usual one: most teams compose in the browser or in their own server code. Edge composition came back in a new form, though, with code that runs on CDN edge servers, such as Cloudflare Workers.

## Level 1 — Assembling pages from fragments (~40 min)

How ESI works, and where it fits among ways to compose a page.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/edge-side-includes-for-page-composition) (~1 min) — the May 2013 version.
- [ ] **~15 min** · Read: [Content composition with Edge Side Includes](https://www.varnish.org/docs/users-guide/esi/) (Varnish docs, ~5 min) — the mechanism in a real cache: an example page, how to turn ESI on, and what happens when a fragment fails.
- [ ] **~20 min** · Read: [Micro Frontends](https://martinfowler.com/articles/micro-frontends.html) (Cam Jackson, martinfowler.com, Jun 2019, ~6 min for the part) — read only the introduction and the "Server-side template composition" section, which puts includes like ESI next to the other ways to build one page from many teams' work.

## Wrap-up

This plan covers it. Splitting a frontend among teams has its own blip, [[Micro frontends]].

## Review the blip

- [ ] **~5 min** · Re-read [Edge Side Includes for page composition](https://www.thoughtworks.com/radar/techniques/edge-side-includes-for-page-composition) now that you know the topic.

## Related blips

- **[[Microservices]]**: the May 2013 version presents ESI as a way to integrate the output of microservices into one page.
- **[[Micro frontends]]**: the later technique that took page composition across teams further.
- **[[Caching reverse proxies]]**: the kind of server, like Varnish, that assembles ESI pages.
