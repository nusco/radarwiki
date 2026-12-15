- **Blip:** [Module Federation](https://www.thoughtworks.com/radar/languages-and-frameworks/module-federation)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** April 2021 and April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know the idea of [[Micro frontends]], and that you've built a JavaScript front end with a bundler.

---

## Current state (late 2026)

Module Federation, created by Zack Jackson and introduced with webpack 5 in 2020, lets separately built and deployed JavaScript applications load each other's code at runtime, and share common dependencies like React so that they load only once. It became the most popular way to build micro frontends. Version 2.0, developed with ByteDance's web infrastructure team, freed it from webpack: it now has its own runtime, and works with Rspack, Vite and other bundlers, with type sharing between apps. Its ecosystem has moved too: the Next.js plugin is in maintenance mode, and the Module Federation team now recommends [[Modern.js]] as the framework for server-side rendering with it. The alternative for teams that don't want a bundler-level mechanism is import maps.

## Level 1 — What it is (~20 min)

Know what Module Federation shares between applications, and how.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/module-federation) (~2 min) — read both versions: shared modules and remote modules in 2021, and independence from webpack in 2025.
- [ ] **~10 min** · Read: [Introduction](https://module-federation.io/guide/start/index.html) (Module Federation docs, ~3 min) — what Module Federation is: runtime sharing of code between independently deployed applications.

## Level 2 — Federate two apps (~50 min)

Build a host that loads a component from a separately deployed remote.

- [ ] **~50 min** · **Do:** Follow the [Quick Start Guide](https://module-federation.io/guide/start/quick-start.html) (Module Federation docs) to create a host application and a remote one, with the bundler you prefer. Load a component from the remote into the host, and share React between them as a singleton. Then change the remote, rebuild only the remote, and reload the host. Done when the host shows the new version without being rebuilt, and you can see in the network tab that React loads only once.

## Wrap-up

This plan covers it. For server-side rendering with Module Federation, see [[Modern.js]].

The 2021 blip mentions import maps as an alternative that might become a W3C standard. I left them out, since they have their own blip, [[Import maps for micro frontends]].

## Review the blip

- [ ] **~5 min** · Re-read [Module Federation](https://www.thoughtworks.com/radar/languages-and-frameworks/module-federation) now that you know the topic.

## Related blips

- **[[Rspack]]**: one of the bundlers that Module Federation 2.0 supports.
- **[[Vite]]**: another bundler that Module Federation 2.0 supports.
