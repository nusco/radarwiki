- **Blip:** [Health check pages](https://www.thoughtworks.com/radar/techniques/health-check-pages)
- **Time:** ~45 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

The blip recommends a simple web page on every application that tells whether that instance is healthy, and maybe a few useful numbers. The idea became a standard part of every service. Load balancers and orchestrators call a `/health` endpoint to decide where to send traffic, and frameworks like Spring Boot generate one for you. Kubernetes made the idea more precise with three kinds of probes: liveness (should this container be restarted?), readiness (can it take traffic now?), and startup (has it finished starting?). The hard part is deciding what "healthy" means. A check that's too shallow misses real failures, and one that checks every dependency can take down a whole system when one database hiccups.

## Level 1 — Is this instance OK? (~45 min)

What a health check reports, and who uses it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/health-check-pages) (~1 min) — the October 2012 version. Note who it expects to read the page: both people and monitoring tools.
- [ ] **~10 min** · Read: [Pattern: Health Check API](https://microservices.io/patterns/observability/health-check-api.html) (Chris Richardson, microservices.io, ~3 min) — the pattern in its modern form, with its main drawback.
- [ ] **~30 min** · Read: [Liveness, Readiness, and Startup Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/) (Kubernetes docs, ~8 min for the main sections) — read the descriptions of the three probes and skip the configuration details. Note why a liveness check should test less than a readiness check.

## Wrap-up

This plan covers it. Health checks are one input to monitoring, covered in [[Data visualizations of development and operations]].

## Review the blip

- [ ] **~5 min** · Re-read [Health check pages](https://www.thoughtworks.com/radar/techniques/health-check-pages) now that you know the topic.

## Related blips

- **[[Embedded servlet containers]]**: the blip notes that embedded web servers let even non-web services expose a health page.
- **[[Microservices]]**: every service in a microservice system needs a health check, so load balancers and orchestrators can route around failures.
