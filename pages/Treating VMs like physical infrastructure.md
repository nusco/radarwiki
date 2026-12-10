- **Blip:** [Treating VMs like physical infrastructure](https://www.thoughtworks.com/radar/platforms/treating-vms-like-physical-infrastructure)
- **Time:** ~25 minutes
- **Radar edition:** March 2012
- **Quadrant:** Platforms
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[Infrastructure as code]].

---

## Current state (late 2026)

In 2012, many organizations used virtual machines as if they were physical servers: installing an operating system by hand on each one, keeping them alive for years, and load testing on them without considering how differently they perform. The blip asked teams to use what VMs can do that hardware can't: clone them, snapshot them, throw them away. The industry summed up the change with a famous analogy: servers should be "cattle", identical and replaceable, not "pets", unique and nursed back to health. Cloud images, autoscaling groups and containers made disposable infrastructure the norm. The analogy is still useful, though its author has complained that people often misuse it.

## Level 1 — Pets and cattle (~25 min)

The analogy that captured the shift.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/treating-vms-like-physical-infrastructure) (~1 min) — note the two practices it frowns on.
- [ ] **~20 min** · Read: [The History of Pets vs Cattle and How to Use the Analogy Properly](http://cloudscaling.com/blog/cloud-computing/the-history-of-pets-vs-cattle/) (Randy Bias, Cloudscaling, Sep 2016, ~5 min) — the person who popularized the analogy explains where it came from, and what it means: whether a server is disposable, not how big it is.

## Wrap-up

This plan covers it. Rebuilding servers instead of repairing them is covered in [[Manual infrastructure management]] and [[Immutable servers]].

## Review the blip

- [ ] **~5 min** · Re-read [Treating VMs like physical infrastructure](https://www.thoughtworks.com/radar/platforms/treating-vms-like-physical-infrastructure) now that you know the topic.

## Related blips

- **[[Immutable servers]]**: a later blip on servers that are replaced, never changed.
- **[[Infrastructure as code]]**: the practice that makes VMs easy to create and destroy.
- **[[Machine image as a build artifact]]**: a later blip that builds VM images in the pipeline, instead of installing each machine.
