- **Blip:** [Hoppscotch](https://www.thoughtworks.com/radar/tools/hoppscotch)
- **Time:** ~40 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you've used an API client, like Postman or curl.

---

## Current state (late 2026)

API clients like Postman grew into large platforms with cloud accounts and team workspaces, which made some teams uneasy about where their requests, tokens and test data end up. Hoppscotch is a lightweight open-source alternative for HTTP, GraphQL and WebSocket APIs, with web, desktop and command-line clients. It collects no analytics, stores data locally by default, and can be self-hosted for team sharing. The November 2025 Radar put it in Trial for organizations that want to share API collections while keeping their data private. Its competitors in that niche include [[Bruno]] and [[Insomnia]]. It isn't in the 2026 Radars.

## Level 1 — What it is (~10 min)

Know what Hoppscotch offers, and how it differs from the bigger API platforms.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/hoppscotch) (~1 min) — the lightweight, privacy-friendly design.
- [ ] **~5 min** · Skim: [Hoppscotch](https://github.com/hoppscotch/hoppscotch) (README) — the features, the clients, and the self-hosting options.

## Level 2 — Use it (~30 min)

Build a small collection, and run it from the command line.

- [ ] **~30 min** · **Do:** Open Hoppscotch in your browser or desktop app, and build a collection for an API you use, with an environment for the base URL and a token, and a test that checks a response. Then export the collection and run it with the [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview), as you would in CI. Done when you can say whether it would replace the API client your team uses today, and what you'd miss.

## Wrap-up

This plan covers it. The alternatives the blip names have their own plans: [[Postman]], [[Insomnia]] and [[Bruno]].

## Review the blip

- [ ] **~5 min** · Re-read [Hoppscotch](https://www.thoughtworks.com/radar/tools/hoppscotch) now that you know the topic.

## Related blips

- **[[Insomnia]]**: another open-source API client, now owned by Kong.
- **[[Bruno]]**: an offline-first API client that stores collections as files in Git.
- **[[Postman]]**: the best-known API platform, which Hoppscotch is a lighter alternative to.
