- **Blip:** [App containers](https://www.thoughtworks.com/radar/platforms/app-containers)
- **Time:** ~20 minutes
- **Radar edition:** August 2010 and January 2011
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-09
- **Status:** #undone

The Radar never described this blip, so this is a quick plan built on the later blips that made its point explicit. It assumes that you know roughly what a web server does.

---

## Current state (late 2026)

The blip appeared "for visibility", without a description, so the Radar never said exactly what it meant by "app containers". In 2010, the term usually meant the software that hosts and runs web applications, especially in Java: servlet containers like Tomcat and Jetty, and full application servers like JBoss and WebSphere, into which you deployed your application as a package. Over the next years, the Radar took a clear position on them. In 2012, it recommended embedding a light server like Jetty inside each application, instead of deploying applications into a shared container, and by 2015 it put traditional application servers on Hold. The industry went the same way: frameworks like Spring Boot (2014) ship applications with their own embedded server, and today "container" mostly means a Docker container, which packages the whole application with everything it needs.

## Level 1 — From containers to self-contained apps (~20 min)

Why applications stopped living inside a shared server.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/app-containers) (~1 min) — it only says that the platform was included for visibility.
- [ ] **~5 min** · Read: [Embedded servlet containers](https://www.thoughtworks.com/radar/tools/embedded-servlet-containers) (Thoughtworks Radar, ~2 min) — read the March 2012 version: the advantages of embedding the container in the application.
- [ ] **~5 min** · Read: [Application Servers](https://www.thoughtworks.com/radar/platforms/application-servers) (Thoughtworks Radar, ~1 min) — the April 2016 version, which explains why the Radar put application servers on Hold.
- [ ] **~5 min** · Read: [Port binding](https://12factor.net/port-binding) (The Twelve-Factor App, ~1 min) — the same idea as a general rule: an application exports HTTP by itself, instead of running inside a web server.

## Wrap-up

This plan covers it. The rest of the twelve factors are in [[Heroku]].

## Review the blip

- [ ] **~5 min** · Re-read [App containers](https://www.thoughtworks.com/radar/platforms/app-containers) now that you know the topic.

## Related blips

- **[[Embedded servlet containers]]**: the later blip that recommended embedding the container in the application.
- **[[Application Servers]]**: the later blip that put traditional application servers on Hold.
- **[[Docker]]**: the kind of container that took over the word.
