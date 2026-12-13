- **Blip:** [ty](https://www.thoughtworks.com/radar/tools/ty)
- **Time:** ~1 hour
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you write Python with type hints.

---

## Current state (late 2026)

ty is a Python type checker and language server from Astral, the company behind the popular uv and Ruff, written in Rust and designed as a much faster alternative to mypy and Pyright. It came out as a beta in December 2025, and the April 2026 Radar put it in Assess, noting that fast, deterministic type checks are a good feedback loop for coding agents. Two big things happened since: OpenAI announced in March 2026 that it would acquire Astral, which said its tools would stay open source, and on December 1, 2026 Astral released ty 1.0, now recommended for production use. ty isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Know what ty does, and why its speed matters.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/ty) (~1 min) — the Astral ecosystem, and fast type checks as feedback for coding agents.
- [ ] **~15 min** · Read: [ty 1.0](https://astral.sh/blog/ty-1.0) (Charlie Marsh, Astral, Dec 2026, ~5 min for the first sections) — the 1.0 announcement: what ty is, how fast it is compared with other type checkers, and what it does differently. Read up to the performance results, and skim the rest.

## Level 2 — Try it (~40 min)

Run ty on your own code, and use it as an agent's feedback loop.

- [ ] **~40 min** · **Do:** In a Python project of yours, run `uvx ty check`, and compare its speed and findings with the type checker you use now, if any. Fix two or three real issues it reports. Then make ty part of your coding agent's checks, for example in its instructions or as a hook after edits (see [[Feedback sensors for coding agents]]). Done when the agent has fixed a type error that ty reported, without you pointing it out.

## Wrap-up

This plan covers it. The rest of Astral's toolchain has its own plans: [[uv]] and [[Ruff]].

## Review the blip

- [ ] **~5 min** · Re-read [ty](https://www.thoughtworks.com/radar/tools/ty) now that you know the topic.

## Related blips

- **[[uv]]**: Astral's Python package manager, from the same ecosystem as ty.
- **[[Ruff]]**: Astral's linter and formatter, which pairs naturally with ty.
