- **Blip:** [Zero-code packages](https://www.thoughtworks.com/radar/platforms/zero-code-packages)
- **Time:** ~45 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Platforms
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[Code in configuration]], which covers a related trap.

---

## Current state (late 2026)

The blip warns about enterprise packages that promise flexible software with no coding: business users configure them through forms and drag-and-drop. Any change to a system's behavior can break it, the blip says, whether it's code or configuration, so it still needs analysis, testing, versioning and deployment. The idea came back bigger in the late 2010s as "low-code" platforms, such as Microsoft Power Apps, Mendix and OutSystems, and the Radar warned about them again, and later recommended using them only within clear bounds. Studies found the same problems the blip predicted: large, hard-to-maintain applications with weak version control and testing. Today, AI agents that build software from a description in plain language revive the same promise, and the same questions.

## Level 1 — Low code is often high code (~45 min)

What happens to software built without code, once it grows.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/zero-code-packages) (~2 min) — the October 2012 version. Note the list of processes that "do not go away".
- [ ] **~40 min** · Read: [Low-code is often high-code, so we must design low-code platforms to enable proper software engineering](https://www.site.uottawa.ca/~tcl/papers/ISola2021-LowCodeisHighCode-Lethbridge-CameraReady.pdf) (Timothy C. Lethbridge, ISoLA 2021, PDF, ~15 min for the sections) — a software engineering professor's experience with several low-code platforms, and his proposals for fixing them. Read the abstract, the introduction and the conclusions, and skim the middle. Note which of the blip's concerns he confirms, ten years later.

## Wrap-up

This plan covers it. The Radar's later, more nuanced view is in [[Bounded low-code platforms]].

## Review the blip

- [ ] **~5 min** · Re-read [Zero-code packages](https://www.thoughtworks.com/radar/platforms/zero-code-packages) now that you know the topic.

## Related blips

- **[[Code in configuration]]**: a blip from the same editions on behavior that hides in configuration, untested.
- **[[Bounded low-code platforms]]**: a later blip that accepts low-code platforms, within clear limits.
- **[[Low-code platforms]]**: a later blip that warns about the same kind of platform under its new name.
