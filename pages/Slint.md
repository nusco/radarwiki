- **Blip:** [Slint](https://www.thoughtworks.com/radar/languages-and-frameworks/slint)
- **Time:** ~55 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you can program in Rust, C++, JavaScript or Python.

---

## Current state (late 2026)

Slint is a toolkit for native graphical user interfaces, developed by a company of the same name. You describe the UI in a small declarative language, `.slint`, with live preview in your editor, and write the logic in Rust, C++, JavaScript or Python. It runs on desktops, but its standout feature, the one the blip highlights, is embedded systems: it can run on microcontrollers with very little memory, where UI options have been few and dated. It's available under several licenses, including a free one for open-source projects and royalty-free terms for desktop and some embedded uses. It's on a stable 1.x line, with regular releases. Its closest competitors are Qt for embedded devices and, for desktop apps, frameworks like Tauri and Flutter.

## Level 1 — What it is (~10 min)

Know what Slint offers, and why it matters for embedded UIs.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/slint) (~1 min) — the declarative language, live preview, and its usefulness for embedded systems.
- [ ] **~5 min** · Read: [Overview](https://docs.slint.dev/latest/docs/slint/) (Slint docs, ~2 min) — the `.slint` language, and how it connects to the programming languages it supports.

## Level 2 — Build a UI (~40 min)

Build a small interface, and connect it to code.

- [ ] **~40 min** · **Do:** Follow the [Slint tutorial](https://docs.slint.dev/latest/docs/slint/tutorial/quickstart/) (Slint docs) in the language you prefer, which builds a small memory game. Use the live preview in VS Code to change the layout while it runs. Done when the game works, and you can say how Slint's split between the `.slint` file and your code compares with the UI frameworks you know.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Slint](https://www.thoughtworks.com/radar/languages-and-frameworks/slint) now that you know the topic.

## Related blips

- **[[Rust]]**: one of the languages Slint supports, and the one it's written in.
