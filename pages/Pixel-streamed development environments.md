- **Blip:** [Pixel-streamed development environments](https://www.thoughtworks.com/radar/techniques/pixel-streamed-development-environments)
- **Time:** ~40 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-12
- **Status:** #undone

A short plan: this anti-pattern is easy to understand, and the alternatives have their own plans.

---

## Current state (late 2026)

Virtual desktop infrastructure (VDI) has been around for decades, as a way to give office workers a locked-down, centrally managed desktop. Many organizations also use it for developers, especially offshore teams and cloud migrations, because it keeps code and data off personal laptops. In April 2026 the Radar put it in Caution: streaming a whole desktop adds latency and input lag that tire developers and slow delivery, while cloud development environments give similar control by moving the compute, not the pixels. It isn't in the November 2026 Radar.

## Level 1 — The anti-pattern and its alternatives (~15 min)

Tell a pixel-streamed environment apart from a cloud development environment.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/pixel-streamed-development-environments) (~1 min) — the goals that lead organizations to VDI, the cost to developers, and the alternatives.
- [ ] **~10 min** · Skim: [VS Code Remote Development](https://code.visualstudio.com/docs/remote/remote-overview) (VS Code docs, ~2 min) — one of the alternatives the blip names. The editor runs locally, and only the code, the builds and the tools run remotely. Compare that with streaming the whole screen.

## Level 2 — Judge the trade-off (~25 min)

Decide whether a real constraint justifies streaming pixels.

- [ ] **~25 min** · **Do:** Think of a development setup you know that uses remote desktops, or imagine one for a regulated client. List the goals it serves (security, standardization, onboarding) and what it costs developers every day. Then decide which goals a cloud development environment, like the ones the blip names, would also meet, and which constraint, if any, really requires streaming pixels. Write it as a short recommendation.

## Wrap-up

This plan covers it. The alternatives have their own plans: [[Development environments in the cloud]], [[Coder]] and [[Google Cloud Workstations]].

## Review the blip

- [ ] **~5 min** · Re-read [Pixel-streamed development environments](https://www.thoughtworks.com/radar/techniques/pixel-streamed-development-environments) now that you know the topic.

## Related blips

- **[[Coder]]**: a self-hosted platform for cloud development environments, which moves compute closer to the code without streaming the desktop.
- **[[Google Cloud Workstations]]**: managed cloud development environments, another alternative the blip names.
- **[[Development environments in the cloud]]**: the technique the blip recommends instead.
