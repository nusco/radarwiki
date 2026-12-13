- **Blip:** [Typer](https://www.thoughtworks.com/radar/languages-and-frameworks/typer)
- **Time:** ~50 minutes
- **Radar edition:** April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you write Python with type hints.

---

## Current state (late 2026)

Typer, by Sebastián Ramírez (the author of FastAPI), applies FastAPI's idea to the command line: write ordinary Python functions with type hints, and Typer turns them into a CLI with arguments, options, help text and shell completion. It grew out of Click, the long-standing Python CLI library, whose code it now bundles. The April 2026 Radar put it straight into Adopt, as teams turn more internal tools and automation into proper CLIs, which coding agents can also use easily. Its limit is that it's Python-only, and very customized CLIs may need Click directly. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

See how type hints become a command-line interface.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/typer) (~1 min) — type-hint-driven commands, automatic help and completion, and the path from a script to a multi-command CLI.
- [ ] **~10 min** · Skim: [Typer](https://typer.tiangolo.com/) (Typer docs, home page) — the minimal example and the features list.

## Level 2 — Build a CLI (~35 min)

Turn a script you already have into a proper command-line tool.

- [ ] **~10 min** · Skim: [First Steps](https://typer.tiangolo.com/tutorial/first-steps/) (Typer docs) and [Commands](https://typer.tiangolo.com/tutorial/commands/) — arguments, options, and how one app gets several subcommands.
- [ ] **~25 min** · **Do:** Pick a Python script you run by hand, with hard-coded values or `sys.argv` parsing. Rewrite its entry point with Typer: turn the values into arguments and options with type hints and defaults, and split it into two subcommands if it does two things. Run it with `--help`, and install shell completion. Done when a colleague, or a coding agent, could use the tool from its help text alone.

## Wrap-up

This plan covers it. Typer works well with the rest of the modern Python toolchain, like [[uv]] for packaging the CLI as a tool.

## Review the blip

- [ ] **~5 min** · Re-read [Typer](https://www.thoughtworks.com/radar/languages-and-frameworks/typer) now that you know the topic.

## Related blips

- **[[uv]]**: Python's fast package manager, which can install and run Typer-based CLIs as tools.
