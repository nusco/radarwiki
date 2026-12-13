- **Blip:** [E2B](https://www.thoughtworks.com/radar/tools/e2b)
- **Time:** ~50 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know why agents need a sandbox, as covered in [[Agent sandboxing]], and that you can write Python or TypeScript.

---

## Current state (late 2026)

When an agent writes code and needs to run it, for data analysis or to check its own work, the code has to run somewhere it can't do harm. E2B, an open-source project with a hosted cloud service, provides that: sandboxes that start in a fraction of a second, built on Firecracker microVMs (the technology behind AWS Lambda), controlled through an SDK. The November 2025 Radar put it in Assess for teams building agents that execute code. It's one of several sandbox services for agents, next to options like [[Sprites]] and the built-in sandboxes of coding agents. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what E2B provides, and why microVMs make good sandboxes.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/e2b) (~1 min) — secure, isolated sandboxes in the cloud, built on Firecracker.
- [ ] **~10 min** · Skim: [Firecracker](https://firecracker-microvm.github.io/) (project site) — what a microVM is: the isolation of a virtual machine with the speed and size of a container.

## Level 2 — Run an agent's code (~35 min)

Let an LLM write code and run it in a sandbox.

- [ ] **~35 min** · **Do:** Follow the [quickstart](https://docs.e2b.dev/quickstart) (E2B docs) to start a sandbox from Python or TypeScript and run code in it. Then ask an LLM to write a short data analysis, like summarizing a CSV, and run its code in the sandbox instead of on your machine. Try something it shouldn't do, like reading your home directory, and see what it can reach. Done when the LLM's code runs end to end in the sandbox, and you know what it can and can't touch.

## Wrap-up

This plan covers it. If you'd rather keep sandboxes on your own machines, the options are covered in [[Sandboxed execution for coding agents]].

## Review the blip

- [ ] **~5 min** · Re-read [E2B](https://www.thoughtworks.com/radar/tools/e2b) now that you know the topic.

## Related blips

- **[[Agent sandboxing]]**: the technique that sandboxes like E2B implement.
- **[[Sprites]]**: another sandbox service for agents, with persistent state instead of throwaway environments.
