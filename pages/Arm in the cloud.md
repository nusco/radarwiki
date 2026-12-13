- **Blip:** [Arm in the cloud](https://www.thoughtworks.com/radar/platforms/arm-in-the-cloud)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** April 2023, April 2024 and November 2025
- **Quadrant:** Platforms
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you deploy services to a cloud provider, and know Docker.

---

## Current state (late 2026)

Servers ran on x86 processors for decades, but Arm chips, long dominant in phones, reached the data center: AWS launched its Graviton processors in 2018, and Azure and Google Cloud followed with Arm instances of their own. They're typically cheaper for the same work and use less energy, and most software runs on them unchanged, since languages, runtimes and container images now support both architectures. The Radar followed the trend from Trial (2023) to Adopt (November 2025), recommending Arm for most workloads unless something depends on x86. Apple Silicon laptops, also Arm, made building and testing for it natural for many developers. It isn't in the 2026 Radars.

## Level 1 — Why Arm (~25 min)

Explain why Arm instances are cheaper, and what can stand in the way of a move.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/arm-in-the-cloud) (~3 min for all versions) — read the November 2025 version for what teams have migrated, and the older ones for the arguments.
- [ ] **~20 min** · Skim: [AWS Graviton Getting Started](https://github.com/aws/aws-graviton-getting-started) (AWS, GitHub) — a practical guide to moving software to Arm: what usually just works, and the checklist of things to verify per language and runtime. Most of it applies to any cloud.

## Level 2 — Build for both (~40 min)

Build a container image that runs on both architectures, and plan a migration.

- [ ] **~40 min** · **Do:** Following [Multi-platform builds](https://docs.docker.com/build/building/multi-platform/) (Docker docs), build an image of a service of yours for both `linux/amd64` and `linux/arm64`, and run the Arm variant, on an Apple Silicon machine or a small Arm cloud instance. Note anything that broke, like a native dependency. Then compare the hourly price of the instance type you use today with its Arm equivalent. Done when you can say what a migration would take, and what it would save.

## Wrap-up

This plan covers it for a generalist. The main risk in a migration is native code and third-party binaries, so test the full workload before switching.

## Review the blip

- [ ] **~5 min** · Re-read [Arm in the cloud](https://www.thoughtworks.com/radar/platforms/arm-in-the-cloud) now that you know the topic.

## Related blips

- **[[Docker]]**: multi-architecture images are what make running on Arm and x86 side by side simple.
