- **Blip:** [Dev Containers](https://www.thoughtworks.com/radar/tools/dev-containers)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know Docker. Why agents need a sandbox at all is covered in [[Agent sandboxing]].

---

## Current state (late 2026)

Microsoft introduced development containers with VS Code's Remote - Containers extension in 2019, and later published the format as an open specification: a `devcontainer.json` file that describes a project's development environment, so that everyone gets the same one. GitHub Codespaces runs on it, and VS Code-based editors like Cursor support it. In April 2026 the Radar put Dev Containers in Trial for a new reason: they're a familiar way to sandbox a coding agent, isolating it from the host's files and credentials. Their limit is that they're rebuilt from the configuration each time, so nothing persists unless you set it up. They aren't in the November 2026 Radar.

## Level 1 — What they are (~15 min)

Explain what a `devcontainer.json` describes, and why that makes a good sandbox for an agent.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/dev-containers) (~2 min) — the original use (consistent setups), the new one (sandboxing agents), the ephemeral-by-default trade-off, and the supply chain benefit.
- [ ] **~10 min** · Read: [Overview](https://containers.dev/overview) (Development Containers specification, ~2 min) — what the specification covers, and which tools support it.

## Level 2 — Run an agent in one (~1 hour)

Put a coding agent in a dev container, and check what it can and can't reach.

- [ ] **~20 min** · Read: [Development containers](https://code.claude.com/docs/en/devcontainer) (Claude Code docs, ~8 min for these sections) — read "Add Claude Code to your dev container", "Restrict network egress" and "Run without permission prompts". The same ideas apply to other agents. Note what a container doesn't stop.
- [ ] **~40 min** · **Do:** Add a `devcontainer.json` to a project of yours, with the tools it needs to build and test, and open it in VS Code or with the [Dev Containers CLI](https://containers.dev/supporting). Run your coding agent inside it, and ask it to read a file in your home directory, use your Git credentials, and reach a website. Write down what's blocked and what isn't, and what you'd have to set up to make the container both safe and pleasant to work in.

## Wrap-up

This plan covers it. If you don't use a VS Code-based editor, [DevPod](https://github.com/loft-sh/devpod) runs dev containers from any editor or the terminal. For sandboxes that keep their state between sessions, see [[Sprites]].

## Review the blip

- [ ] **~5 min** · Re-read [Dev Containers](https://www.thoughtworks.com/radar/tools/dev-containers) now that you know the topic.

## Related blips

- **[[Sandboxed execution for coding agents]]**: the technique that gave Dev Containers their new use, as sandboxes for coding agents.
- **[[Sprites]]**: an alternative for teams that need persistent sandboxes with checkpoint and restore.
