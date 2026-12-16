- **Blip:** [Snapcraft build tool](https://www.thoughtworks.com/radar/tools/snapcraft-build-tool)
- **Time:** ~1 hour
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you've built software for Linux. The exercise needs an Ubuntu machine or virtual machine.

---

## Current state (late 2026)

Snaps are Canonical's format for packaging Linux applications with everything they need, so that they run the same way on any distribution that supports them, isolated from the rest of the system by a confinement model. Snapcraft is the tool that builds them from a `snapcraft.yaml` recipe. Snaps are best known on Ubuntu desktops, where they're controversial: many desktop users prefer Flatpak, and Canonical's control of the store is a common complaint. Where they shine is embedded and device software. Ubuntu Core, the IoT version of Ubuntu, is built entirely from snaps, with transactional updates and rollbacks, and that's the Radar's use case: packaging an autonomous driving system as a snap, stored in a private repository rather than the public store.

## Level 1 — What it is (~10 min)

Know what a snap is, and why it suits embedded software.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/snapcraft-build-tool) (~1 min) — self-contained packages across hardware platforms, including in-vehicle computers, published to an internal repository.

## Level 2 — Build a snap (~45 min)

Package an application as a snap, and run it.

- [ ] **~45 min** · **Do:** Follow [Craft a snap](https://ubuntu.com/docs/snapcraft/9/tutorials/craft-a-snap/) (Snapcraft docs) to package a small application, or follow the guide for your language, such as [Craft a Python app](https://ubuntu.com/docs/snapcraft/9/how-to/integrations/craft-a-python-app/) (Snapcraft docs), with a small program of yours. Install the snap locally, without publishing it, and run it. Look at what the snap contains, and what it's allowed to access on the system. Done when your snap runs, and you can say what you'd gain and lose compared with shipping the same program as a container image.

## Wrap-up

This plan covers it. Snapcraft matters mostly if you ship software to Linux devices or to Ubuntu users; otherwise, the Level 1 overview is enough.

## Review the blip

- [ ] **~5 min** · Re-read [Snapcraft build tool](https://www.thoughtworks.com/radar/tools/snapcraft-build-tool) now that you know the topic.

## Related blips

- **[[CARLA]]**: an open-source simulator for autonomous driving, from the same domain as the Radar's use of Snapcraft.
