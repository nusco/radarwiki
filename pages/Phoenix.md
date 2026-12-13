- **Blip:** [Phoenix](https://www.thoughtworks.com/radar/languages-and-frameworks/phoenix)
- **Time:** ~1 hour 35 minutes
- **Radar edition:** November 2016, March 2017 and November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know a server-side web framework like Rails or Django. Knowing some [[Elixir]] helps, but the exercise works without it.

---

## Current state (late 2026)

Phoenix, created by Chris McCord and first released in 2014, is the main web framework for Elixir: it brings the productivity of Ruby on Rails to a functional language running on the Erlang virtual machine, which handles huge numbers of concurrent connections. Its standout feature is LiveView, which reached 1.0 in December 2024: rich, real-time interfaces rendered on the server and kept in sync with the browser over a WebSocket, with components and state management similar to React or Vue, and little or no JavaScript. The Radar put Phoenix in Trial in 2016 and again in November 2025, highlighting LiveView. Its ecosystem is smaller than those of mainstream frameworks, but steady. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what Phoenix is, and where it comes from.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/phoenix) (~3 min for all versions) — the older versions for Phoenix itself, the 2025 version for LiveView.
- [ ] **~10 min** · Read: [Overview](https://hexdocs.pm/phoenix/overview.html) (Phoenix docs, ~2 min) — what Phoenix is made of, and what it's built on.

## Level 2 — LiveView (~40 min)

Explain how LiveView builds interactive interfaces from the server.

- [ ] **~40 min** · Read: [Phoenix LiveView 1.0.0 is here!](https://phoenixframework.org/blog/phoenix-liveview-1.0-released) (Chris McCord, Dec 2024, ~15 min) — the creator on why server-rendered, stateful interfaces work, with examples of components and real-time updates.

## Level 3 — Build an app (~40 min)

Generate a Phoenix app, and change a live view.

- [ ] **~40 min** · **Do:** Follow [Up and Running](https://hexdocs.pm/phoenix/up_and_running.html) (Phoenix docs) to create an app. Then generate a resource with `mix phx.gen.live`, open its pages in two browser windows, and add a small real-time feature, like a counter shared by both windows. Done when you can say how much JavaScript you wrote, and how that compares with building the same thing in your usual stack.

## Wrap-up

This plan covers it for a generalist. Other ways to build interfaces from server-rendered HTML are covered in [[htmx]] and [[Hotwire]].

## Review the blip

- [ ] **~5 min** · Re-read [Phoenix](https://www.thoughtworks.com/radar/languages-and-frameworks/phoenix) now that you know the topic.

## Related blips

- **[[Elixir]]**: the language Phoenix is written in, and takes its speed and concurrency from.
- **[[htmx]]**: another HTML-over-the-wire approach, which swaps HTML fragments instead of using components.
- **[[Hotwire]]**: Rails' HTML-over-the-wire approach, similar to LiveView.
- **[[React JS]]**: LiveView's LiveComponents offer composition and state management similar to React's.
- **[[Vue.js]]**: another frontend framework whose component model LiveView's resembles.
