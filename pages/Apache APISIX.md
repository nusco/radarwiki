- **Blip:** [Apache APISIX](https://www.thoughtworks.com/radar/platforms/apache-apisix)
- **Time:** ~1 hour
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what an API gateway is, and the basics of [[Kubernetes]].

---

## Current state (late 2026)

Apache APISIX started in 2019 and became a top-level Apache project in 2020: an API gateway built on Nginx and LuaJIT (through OpenResty), which keeps its configuration in etcd, so routes and plugins change at runtime without reloads. Its timing in the April 2026 Radar matters: in November 2025, Kubernetes announced the retirement of the community Ingress NGINX controller, with maintenance ending in March 2026, so many teams had to pick a replacement. APISIX supports the Kubernetes Gateway API, the successor to Ingress, and the Radar put it in Trial as a strong candidate. It also markets itself as an AI gateway. It isn't in the November 2026 Radar.

## Level 1 — Why now (~20 min)

Explain why teams are replacing Nginx-based ingress, and what APISIX offers instead.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/apache-apisix) (~1 min) — dynamic configuration through etcd, the plugin architecture, and Gateway API support.
- [ ] **~15 min** · Read: [Ingress NGINX Retirement: What You Need to Know](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/) (Kubernetes SIG Network and Security Response Committee, Nov 2025, ~3 min) — why the most common ingress controller was retired, and what Kubernetes recommends instead.

## Level 2 — Try it (~40 min)

Run APISIX, and configure a route and a plugin without restarting anything.

- [ ] **~40 min** · **Do:** Follow [Getting Started with Apache APISIX](https://apisix.apache.org/docs/apisix/getting-started/README/) (APISIX docs, ~3 min) to start APISIX with Docker. Create a route to an upstream service through the Admin API, then add a plugin, such as rate limiting or key authentication, and test it. Notice that every change takes effect immediately. If you run Kubernetes, compare this with how your current ingress controller is configured. Done when you can say what APISIX would replace in your setup.

## Wrap-up

This plan covers it. For running it as a Kubernetes ingress, start with the [APISIX Ingress Controller](https://apisix.apache.org/docs/ingress-controller/getting-started/) docs.

## Review the blip

- [ ] **~5 min** · Re-read [Apache APISIX](https://www.thoughtworks.com/radar/platforms/apache-apisix) now that you know the topic.

## Related blips

- **[[Kubernetes]]**: APISIX can act as a Kubernetes gateway, through the Gateway API.
