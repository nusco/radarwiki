- **Blip:** [Pingora](https://www.thoughtworks.com/radar/languages-and-frameworks/pingora)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know what a reverse proxy does, for example from using Nginx. The exercise needs Rust.

---

## Current state (late 2026)

Pingora is a Rust framework for building network services, especially proxies. Cloudflare wrote it to replace Nginx, which had hit limits at Cloudflare's scale, such as poor connection reuse between worker processes and difficulty extending it safely in C. Pingora serves trillions of requests for Cloudflare, and was open-sourced in early 2024. It isn't a ready-made server like Nginx: it's a library, and you program the proxy's behavior in Rust through hooks at each stage of a request. Ready-to-run servers are being built on it, such as River, a reverse proxy from the Internet Security Research Group's Prossimo project, which works on memory-safe infrastructure. Pingora is still before version 1.0, and actively developed.

## Level 1 — Why it exists (~30 min)

Know why Cloudflare replaced Nginx, and what Pingora does differently.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/pingora) (~1 min) — Nginx's shortcomings, River, and flexible routing at the application layer.
- [ ] **~25 min** · Read: [How we built Pingora, the proxy that connects Cloudflare to the Internet](https://blog.cloudflare.com/how-we-built-pingora-the-proxy-that-connects-cloudflare-to-the-internet/) (Cloudflare, Sep 2022, ~9 min) — the engineering story: Nginx's architectural limits, why they chose Rust and a multithreaded design, and the results.

## Level 2 — Build a proxy (~30 min)

Write a small programmable proxy.

- [ ] **~30 min** · **Do:** Follow the [Quick Start](https://github.com/cloudflare/pingora/blob/main/docs/quick_start.md) (Pingora docs) to build a load balancer in Rust that spreads requests across two upstream servers. Then add one rule of your own, such as routing requests with a certain header to one of the servers. Done when your rule works, and you can say what you'd need Nginx configuration or Lua for to do the same.

## Wrap-up

This plan covers it. If you need a ready-made server rather than a framework, look at River, built on Pingora.

## Review the blip

- [ ] **~5 min** · Re-read [Pingora](https://www.thoughtworks.com/radar/languages-and-frameworks/pingora) now that you know the topic.

## Related blips

- **[[Rust]]**: the language Pingora is written in, and in which you program its behavior.
