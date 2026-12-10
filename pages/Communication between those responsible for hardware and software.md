- **Blip:** [Communication between those responsible for hardware and software](https://www.thoughtworks.com/radar/platforms/communication-between-those-responsible-for-hardware-and-software)
- **Time:** ~25 minutes
- **Radar edition:** March 2012
- **Quadrant:** Platforms
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

This is a quick plan, because the idea is now part of [[DevOps]].

---

## Current state (late 2026)

In 2012, the people who bought and ran hardware and the people who wrote software often sat in different departments, with different budgets, and rarely talked. The result, the blip says, was "cost but not worth": hardware that didn't fit the software, and software that didn't fit the hardware. DevOps attacked the same divide from the operations side, and the cloud changed its shape: infrastructure became something developers configure in code. The gap still opens wherever hardware is specialized and expensive, such as GPUs for AI, embedded devices, or on-premises data centers, and the blip's advice holds: design the architecture with both sides in the room.

## Level 1 — A broken feedback loop (~25 min)

Find where hardware and software decisions are made apart.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/communication-between-those-responsible-for-hardware-and-software) (~1 min) — note that it frames the problem as a broken feedback loop.
- [ ] **~20 min** · **Do:** For a system you know, find out who decides on the infrastructure it runs on, such as servers, cloud instances, GPUs or network, and who decides on the software. Write down when they last talked about a decision that affected the other side. Done when you've found one decision that would have come out differently if both sides had been involved.

## Wrap-up

This plan covers it. The culture that brought development and operations together is covered in [[DevOps]], and understanding the hardware as a developer in [[Mechanical sympathy]].

## Review the blip

- [ ] **~5 min** · Re-read [Communication between those responsible for hardware and software](https://www.thoughtworks.com/radar/platforms/communication-between-those-responsible-for-hardware-and-software) now that you know the topic.

## Related blips

- **[[Care about hardware]]**: a blip from the same edition that asks software people to pay attention to hardware.
- **[[DevOps]]**: the movement that closed a similar gap, between development and operations.
- **[[Buying solutions you can only afford one of]]**: a blip from the same edition on a hardware purchase that hurts software testing.
