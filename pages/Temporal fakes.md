- **Blip:** [Temporal fakes](https://www.thoughtworks.com/radar/techniques/temporal-fakes)
- **Time:** ~55 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what mocks and stubs are in automated tests.

---

## Current state (late 2026)

Simulators of real systems are old news in IoT and industrial software, where you can't break a factory to test an alarm. What's new is the cost: in 2026, coding agents made it cheap to build a fake that keeps state and evolves over time, like a GPU that heats up and throttles, instead of a mock that returns canned answers. The April 2026 blip describes one team that tested a GPU data center's observability stack this way, with an agent that injected failures through an MCP server. The risk is a fake that drifts from the real system and gives false confidence. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Tell a temporal fake apart from a mock or a stub.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/temporal-fakes) (~2 min) — the GPU data center example: fakes with state machines, failure scenarios with intensity and duration, and an agent that injects them and checks the results.
- [ ] **~10 min** · Read: [Test Double](https://martinfowler.com/bliki/TestDouble.html) (Martin Fowler, 2006, ~1 min) — the classic vocabulary: dummies, fakes, stubs, spies and mocks. A temporal fake is a fake in this sense, a working implementation, with one addition: it changes over time.

## Level 2 — Build one (~40 min)

Build a small stateful fake of an external system, and use it to test a failure you can't easily trigger for real.

- [ ] **~40 min** · **Do:** Pick an external system that your code or your monitoring depends on, like a payment provider, a message queue or a sensor. With your coding agent, build a fake of it as a small service with a state machine: normal operation, and at least one failure that develops over time, like latency that slowly rises or a queue that backs up. Add a way to trigger the failure with a configurable intensity and duration. Then use it to check that your code, or your alerts, react the way you expect. Finally, write down how you'd know if the fake drifted from the real system.

## Wrap-up

This plan covers it. Fakes like these are only as good as their fidelity, so the technique pays off when the real system is expensive or dangerous to test against.

## Review the blip

- [ ] **~5 min** · Re-read [Temporal fakes](https://www.thoughtworks.com/radar/techniques/temporal-fakes) now that you know the topic.

## Related blips

- **[[Model Context Protocol (MCP)]]**: an MCP server let the agent inject failure scenarios into the fakes and verify the results.
- **[[Go language]]**: the language the team used to build its hardware fakes.
- **[[NVIDIA DCGM Exporter]]**: one of the GPU monitoring components the team faked to test its observability stack.
