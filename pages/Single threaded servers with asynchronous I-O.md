- **Blip:** [Single threaded servers with asynchronous I/O](https://www.thoughtworks.com/radar/platforms/single-threaded-servers-with-asynchronous-i-o)
- **Time:** ~30 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This is a quick plan, because [[Node.js]] already covers the event loop in depth, with an exercise. It builds on that plan.

---

## Current state (late 2026)

A traditional server gives each connection its own thread, which sits idle while it waits for the disk or the network. With many open connections, the threads use up memory long before they use up the CPU. In 1999, Dan Kegel called this the "C10K problem": how to serve ten thousand clients at once. The answer was a single thread that handles many connections, and never waits: it starts each I/O operation and moves on, and an event loop picks up the results. Nginx (2004) and Node.js (2009) made the approach popular, and it became standard. Languages then made it easier to write: async/await syntax spread from C# to JavaScript, Python and Rust, and Go and Java's virtual threads (2023) let developers write blocking-style code that runs on a few threads underneath.

## Level 1 — Ten thousand connections (~30 min)

The problem that made event loops necessary.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/single-threaded-servers-with-asynchronous-i-o) (~2 min) — the October 2012 version. Note the three implementations it names.
- [ ] **~25 min** · Read: [The C10K problem](http://www.kegel.com/c10k.html) (Dan Kegel, 1999, updated until 2011, ~8 min for the sections) — the page that named the problem. Read the introduction and the overview of I/O strategies, up to the first detailed strategy. Skim the rest, a long, dated catalog of operating system calls, to get a feel for how much effort the problem took.

## Wrap-up

This plan covers it. The best-known example of the approach is covered in [[Node.js]], with an exercise that shows what happens when the single thread blocks.

## Review the blip

- [ ] **~5 min** · Re-read [Single threaded servers with asynchronous I/O](https://www.thoughtworks.com/radar/platforms/single-threaded-servers-with-asynchronous-i-o) now that you know the topic.

## Related blips

- **[[Node.js]]**: the blip's first example of a single-threaded server with asynchronous I/O.
- **[[Mechanical sympathy]]**: another blip from the same edition about getting more out of the hardware.
- **[[Vert.x]]**: a later blip on an event-driven platform for the JVM, built on the same model.
