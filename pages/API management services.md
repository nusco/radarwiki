- **Blip:** [API management services](https://www.thoughtworks.com/radar/tools/api-management-services)
- **Time:** ~30 minutes
- **Radar edition:** January 2011 and July 2011
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-09
- **Status:** #undone

API management is now a standard, mature category, so this is a quick plan. It assumes that you know what an HTTP API is.

---

## Current state (late 2026)

When a company opens its APIs to outside developers, it needs the same things every time: API keys, authentication, rate limits, caching, analytics and a developer portal. In 2011, vendors like Mashery and Apigee started selling these as a service. The category grew fast and consolidated: Intel bought Mashery in 2013, and Google bought Apigee in 2016. Today, every cloud has its own API gateway, and open-source gateways like Kong are common. The Radar later warned about the flip side: gateway products kept adding features, and teams started putting business logic in them, which recreates the problems of the old enterprise service buses. The pattern is repeating with AI: "AI gateways" manage traffic to language models, and agent gateways do the same for agents and their tools.

## Level 1 — The gateway in front of your APIs (~30 min)

What API management does, and where to draw the line.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/api-management-services) (~2 min) — the July 2011 version. Note the list of "commodity functions" that every API needs.
- [ ] **~20 min** · Read: [Pattern: API Gateway / Backends for Frontends](https://microservices.io/patterns/apigateway.html) (Chris Richardson, microservices.io, ~6 min) — the gateway as a single entry point for clients, and the variation with one gateway per kind of client.
- [ ] **~5 min** · Read: [Overambitious API gateways](https://www.thoughtworks.com/radar/platforms/overambitious-api-gateways) (Thoughtworks Radar, ~1 min) — the later warning: keep gateways to generic concerns like authentication and rate limiting, and keep domain logic in services.

## Wrap-up

This plan covers it. Gateways for model calls are covered in [[LiteLLM]], and for agents and their tools in [[agentgateway]].

## Review the blip

- [ ] **~5 min** · Re-read [API management services](https://www.thoughtworks.com/radar/tools/api-management-services) now that you know the topic.

## Related blips

- **[[Web as platform]]**: the blip suggests API management services to enterprises that use web techniques for their internal integration.
- **[[Overambitious API gateways]]**: the later warning against putting business logic in API gateways.
- **[[Kong API Gateway]]**: a popular open-source gateway, a later blip.
