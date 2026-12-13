- **Blip:** [Sprites](https://www.thoughtworks.com/radar/platforms/sprites)
- **Time:** ~50 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know why coding agents need a sandbox, as covered in [[Agent sandboxing]].

---

## Current state (late 2026)

Most agent sandboxes are ephemeral: they start clean for a task and are thrown away afterwards. In January 2026, Fly.io launched Sprites with the opposite argument: give an agent a persistent Linux computer, and checkpoint and restore its whole state, so you can roll back not just the code but everything the agent installed or changed. The April 2026 Radar put it in Assess, as the stateful end of the spectrum of sandboxes, next to ephemeral ones like [[Dev Containers]]. Whether persistent or ephemeral is better depends on a team's priorities for security, cost and continuity. It isn't in the November 2026 Radar.

## Level 1 — The argument (~20 min)

Explain why Fly.io thinks ephemeral sandboxes are the wrong default.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/sprites) (~1 min) — persistent environments with checkpoint and restore, and what they recover that Git can't.
- [ ] **~15 min** · Read: [Code And Let Live](https://fly.io/blog/code-and-let-live/) (Kurt Mackey, Fly.io, Jan 2026, ~7 min) — the launch post, by Fly.io's CEO: "ephemeral sandboxes are obsolete". It's opinionated, and it's selling a product, so weigh the argument against what you know about ephemeral sandboxes.

## Level 2 — Try it (~30 min)

Let an agent wreck a sandbox, and roll it back.

- [ ] **~30 min** · **Do:** Following the [Sprites docs](https://docs.fly.io/sprites), create a Sprite, install a coding agent in it, and set up a small project. Take a checkpoint. Then ask the agent for something likely to go wrong, like upgrading every dependency at once, and restore the checkpoint afterwards. Done when you can say whether checkpoints would change how much freedom you give your agent, compared with a throwaway container.

## Wrap-up

This plan covers it. The trade-off between persistent and ephemeral sandboxes is discussed in [[Sandboxed execution for coding agents]].

## Review the blip

- [ ] **~5 min** · Re-read [Sprites](https://www.thoughtworks.com/radar/platforms/sprites) now that you know the topic.

## Related blips

- **[[Sandboxed execution for coding agents]]**: the technique Sprites supports, at the persistent end of the spectrum.
- **[[Dev Containers]]**: the ephemeral alternative the blip compares Sprites with.
