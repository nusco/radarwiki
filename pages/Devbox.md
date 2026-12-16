- **Blip:** [Devbox](https://www.thoughtworks.com/radar/tools/devbox)
- **Time:** ~50 minutes
- **Radar edition:** April 2023, September 2023 and October 2024
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you've set up a development environment for a project, and suffered from "it works on my machine".

---

## Current state (late 2026)

Devbox is an open-source command-line tool from Jetify (formerly Jetpack.io) for reproducible, per-project development environments. You list the tools a project needs, such as specific versions of Node, Python or PostgreSQL, in a `devbox.json` file, and `devbox shell` gives anyone the same environment, without containers or virtual machines. Underneath, it uses Nix, a package manager famous for reproducibility and infamous for its learning curve, so Devbox gives you Nix's benefits without learning Nix. It competes with [[Dev Containers]], which isolate the environment in a container, and with other Nix front ends such as devenv and Flox. Version managers like mise cover part of the same need more simply. Devbox is still actively developed.

## Level 1 — What it is (~15 min)

Know how Devbox makes environments reproducible.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/devbox) (~2 min for all versions) — onboarding with one command, Nix without containers, and devcontainer generation.
- [ ] **~10 min** · Read: [What is Devbox?](https://www.jetify.com/docs/devbox) (Jetify docs, ~5 min) — what it replaces, and how it uses Nix under the hood.

## Level 2 — Use it (~30 min)

Describe a project's environment with Devbox, and reproduce it.

- [ ] **~30 min** · **Do:** Following the [Quickstart](https://www.jetify.com/docs/devbox/quickstart/) (Jetify docs), add Devbox to a project of yours: the language runtime, a database or CLI tool it needs, and a script to run its tests. Enter `devbox shell` and check that the versions are the ones you pinned, not the ones on your machine. Then commit `devbox.json` and the lock file, and ask a colleague to run the tests from a fresh clone. Done when they can, without installing anything but Devbox.

## Wrap-up

This plan covers it. The container-based alternative has its own plan, [[Dev Containers]].

## Review the blip

- [ ] **~5 min** · Re-read [Devbox](https://www.thoughtworks.com/radar/tools/devbox) now that you know the topic.

## Related blips

- **[[Dev Containers]]**: another way to get reproducible development environments, inside containers, which Devbox can generate configuration for.