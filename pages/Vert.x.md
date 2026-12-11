- **Blip:** [Vert.x](https://www.thoughtworks.com/radar/platforms/vert-x)
- **Time:** ~25 minutes
- **Radar edition:** October 2012
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan. It builds on [[Single threaded servers with asynchronous I-O|Single threaded servers with asynchronous I/O]] and [[Node.js]], which cover the event-driven model that Vert.x brings to the JVM.

---

## Current state (late 2026)

Vert.x (2011), started by Tim Fox at VMware, brought Node.js's event-driven model to the JVM, and let you write code in several JVM languages. A dispute over the project's ownership in 2013 ended with Vert.x moving to the Eclipse Foundation, and Red Hat became its main sponsor. Vert.x is still actively developed, and it found a solid place as the engine under other frameworks: Red Hat's Quarkus is built on it. Reactive programming on the JVM went mainstream with Spring WebFlux and others, and then, with Java 21's virtual threads, the JVM got a way to write simple blocking code that scales almost as well, which reduced the need for the event-driven style.

## Level 1 — Node.js on the JVM (~25 min)

What Vert.x offers, compared with Node.js.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/vert-x) (~1 min). Note how it compares Vert.x with Node.js.
- [ ] **~20 min** · Skim: [Get started](https://vertx.io/docs/) (Vert.x docs, ~5 min) — the overview of the toolkit and its modules. Compare it with a Node.js server: what's the same, and what does the JVM add?

## Wrap-up

This plan covers it. A framework built on Vert.x has its own blip, [[Quarkus]].

## Review the blip

- [ ] **~5 min** · Re-read [Vert.x](https://www.thoughtworks.com/radar/platforms/vert-x) now that you know the topic.

## Related blips

- **[[Node.js]]**: the platform that Vert.x is compared with in the blip.
- **[[Single threaded servers with asynchronous I-O|Single threaded servers with asynchronous I/O]]**: the event-driven model that Vert.x is built on.
- **[[Quarkus]]**: a later Java framework built on Vert.x.
