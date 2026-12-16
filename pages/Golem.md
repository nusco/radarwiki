- **Blip:** [Golem](https://www.thoughtworks.com/radar/platforms/golem)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** October 2024
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[Temporal]], which introduces durable execution.

---

## Current state (late 2026)

Durable execution means that a program survives crashes: its progress is recorded, so after a failure it resumes where it was, instead of starting over or leaving work half done. [[Temporal]] made the idea popular with workflows written in ordinary code. Golem, an open-source platform from Ziverge, the company behind the Scala library ZIO, takes a different route: each component runs in a lightweight WebAssembly sandbox, so it can be written in several languages, and Golem makes its whole execution durable, not just designated workflow steps. Since the blip, Golem has repositioned itself as "the durable runtime for AI agents", since long-running agents are the obvious case for surviving crashes. It's young, but under active development, with version 1.6 out.

## Level 1 — What it is (~30 min)

Know how Golem makes execution durable, and how it differs from Temporal.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/golem) (~1 min) — durable computing, long-running sagas and agents, WebAssembly components, and the comparison with Temporal.
- [ ] **~25 min** · Read: [Durable execution](https://learn.golem.cloud/v1.6/concepts/durable-execution) (Golem docs, ~8 min for the first sections) — how Golem records what an agent does, and replays it after a failure. Skim [How Golem compares](https://learn.golem.cloud/v1.6/comparison) (Golem docs) for the differences with Temporal and similar platforms.

## Level 2 — Crash an agent (~35 min)

Run a durable agent, kill it, and watch it continue.

- [ ] **~35 min** · **Do:** Follow the [Quickstart](https://learn.golem.cloud/v1.6/quickstart) (Golem docs) to install Golem, create a small agent and run it locally. Give it some state, such as a counter or a list, then stop the server abruptly and restart it. Done when the agent continues with its state intact, and you can say what you'd have had to build yourself to get the same result.

## Wrap-up

This plan covers it. Other durable execution platforms have their own plans: [[Temporal]] and [[Restate]]. Why agents need durability is covered in [[Ignoring durability in agent workflows]].

## Review the blip

- [ ] **~5 min** · Re-read [Golem](https://www.thoughtworks.com/radar/platforms/golem) now that you know the topic.

## Related blips

- **[[Temporal]]**: a durable execution platform that the Radar evaluated earlier for similar purposes.
- **[[WebAssembly]]**: the technology Golem uses to run components written in different languages.
