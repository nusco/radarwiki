- **Blip:** [Helix editor](https://www.thoughtworks.com/radar/tools/helix-editor)
- **Time:** ~45 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you're comfortable in a terminal. Vim experience helps, but isn't required.

---

## Current state (late 2026)

Vim's modal editing has kept its fans for decades, and several modern editors try to keep the idea while dropping the configuration burden. Helix, written in Rust and started in 2020, is one of them: a terminal editor that works out of the box with multiple cursors, Tree-sitter syntax awareness and built-in support for language servers (LSP), so you get code navigation without plugins. Its commands follow a "select first, then act" order, borrowed from Kakoune, which differs from Vim's. The November 2025 Radar put it in Assess, as a lightweight alternative to Neovim, with a plugin system still on the way. It isn't in the 2026 Radars.

## Level 1 — What it is (~10 min)

Know what Helix gives you without configuration, and how it differs from Vim.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/helix-editor) (~1 min) — multiple cursors, Tree-sitter and LSP, and the comparison with Neovim and Kakoune.
- [ ] **~5 min** · Skim: [Helix](https://helix-editor.com/) (project site) — the features, and the short explanation of its editing model.

## Level 2 — Try it (~35 min)

Learn the basics with the built-in tutorial, then edit real code.

- [ ] **~35 min** · **Do:** Install Helix and run `hx --tutor`, the built-in tutorial, for about twenty minutes. Then open a project of yours, check that the language server works with `hx --health` for your language, and make a small change using "go to definition" and multiple cursors. Done when you can say whether the selection-first model feels natural, and what you'd miss from your usual editor.

## Wrap-up

This plan covers it. Helix's code intelligence comes from the [[Language Server Protocol]], the same protocol that coding agents now use to understand code.

## Review the blip

- [ ] **~5 min** · Re-read [Helix editor](https://www.thoughtworks.com/radar/tools/helix-editor) now that you know the topic.

## Related blips

- **[[Language Server Protocol]]**: the protocol that gives Helix its code navigation, built in.
- **[[Zed]]**: another modern editor written in Rust, with a graphical interface instead of a terminal one.
