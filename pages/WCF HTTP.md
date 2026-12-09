- **Blip:** [WCF HTTP](https://www.thoughtworks.com/radar/tools/wcf-http)
- **Time:** ~15 minutes
- **Radar edition:** January 2011
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-09
- **Status:** #undone

WCF HTTP was merged into another framework a year after the blip, so this is a quick historical plan. It builds on [[ASP]], which covers the ASP.NET side of the story.

---

## Current state (late 2026)

Windows Communication Foundation (WCF, 2006) was Microsoft's framework for services, built around SOAP and the WS-* standards. As REST spread, the WCF team kept adding HTTP support, ending with a new API that it developed in the open on CodePlex, Microsoft's open-source hosting site. That's the API the Radar liked. Meanwhile, the ASP.NET MVC team had its own simple way to return JSON from a controller. In February 2012, Microsoft merged the two into ASP.NET Web API, and in 2016 that became part of ASP.NET Core, where minimal APIs (2021) are now the lightest way to write an HTTP service. WCF itself never moved to modern .NET; a community project, CoreWCF, keeps it alive for old services. The blip's other point came true too: since 2014, .NET has been developed in the open, on GitHub.

## Level 1 — HTTP comes to .NET (~15 min)

What happened to the API the Radar liked.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/wcf-http) (~2 min) — note why the Radar cares about the way the project is developed, not just about the API.
- [ ] **~10 min** · Read: [ASP.NET Web API](https://learn.microsoft.com/en-us/archive/blogs/bryang/asp-net-web-api) (Microsoft, Feb 2012, ~3 min) — the announcement that ended WCF HTTP: why Microsoft had too many ways to do REST, and how it merged them.

## Wrap-up

This plan covers it. Microsoft's open-source turn is covered in [[dotNET Core|.NET Core]].

## Review the blip

- [ ] **~5 min** · Re-read [WCF HTTP](https://www.thoughtworks.com/radar/tools/wcf-http) now that you know the topic.

## Related blips

- **[[WS-star|WS-*]]**: the SOAP standards that WCF was built around, and that HTTP-first APIs replaced.
- **[[ASP]]**: ASP.NET MVC, the framework that WCF HTTP was merged with.
- **[[Nancy]]**: a community-built .NET web framework for HTTP services, from the same years.
