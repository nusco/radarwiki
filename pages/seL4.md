- **Blip:** [seL4](https://www.thoughtworks.com/radar/languages-and-frameworks/sel4)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know what an operating system kernel does.

---

## Current state (late 2026)

seL4 is an open-source operating system microkernel with a property no other general-purpose kernel has: a formal, machine-checked mathematical proof that its code does exactly what its specification says, and that it enforces isolation between the components running on it. It was developed at NICTA, now part of Australia's CSIRO, with the proof completed in 2009, and is stewarded by the seL4 Foundation. As a microkernel it does very little itself, so drivers, file systems and even whole Linux virtual machines run as isolated components on top. It's used where failures are unacceptable: defense, aerospace and, as the blip notes, software-defined vehicles, where electric car makers like NIO have engaged with its ecosystem. It's not something application developers use directly, but it's a landmark of what formal verification can achieve.

## Level 1 — What it is (~25 min)

Know what seL4 guarantees, and why it matters for safety-critical systems.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/sel4) (~1 min) — real-time stability in software-defined vehicles, formal verification, and the microkernel architecture.
- [ ] **~20 min** · Read: [What is seL4?](https://sel4.systems/About/) and [Verification](https://sel4.systems/Verification/) (seL4 Foundation, ~3 min) — what's proven about seL4, and what those proofs do and don't cover.

## Level 2 — How it's used (~35 min)

Know how real systems are built on a verified microkernel.

- [ ] **~35 min** · Read: the "General Questions", "Hardware" and "Virtual machines" sections of the [Frequently Asked Questions](https://sel4.systems/About/FAQ.html) (seL4 Foundation, ~12 min for these sections) — what a microkernel is, how seL4's performance compares, what you can build with it, and how Linux runs on top of it as a virtual machine.

## Wrap-up

This plan covers it for a generalist. If you want to build on seL4, its [tutorials](https://docs.sel4.systems/Tutorials/) start with capabilities, threads and IPC.

## Review the blip

- [ ] **~5 min** · Re-read [seL4](https://www.thoughtworks.com/radar/languages-and-frameworks/sel4) now that you know the topic.

## Related blips

- **[[ROS 2]]**: another open-source foundation for software in vehicles and robots, higher up the stack.
