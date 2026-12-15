- **Blip:** [Node overload](https://www.thoughtworks.com/radar/languages-and-frameworks/node-overload)
- **Time:** ~30 minutes
- **Radar edition:** May 2020, October 2020 and April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Caution
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[Node.js]], including its explanation of why CPU-heavy work blocks the event loop, and on [[Polyglot programming]].

---

## Current state (late 2026)

"Node overload" is the Radar's name for choosing Node.js by default, without weighing alternatives. The two usual reasons don't hold up, the Radar argues: using one language across front end and back end matters less than picking the right tool for each part, and Node's performance edge in I/O-heavy work disappeared once other platforms got good non-blocking frameworks. Node was also never good at CPU-heavy work. The Radar first warned about it in 2020, and repeated the warning in April 2025, adding that data-heavy workloads are now another weak spot. Node is still one of the most used server platforms, and newer JavaScript runtimes like [[Deno]] and [[Bun]] haven't changed the argument: they're still JavaScript on the server, with the same trade-offs.

## Level 1 — The argument (~10 min)

Know why the Radar warns against defaulting to Node.js.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/node-overload) (~4 min for all versions) — read the 2020 versions for the two reasons people choose Node, then the 2025 one for what changed.

## Level 2 — Check a decision (~15 min)

Apply the blip to a real technology choice.

- [ ] **~15 min** · **Do:** Pick a service you know that runs on Node.js, or one you're about to build. Write down why Node was chosen, and classify its workload: I/O-heavy, CPU-heavy or data-heavy. Then name one alternative platform, and what it would gain or lose for that service, including the team's skills. Done when you can say whether Node was a deliberate choice or a default, and whether it fits the workload.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Node overload](https://www.thoughtworks.com/radar/languages-and-frameworks/node-overload) now that you know the topic.

## Related blips

- **[[Polyglot programming]]**: the approach the Radar advocates instead of a single-language stack.
