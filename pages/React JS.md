- **Blip:** [React JS](https://www.thoughtworks.com/radar/languages-and-frameworks/react-js)
- **Time:** ~2 hours 50 minutes
- **Radar edition:** January 2015 to November 2016 (five editions) and April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know JavaScript and the basics of web development.

A long plan for a single framework, because React has been the default choice for web UIs for a decade.

---

## Current state (late 2026)

Facebook open-sourced React in 2013, and its idea, UI as a function of state with one-way data flow, won: the Radar made it its default JavaScript UI framework in 2016. Ten years later, the April 2026 Radar revisited it for two reasons. React 19 (December 2024) and the stable React Compiler (October 2025) removed much of the performance boilerplate, like manual memoization. And in 2025 React moved to the new React Foundation under the Linux Foundation, with Amazon, Microsoft, Vercel and others joining Meta, which eases worries about its future. It isn't in the November 2026 Radar.

## Level 1 — The idea (~1 hour 5 min)

Explain why React's model was different, and how to think in components.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/react-js) (~5 min for all versions) — read the April 2026 version, then skim the 2015 ones to see how new the idea once seemed.
- [ ] **~1 hour** · Watch: [React: Rethinking best practices](https://www.youtube.com/watch?v=x7cQ3mrcKaY) (Pete Hunt, JSConf EU, 2013, 30 min) — the early talk that explained React's controversial choices, like mixing markup and code and re-rendering everything. It's old, but it's the clearest account of the "why".

## Level 2 — Build with it (~1 hour 15 min)

Break a UI into components, and manage its state.

- [ ] **~25 min** · Read: [Thinking in React](https://react.dev/learn/thinking-in-react) (React docs, ~8 min) — the official method: break a UI into components, find the minimal state, and decide where it lives.
- [ ] **~50 min** · **Do:** Follow the first parts of [Tutorial: Tic-Tac-Toe](https://react.dev/learn/tutorial-tic-tac-toe) (React docs) up to "Completing the game", typing the code yourself. Done when you can say why the state was lifted from the squares to the board.

## Level 3 — What's new (~30 min)

Know what React 19 and the compiler changed.

- [ ] **~15 min** · Skim: [React v19](https://react.dev/blog/2024/12/05/react-19) (React team, Dec 2024) — read the sections on Actions, `useActionState` and `useOptimistic`, which the blip mentions.
- [ ] **~15 min** · Read: [React Compiler v1.0](https://react.dev/blog/2025/10/07/react-compiler-1) (React team, Oct 2025, ~6 min) — automatic memoization at build time, and why `useMemo` and `useCallback` become escape hatches.

## Wrap-up

This plan covers the core of React. For full applications, the next step is a framework built on it, such as [[Next.js]], or a build tool like [[Vite]]. The foundation's announcement is in [Introducing the React Foundation](https://react.dev/blog/2025/10/07/introducing-the-react-foundation).

## Review the blip

- [ ] **~5 min** · Re-read [React JS](https://www.thoughtworks.com/radar/languages-and-frameworks/react-js) now that you know the topic.

## Related blips

- **[[Vite]]**: a build tool that supports the React Compiler.
- **[[Next.js]]**: a full-stack React framework that also supports the compiler.
