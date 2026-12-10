- **Blip:** [Care about hardware](https://www.thoughtworks.com/radar/platforms/care-about-hardware)
- **Time:** ~20 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Platforms
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

The blip has no text of its own, so this is a quick plan. The same edition explains the idea in two other blips, [[Mechanical sympathy]] and [[Communication between those responsible for hardware and software]].

---

## Current state (late 2026)

In 2012, virtualization and the cloud were teaching developers to forget about hardware: a server was just an API call away. The Radar reminded them that hardware still matters, for performance, for cost, and for designing systems that fit the machines they run on. The advice has grown more relevant. CPUs stopped getting much faster per core, so software has to use many cores; memory got far slower than the CPU, so data layout matters; and the AI boom made specialized hardware, such as GPUs and AI accelerators, the most expensive and contested resource in computing. A developer who knows roughly how fast each kind of operation is can make better design decisions without measuring everything.

## Level 1 — How fast is the hardware? (~20 min)

The numbers that every developer should have a feel for.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/care-about-hardware) (~1 min) — it only says that the topic was included for visibility.
- [ ] **~15 min** · Skim: [Latency Numbers Every Programmer Should Know](https://colin-scott.github.io/personal_website/research/interactive_latency.html) (Colin Scott, based on Jeff Dean's list) — the time of common operations, from a CPU cache hit to a network round trip across continents, with a slider to see how they changed over the years. Note which numbers barely moved, and how many orders of magnitude separate memory from disk and network.

## Wrap-up

This plan covers it. How to write software that fits the hardware is covered in [[Mechanical sympathy]].

## Review the blip

- [ ] **~5 min** · Re-read [Care about hardware](https://www.thoughtworks.com/radar/platforms/care-about-hardware) now that you know the topic.

## Related blips

- **[[Mechanical sympathy]]**: a technique from the same edition for writing software that works with the hardware.
- **[[Communication between those responsible for hardware and software]]**: a blip from the same edition on the people side of the same problem.
- **[[Care about languages]]**: the twin blip of the same editions, about languages instead of hardware.
