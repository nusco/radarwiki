- **Blip:** [Sandboxed execution for coding agents](https://www.thoughtworks.com/radar/techniques/sandboxed-execution-for-coding-agents)
- **Time:** ~35 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan builds on [[Agent sandboxing]], which covers why agents need a sandbox and how one works.

A short plan, because its successor blip covers the technique in depth. This plan only adds what's specific to this blip: its map of tools, and what makes a sandbox practical to work in.

---

## Current state (late 2026)

In April 2026 the Radar called sandboxing a sensible default for coding agents, and listed the options of the time. Seven months later, the November 2026 Radar replaced this blip with [[Agent sandboxing]], which widens it to all agents and moves it to Adopt. The tools in this blip are still current, and the questions it raises, like ephemeral versus persistent sandboxes, haven't gone away.

## Level 1 — The landscape (~15 min)

Place the main sandboxing options on a spectrum, from built-in modes to microVMs.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/sandboxed-execution-for-coding-agents) (~2 min) — note the spectrum of options, and the practical requirements in the last paragraph.
- [ ] **~10 min** · Skim: [Shuru](https://github.com/superhq-ai/shuru) (README) — one end of the spectrum the blip describes: a local microVM that boots fresh for each run and throws everything away afterwards. Compare it with [Bubblewrap](https://github.com/containers/bubblewrap) (README), the lightweight Linux namespaces that some agents' built-in sandboxes use. You don't need to install either.

## Level 2 — A sandbox you can work in (~20 min)

Decide what a sandbox needs to be productive, not just safe.

- [ ] **~20 min** · **Do:** Write down the requirements for a sandbox you'd actually use with your coding agent every day. Cover the blip's list: what the build and tests need, how the agent authenticates with GitHub and the model provider without seeing your credentials, which ports you need to forward, and how much CPU and memory it needs. Then decide: ephemeral by default (safer, cheaper to reason about) or persistent (you can resume a session)? Write one line on why.

## Wrap-up

This plan covers what's specific to this blip. The technique as a whole is covered in [[Agent sandboxing]]. Two of the tools the blip mentions have their own plans: [[Dev Containers]] and [[Sprites]].

## Review the blip

- [ ] **~5 min** · Re-read [Sandboxed execution for coding agents](https://www.thoughtworks.com/radar/techniques/sandboxed-execution-for-coding-agents) now that you know the topic.

## Related blips

- **[[Dev Containers]]**: familiar container-based isolation, at one end of the spectrum of sandboxing options.
- **[[Sprites]]**: stateful sandboxes with checkpoint and restore, for teams that prefer persistent environments.
