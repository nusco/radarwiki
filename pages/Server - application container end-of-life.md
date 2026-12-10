- **Blip:** [Server / application container end-of-life](https://www.thoughtworks.com/radar/techniques/server-application-container-end-of-life)
- **Time:** ~1 hour
- **Radar edition:** March 2012
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[App containers]].

---

## Current state (late 2026)

In the 2000s, Java applications were deployed into big application servers, such as WebSphere, WebLogic or JBoss, which ran many applications on shared hardware and provided services like transactions and messaging. The blip asked organizations to question them: once each application runs on its own machine or virtual machine, the shared server only adds complexity. The industry agreed. Frameworks like Spring Boot and Dropwizard package the application with an embedded server into a single executable file, and Docker and Kubernetes took over the job of running many applications on shared hardware. Application servers live on in legacy systems, and Jakarta EE, the successor of Java EE, now also offers lightweight runtimes that run one application each.

## Level 1 — Why the shared server lost (~1 hour)

The arguments against application servers, from a Java veteran.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/server-application-container-end-of-life) (~1 min) — note the historical reason it gives for application servers: memory was expensive.
- [ ] **~55 min** · Listen: [Eberhard Wolff on the Death of Java Application Servers](https://www.infoq.com/interviews/eberhard-wolff-java-app-servers) (Eberhard Wolff, InfoQ, Jan 2015, 17 min) — a well-known Java consultant, who wrote the first German book on Spring, explains why he thinks application servers are no longer needed, and what replaces each of their jobs.

## Wrap-up

This plan covers it. The alternative, an application that brings its own server, is covered in [[Embedded servlet containers]].

## Review the blip

- [ ] **~5 min** · Re-read [Server / application container end-of-life](https://www.thoughtworks.com/radar/techniques/server-application-container-end-of-life) now that you know the topic.

## Related blips

- **[[Embedded servlet containers]]**: the alternative that the same edition recommended: embed the server in the application.
- **[[App containers]]**: the earlier blip on lightweight alternatives to full application servers.
- **[[Application Servers]]**: a later blip that put application servers on Hold.
