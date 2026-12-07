- **Blip:** [Squid](https://www.thoughtworks.com/radar/tools/squid)
- **Time:** ~30 minutes
- **Radar edition:** April 2010 to January 2011 (three editions)
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-07
- **Status:** #undone

Squid is still maintained, but other tools took over most of its role, so this is a quick plan. It assumes that you know roughly what an HTTP cache does.

---

## Current state (late 2026)

Squid (1996) is an open-source caching proxy. It can sit in front of a company's users, to cache and filter their web traffic, or in front of a website, to serve repeated requests without hitting the application servers. In 2010, it was the standard tool for both, and part of the Radar's case for the web as an integration platform: plain HTTP caches make systems faster for free. On the website side, it soon lost ground to Varnish (2006), which was designed for modern operating systems, to Nginx, and above all to content delivery networks like Cloudflare and Fastly, which cache at the edge of the internet. Squid is still maintained and common as a forward proxy in corporate and school networks. Varnish's open-source project renamed itself Vinyl Cache in 2025.

## Level 1 — A cache from another era (~30 min)

What Squid did, and why a newer design replaced it in front of websites.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/squid) (~1 min) — it only says that Squid was included for visibility, so the next resource explains it.
- [ ] **~25 min** · Read: [Notes from the Architect](https://vinyl-cache.org/docs/8.0/phk/notes.html) (Poul-Henning Kamp, Varnish documentation, ~9 min) — Varnish's creator explains its design by contrast with Squid, "a 1975 program", which fights the operating system for control of memory. It's a classic essay on working with the operating system instead of against it, useful well beyond caches.

## Wrap-up

This plan covers it. The bigger picture of HTTP caches as part of the web's infrastructure is in [[Web as platform]].

## Review the blip

- [ ] **~5 min** · Re-read [Squid](https://www.thoughtworks.com/radar/tools/squid) now that you know the topic.

## Related blips

- **[[Web as platform]]**: the January 2011 version of that blip lists caches among the commodity pieces that make the web a platform.
