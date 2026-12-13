- **Blip:** [TanStack Start](https://www.thoughtworks.com/radar/languages-and-frameworks/tanstack-start)
- **Time:** ~1 hour
- **Radar edition:** April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know [[React JS]] and TypeScript.

---

## Current state (late 2026)

TanStack is Tanner Linsley's family of popular libraries for web apps, like TanStack Query for data fetching and TanStack Router for type-safe routing. TanStack Start builds a full-stack framework on the router, for React and Solid: server-side rendering, server functions and data loading, with types checked end to end, from the server to the links in your pages. The April 2026 Radar put it in Assess as an alternative to [[Next.js]], with more explicit configuration and fewer hidden conventions, so behavior is easier to predict. It's younger than Next.js, with a smaller ecosystem. It isn't in the November 2026 Radar.

## Level 1 — What it is (~25 min)

Know what TanStack Start offers, and how it differs from Next.js.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/tanstack-start) (~1 min) — end-to-end type safety, explicit configuration, and the comparison with Next.js.
- [ ] **~10 min** · Read: [TanStack Start Overview](https://tanstack.com/start/latest/docs/framework/react/overview) (TanStack docs, ~2 min) — what the framework includes, and what it builds on.
- [ ] **~10 min** · Read: [Comparison](https://tanstack.com/start/latest/docs/framework/react/comparison) (TanStack docs, ~3 min) — TanStack Start next to Next.js and React Router. It's written by TanStack, so read it for the differences in approach, not for the verdict.

## Level 2 — Build with it (~35 min)

Build a small app, and see what type safety across the stack catches.

- [ ] **~35 min** · **Do:** Follow [Getting Started](https://tanstack.com/start/latest/docs/framework/react/getting-started) (TanStack docs) to create a project. Add a route that loads data through a server function, and a link to it with a parameter. Then rename the parameter, or change the shape of the data on the server, and see where the type checker complains. Done when you can say what this would have caught in a framework you know.

## Wrap-up

This plan covers it for a generalist. If you're choosing a React framework for a new project, compare it with Next.js on one real page before you decide.

## Review the blip

- [ ] **~5 min** · Re-read [TanStack Start](https://www.thoughtworks.com/radar/languages-and-frameworks/tanstack-start) now that you know the topic.

## Related blips

- **[[Next.js]]**: the established full-stack React framework that TanStack Start is compared with.
