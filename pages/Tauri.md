- **Blip:** [Tauri](https://www.thoughtworks.com/radar/languages-and-frameworks/tauri)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** October 2021 and November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you build web frontends. Rust experience helps, but the exercise doesn't require it.

---

## Current state (late 2026)

Electron made it easy to ship desktop apps written with web technologies, but every app bundles its own copy of Chromium, so even simple apps are large and memory-hungry. Tauri takes a different path: the UI is still HTML, CSS and JavaScript, but it runs in the operating system's own webview, and the backend is written in Rust, so apps are much smaller. The trade-off is that webviews differ between systems, so you need to test on each. Tauri 2.0, released in October 2024, added iOS and Android, a finer-grained permission model, and a faster, hardened communication layer between frontend and backend, backed by an external security audit. The Radar put it in Assess in 2021 and in Trial in November 2025. It isn't in the 2026 Radars.

## Level 1 — What it is (~20 min)

Explain how Tauri differs from Electron, and what you trade for smaller apps.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/tauri) (~2 min for both versions) — the 2021 version for the idea and its trade-offs, the 2025 version for what changed.
- [ ] **~15 min** · Read: [What is Tauri?](https://v2.tauri.app/start/) and [Process Model](https://v2.tauri.app/concept/process-model/) (Tauri docs, ~6 min together) — the system webview, and how the Rust core and the webviews are separated.

## Level 2 — Build an app (~55 min)

Create a desktop app, and control what its frontend may do.

- [ ] **~10 min** · Read: [Security](https://v2.tauri.app/security/) (Tauri docs, ~4 min) — the permission and capability model that decides what the frontend can call.
- [ ] **~45 min** · **Do:** Follow [Create a Project](https://v2.tauri.app/start/create-project/) (Tauri docs) to build an app with your usual frontend framework. Add one command in Rust, like reading a file, call it from the frontend, and grant only the permission it needs. Build a release version and compare its size with an Electron app you have installed. Done when you can say whether you'd choose it over Electron for your next desktop app.

## Wrap-up

This plan covers it for a generalist. Mobile support is newer than desktop, so check it separately if you need it.

## Review the blip

- [ ] **~5 min** · Re-read [Tauri](https://www.thoughtworks.com/radar/languages-and-frameworks/tauri) now that you know the topic.

## Related blips

- **[[Rust]]**: the language Tauri's core and app backends are written in.
