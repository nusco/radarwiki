- **Blip:** [Coder](https://www.thoughtworks.com/radar/platforms/coder)
- **Time:** ~55 minutes
- **Radar edition:** November 2025 and April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know the basics of Terraform.

---

## Current state (late 2026)

Coder is an open-source platform for cloud development environments that a company runs on its own infrastructure: environments are defined as Terraform templates, and developers connect to them from their local IDE or a browser. Unlike GitHub Codespaces or Ona (formerly Gitpod), it doesn't run on the vendor's servers. The Radar put it in Assess in November 2025, and again in April 2026 as the better alternative to [[Pixel-streamed development environments]]. Coder now presents itself mainly as a place to run AI coding agents, next to developers, under the company's control. Its main cost is operating it: templates, infrastructure and security are yours to manage. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Explain how Coder separates where code runs from how developers work with it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/coder) (~3 min for both versions) — the comparison with Codespaces and Gitpod, and with pixel-streamed desktops.
- [ ] **~10 min** · Read: [Coder Docs](https://coder.com/docs) (home page, ~4 min) — workspaces defined in Terraform, how developers and agents connect to them, and what else the platform covers.

## Level 2 — Try it (~40 min)

Run Coder, create a workspace from a template, and connect your editor to it.

- [ ] **~40 min** · **Do:** Follow [Install Coder in your infrastructure](https://coder.com/docs/install) to run Coder on your machine with Docker. Create a workspace from one of the starter templates, and open it from VS Code or the browser. Then open the template's Terraform, and change one thing, like the tools installed or the machine size. Done when you can say what a platform team would have to maintain to give every developer an environment like this.

## Wrap-up

This plan covers it for a generalist. The practice behind it is covered in [[Development environments in the cloud]].

## Review the blip

- [ ] **~5 min** · Re-read [Coder](https://www.thoughtworks.com/radar/platforms/coder) now that you know the topic.

## Related blips

- **[[Pixel-streamed development environments]]**: the approach that Coder offers a better alternative to, by moving compute instead of pixels.
