- **Blip:** [Node.js](https://www.thoughtworks.com/radar/platforms/node-js)
- **Time:** ~2.5 hours
- **Radar edition:** January 2011 to January 2014 (six editions)
- **Quadrant:** Platforms
- **Ring:** Adopt
- **Updated:** 2026-12-09
- **Status:** #undone

This plan assumes that you can write some JavaScript, and builds on [[JavaScript as a first class language]]. You'll need Node.js installed for the exercise.

---

## Current state (late 2026)

Ryan Dahl presented Node.js in 2009: JavaScript on the server, on Google's V8 engine, with an event loop that never waits for I/O. npm, its package manager, arrived a year later and became the largest package registry in the world. Node made JavaScript a language for the whole stack, and today it runs servers, build tools, command-line tools and most front-end tooling, including the coding agents that many developers use. Its history had some drama: a community fork, io.js, split off in 2014 and merged back in 2015, and Node is now run by the OpenJS Foundation. In 2018, Dahl started Deno to fix what he saw as Node's mistakes, and Bun (2022) competes on speed. Node answered by adopting many of their ideas: built-in test runner, fetch, permissions, and since 2025, running TypeScript files directly.

## Level 1 — What it is (~25 min)

JavaScript outside the browser, built around non-blocking I/O.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/node-js) (~2 min) — read the October 2012 and January 2014 versions. Note why the Radar thinks the event-driven model suits servers.
- [ ] **~20 min** · Read: [Introduction to Node.js](https://nodejs.org/learn/getting-started/introduction-to-nodejs) (Node.js docs, ~5 min) — a minimal web server, and why a single process can serve many requests at once.

## Level 2 — The event loop (~1 hour)

How Node handles many requests on one thread, and how one bad callback can stop them all.

- [ ] **~25 min** · Read: [Don't Block the Event Loop (or the Worker Pool)](https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop) (Node.js docs, ~6 min for the first part) — read from the start through "How does Node.js decide what code to run next?", then the first example of "Don't block the Event Loop". Skim the rest.
- [ ] **~35 min** · **Do:** Write a small Node.js HTTP server with two routes: `/slow-io` waits five seconds with `setTimeout` before answering, and `/slow-cpu` runs a loop that keeps the CPU busy for five seconds. Call each route twice at the same time, for example from two terminals with `curl`, and time the answers. Done when you can explain why the two routes behave differently, and how you'd fix `/slow-cpu`.

## Level 3 — Lessons from its creator (~1 hour 15 min)

What Node got wrong, according to the person who built it.

- [ ] **~1 hour 15 min** · Watch: [10 Things I Regret About Node.js](https://www.youtube.com/watch?v=M3BM9TB-8yA) (Ryan Dahl, JSConf EU, Jun 2018, 26 min) — Dahl lists his design mistakes, from dropping promises to the security model and `node_modules`, and introduces Deno. Note which of them Node has fixed since.

## Wrap-up

This plan covers Node.js for a generalist. Its competitors have their own blips, such as [[Bun]] and [[Deno]].

## Review the blip

- [ ] **~5 min** · Re-read [Node.js](https://www.thoughtworks.com/radar/platforms/node-js) now that you know the topic.

## Related blips

- **[[JavaScript as a first class language]]**: the blip that asked teams to treat JavaScript as a real language, which Node.js brought to the server.
- **[[SASS, SCSS, LESS, and Stylus]]**: the January 2014 version suggests Node.js for development tasks such as compiling SASS and LESS.
- **[[Deno]]**: the runtime that Node's creator started to fix its design mistakes.
- **[[Bun]]**: a faster JavaScript runtime that aims to replace Node.js.
