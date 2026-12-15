- **Blip:** [uv](https://www.thoughtworks.com/radar/tools/uv)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** October 2024 and April 2025
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've managed Python dependencies with pip and virtual environments, or with Poetry.

---

## Current state (late 2026)

uv is a Python package and project manager written in Rust by Astral, the company behind the Ruff linter. It came out in February 2024 as a much faster replacement for pip, and in August 2024 it grew into a single tool that also replaces pip-tools, virtualenv, pyenv, pipx and much of Poetry: it manages projects, lockfiles, Python versions and command-line tools. Adoption was fast, and the Radar moved it straight to Adopt in April 2025, calling the move "bold" for such a young tool. In March 2026, OpenAI [announced](https://openai.com/index/openai-to-acquire-astral/) that it would acquire Astral, to bring its tools into the Codex ecosystem. OpenAI said it would keep supporting the open-source projects. uv's MIT and Apache licenses mean the community could fork it if that changed.

## Level 1 — What it is (~25 min)

Know what uv replaces, and why teams switched so quickly.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/uv) (~2 min) — read both versions: the doubts about whether speed matters, and why the teams' feedback won.
- [ ] **~20 min** · Read: [uv: Unified Python packaging](https://astral.sh/blog/uv-unified-python-packaging) (Charlie Marsh, Astral, Aug 2024, ~8 min) — the announcement that turned uv from a faster pip into a complete project manager. Skim the examples: projects, tools, Python versions and scripts.

## Level 2 — Use it (~45 min)

Manage a Python project with uv from start to finish.

- [ ] **~45 min** · **Do:** Following [Working on projects](https://docs.astral.sh/uv/guides/projects/) (uv docs), create a new project with `uv init`, add two dependencies, run it with `uv run`, and look at `pyproject.toml` and `uv.lock`. Pin a different Python version for it, and install a command-line tool globally with `uv tool install`. Then convert an existing project of yours, or time `uv sync` against your current setup. Done when you can say which of your current Python tools uv would replace.

## If you have extra time

- [ ] **~15 min** · Read: [Thoughts on OpenAI acquiring Astral and uv/ruff/ty](https://simonwillison.net/2026/mar/19/openai-acquiring-astral/) (Simon Willison, Mar 2026, ~5 min) — what the acquisition could mean for uv and the Python community, from a well-known Python developer.

## Wrap-up

This plan covers it. Astral's other tools have their own plans: [[Ruff]] and [[ty]].

## Review the blip

- [ ] **~5 min** · Re-read [uv](https://www.thoughtworks.com/radar/tools/uv) now that you know the topic.

## Related blips

- **[[Rust]]**: the language uv is written in, part of a trend of rewriting developer tools in Rust for speed.
