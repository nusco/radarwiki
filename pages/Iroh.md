- **Blip:** [Iroh](https://www.thoughtworks.com/radar/platforms/iroh)
- **Time:** ~45 minutes
- **Radar edition:** October 2024
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know roughly why two devices behind home or office routers (NATs) can't easily connect to each other directly. The exercise needs Rust.

---

## Current state (late 2026)

When the Radar covered it, Iroh, an open-source project in Rust from the company n0, was presented as an evolution of [[IPFS]]: a system for storing and syncing content addressed by its hash. Since then, Iroh has narrowed its focus to the part underneath: peer-to-peer connectivity. It lets an application "dial a key instead of an IP address": each device has a cryptographic identity, and Iroh connects two devices directly over QUIC, punching through NATs where possible and falling back to relays where not, with encryption throughout. Content storage and syncing are now optional protocols on top. It reached version 1.0, is used in production apps, and in December 2026 made post-quantum key exchange its default.

## Level 1 — What it is (~20 min)

Know what problem Iroh solves today, and how its focus changed.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/iroh) (~1 min) — the comparison with IPFS, syncing documents, and the plans for the browser.
- [ ] **~15 min** · Read: the first answers of the [FAQ](https://docs.iroh.computer/about/faq) (Iroh docs, ~5 min for these) — what problem Iroh solves, how hole punching and relays work, and how it relates to IPFS.

## Level 2 — Connect two endpoints (~20 min)

Connect two programs by their keys.

- [ ] **~20 min** · **Do:** Follow the [Quickstart](https://docs.iroh.computer/quickstart) (Iroh docs) to run a receiver and a sender that connect by key and measure the round trip. If you can, run them on two machines on different networks, such as a laptop on Wi-Fi and a phone hotspot. Done when they connect, and you can say whether the connection was direct or went through a relay.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Iroh](https://www.thoughtworks.com/radar/platforms/iroh) now that you know the topic.

## Related blips

- **[[IPFS]]**: the decentralized file system that Iroh was originally designed as an evolution of.
