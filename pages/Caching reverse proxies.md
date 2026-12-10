- **Blip:** [Caching reverse proxies](https://www.thoughtworks.com/radar/tools/caching-reverse-proxies)
- **Time:** ~45 minutes
- **Radar edition:** July 2011
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

This plan assumes that you know how HTTP caches decide what's fresh, as covered in [[Thoughtful caching]].

---

## Current state (late 2026)

A caching reverse proxy sits in front of a web server or service, and answers repeated requests from its own copy. In 2011, the usual tools were Squid, Varnish and Nginx. The blip made a less common point: put such a proxy between your application and the services it consumes, so that when a service fails, the application can still get a slightly stale answer. HTTP gained a standard way to ask for that in 2010, the `stale-if-error` directive. Today, CDNs like Cloudflare and Fastly cache in front of most public sites, and service meshes and API gateways sit between services. Varnish is still widely used, and its open-source project renamed itself Vinyl Cache in 2025.

## Level 1 — A cache in the middle (~45 min)

How a reverse proxy cache works, and how it can shield an application from failures.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/caching-reverse-proxies) (~1 min) — note the two benefits it claims: performance, and resilience to failures.
- [ ] **~20 min** · Read: [Introduction: how does Varnish work?](https://www.varnish.org/docs/tutorials/introduction/) (Varnish Cache docs, ~6 min) — a short tour of a typical reverse proxy cache: backends, cache policies, and invalidation. Skip the details of the configuration language.
- [ ] **~20 min** · Read: [HTTP Cache-Control Extensions for Stale Content](https://www.rfc-editor.org/rfc/rfc5861.html) (Mark Nottingham, RFC 5861, May 2010, ~6 min) — a short, readable spec. Read the introduction and the section on `stale-if-error`: the mechanism behind the blip's promise of resilience. Ask yourself which of your services' responses could safely be served stale during an outage.

## Wrap-up

This plan covers it. When data can be served stale is a business decision, covered in [[Thoughtful caching]].

## Review the blip

- [ ] **~5 min** · Re-read [Caching reverse proxies](https://www.thoughtworks.com/radar/tools/caching-reverse-proxies) now that you know the topic.

## Related blips

- **[[Thoughtful caching]]**: a blip from the same edition on deciding how long data can be cached.
- **[[Squid]]**: one of the caching proxies of the time, which the Radar recommended a year earlier.
- **[[Web as platform]]**: HTTP caches are one of the commodity pieces that make the web a platform for integration.
