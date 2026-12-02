- **Blip:** [Polyglot development environments](https://www.thoughtworks.com/radar/tools/polyglot-development-environments)
- **Time:** ~25 minutes
- **Radar edition:** January 2010
- **Quadrant:** Tools
- **Ring:** Caution
- **Updated:** 2026-12-02
- **Status:** #undone

The problem in the blip has been solved, so this is a quick historical plan.

---

## Current state (late 2026)

In 2010, teams were starting to mix languages in the same project ("polyglot programming"), but IDEs supported one or two languages well and the others poorly. The Radar was skeptical that a single environment could serve them all. The answer came from an unexpected direction: in 2016, Microsoft's VS Code team published the Language Server Protocol, which separates the knowledge of a language from the editor. Today any editor, from VS Code to Vim and Emacs, gets completion and navigation for almost any language, and JetBrains IDEs and coding agents also use language servers.

## Level 1 — From the problem to the protocol (~25 min)

Why one editor for many languages was hard, and what solved it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/polyglot-development-environments) (~1 min).
- [ ] **~5 min** · Read: [Polyglot Programming](https://nealford.com/memeagora/2006/12/05/Polyglot_Programming.html) (Neal Ford, Dec 2006, ~2 min) — the post that named the trend behind the blip: applications written in several languages at once.
- [ ] **~15 min** · Read: [A Common Protocol for Languages](https://code.visualstudio.com/blogs/2016/06/27/common-language-protocol) (VS Code team, Jun 2016, ~5 min) — the announcement of the Language Server Protocol, and why one protocol beats writing every language for every editor.

## Wrap-up

This plan covers it. The protocol has its own blip, [[Language Server Protocol]], if you want to know how it works.

## Review the blip

- [ ] **~5 min** · Re-read [Polyglot development environments](https://www.thoughtworks.com/radar/tools/polyglot-development-environments) now that you know the topic.

## Related blips

- **[[Polyglot programming]]**: the practice of mixing languages that created the need for polyglot environments.
- **[[Language Server Protocol]]**: the protocol that finally made editors work well with many languages.
