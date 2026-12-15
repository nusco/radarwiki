- **Blip:** [Deno](https://www.thoughtworks.com/radar/platforms/deno)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** April 2019 and April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[Node.js]], including its plan's talk where Ryan Dahl introduced Deno. The exercise needs an existing Node.js project, or a small one you can write.

---

## Current state (late 2026)

Ryan Dahl, the creator of Node.js, announced Deno in 2018 to fix what he regretted about Node: it's secure by default (a script can't touch the network or the disk unless you allow it), runs TypeScript natively, and comes with its own formatter, linter and test runner. Early Deno couldn't run most npm packages, which kept adoption low. [Deno 2](https://deno.com/blog/v2.0) (October 2024) changed that, with near-complete compatibility with Node.js and npm, long-term support releases and a stable standard library, and its team also launched JSR, a registry for TypeScript-first packages. It competes with Node.js, which has added native TypeScript support of its own, and with [[Bun]], which bets on speed. Deno's company, Deno Land, also runs Deno Deploy, a hosting platform.

## Level 1 — What changed with Deno 2 (~25 min)

Know what Deno offers, and why version 2 mattered.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/deno) (~2 min) — read both versions: Dahl's fixes in 2019, and backward compatibility in 2025, with the warning about avoiding polyglot programming.
- [ ] **~20 min** · Read: [Announcing Deno 2](https://deno.com/blog/v2.0) (Deno, Oct 2024, ~10 min) — the release that made Deno compatible with Node and npm. Read the sections on backward compatibility, the standard library and JSR, and skim the rest.

## Level 2 — Run Node code on Deno (~40 min)

Find out how much of your Node.js work runs on Deno.

- [ ] **~40 min** · **Do:** Install Deno, following [Get started with Deno](https://docs.deno.com/runtime/) (Deno docs). Take a small Node.js project, and run its entry point and tests with Deno, using [Node and npm Compatibility](https://docs.deno.com/runtime/fundamentals/node/) (Deno docs) when something breaks. Notice the permission prompts. Then try Deno's built-in tools on it: `deno fmt`, `deno lint` and `deno test`. Done when you can say what it took to run the project, and whether Deno's tools could replace the ones in your `package.json`.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Deno](https://www.thoughtworks.com/radar/platforms/deno) now that you know the topic.

## Related blips

- **[[Node.js]]**: the runtime Deno was created to improve on, and with which Deno 2 is now compatible.
- **[[Polyglot programming]]**: the blip cautions against choosing a platform just to avoid it.
