- **Blip:** [Dropwizard](https://www.thoughtworks.com/radar/languages-and-frameworks/dropwizard)
- **Time:** ~1 hour
- **Radar edition:** October 2012 to July 2014 (four editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-11
- **Status:** #undone

This plan assumes that you know some Java. It builds on [[Embedded servlet containers]] and [[Microservices]].

---

## Current state (late 2026)

Dropwizard (2011) came out of Yammer, where Coda Hale extracted the glue code that the company's services shared. It bundled a set of proven libraries, Jetty as an embedded web server, Jersey for REST, Jackson for JSON and Metrics for monitoring, into a single "fat JAR" that ran with one command, with health checks and metrics built in. It was one of the first frameworks shaped for microservices, and it set the style for what came next. Spring Boot (2014) took the same approach, with the Spring ecosystem behind it, and became the default choice for Java services. Dropwizard is still maintained, and still liked for having less magic than Spring, but few new projects choose it.

## Level 1 — Batteries for a service (~1 hour)

What Dropwizard bundles, and why those pieces matter for a service.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/dropwizard) (~1 min) — the July 2014 version. Note which of "our favorite techniques" the blip lists.
- [ ] **~15 min** · Read: [Getting Started](https://www.dropwizard.io/en/stable/getting-started.html) (Dropwizard docs, ~5 min for the part) — read only the "Overview" section, which explains each library that Dropwizard bundles and why.
- [ ] **~40 min** · **Do:** Pick a Java service you know, built with any framework. Check it against the blip's list: embedded HTTP server, RESTful endpoints, operational metrics, health checks and one-command deployment. Done when you know where each one lives in that service, or what it would take to add the missing ones.

## Wrap-up

This plan covers it. The framework that took Dropwizard's place has its own blip, [[Spring Boot]].

## Review the blip

- [ ] **~5 min** · Re-read [Dropwizard](https://www.thoughtworks.com/radar/languages-and-frameworks/dropwizard) now that you know the topic.

## Related blips

- **[[Embedded servlet containers]]**: the embedded HTTP server is one of the techniques that Dropwizard packages.
- **[[Health check pages]]**: built-in health checks are another of them.
- **[[Microservices]]**: Dropwizard was one of the frameworks that made microservices easy in Java.
- **[[Spring Boot]]**: the later Java framework that took the same approach and became the default.
