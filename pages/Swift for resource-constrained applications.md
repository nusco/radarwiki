- **Blip:** [Swift for resource-constrained applications](https://www.thoughtworks.com/radar/languages-and-frameworks/swift-for-resource-constrained-applications)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've seen some Swift or a similar language, and that you know roughly what a microcontroller is.

---

## Current state (late 2026)

Swift began as Apple's language for iOS and macOS apps, but it's open source and has been spreading beyond Apple's platforms. [Swift 6](https://www.swift.org/blog/announcing-swift-6/) (September 2024) improved Linux and Windows support, and introduced a preview of Embedded Swift: a subset of the language and a compilation mode that produce small binaries without a large runtime, for microcontrollers like the Raspberry Pi Pico, ESP32 and STM32 boards. Since then, each release has extended it, with notable improvements in Swift 6.3. It's still young next to C, C++ and Rust: it isn't certified for safety-critical standards, and its embedded ecosystem is small. Its appeal is a memory-safe language that many developers find easier than Rust.

## Level 1 — What it is (~20 min)

Know why Swift is moving into resource-constrained software, and what's holding it back.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/swift-for-resource-constrained-applications) (~2 min) — the comparison with C, C++ and Rust, certifications, and memory safety.
- [ ] **~15 min** · Read: the introduction and the "Embedded Swift" section of [Announcing Swift 6](https://www.swift.org/blog/announcing-swift-6/) (Swift.org, Sep 2024, ~4 min for these sections) — the cross-platform push, and the first preview of Embedded Swift.

## Level 2 — How it works (~55 min)

See what it takes to run Swift on a microcontroller.

- [ ] **~55 min** · Watch: [Go small with Embedded Swift](https://developer.apple.com/videos/play/wwdc2024/10197/) (Apple, WWDC24, ~20 min) — the Swift team explains what Embedded Swift removes from the language to fit on small devices, and demos it on real boards. Note which language features you'd lose.

## If you have extra time

- [ ] **~1 hour** · **Do:** Follow [Embedded](https://www.swift.org/get-started/embedded/) (Swift.org) to build one of the official examples, and run it on a board you own or on Wokwi, the free online microcontroller simulator it suggests. Look at the size of the binary.

## Wrap-up

This plan covers it for a generalist. If you build embedded software, compare it with [[Rust]], the more established memory-safe option, which is further along on certification.

## Review the blip

- [ ] **~5 min** · Re-read [Swift for resource-constrained applications](https://www.thoughtworks.com/radar/languages-and-frameworks/swift-for-resource-constrained-applications) now that you know the topic.

## Related blips

- **[[Rust]]**: the other memory-safe language for resource-constrained applications, which shares the LLVM compiler backend with Swift.
