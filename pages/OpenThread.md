- **Blip:** [OpenThread](https://www.thoughtworks.com/radar/platforms/openthread)
- **Time:** ~50 minutes
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know basic IP networking. A short plan: it's mostly relevant if you build connected devices.

---

## Current state (late 2026)

Thread is a low-power wireless mesh protocol for IoT devices, like sensors, locks and light bulbs: unlike Zigbee, it speaks IPv6, so every device is addressable on the network, and border routers connect the mesh to Wi-Fi or Ethernet. It became much more widespread as one of the transports of Matter, the smart home standard backed by Apple, Google and Amazon. OpenThread is Google's open-source implementation of Thread, used in many commercial products and chips. The November 2025 Radar put it in Trial, after teams found it reliable for everything from battery-powered devices to large sensor meshes. It isn't in the 2026 Radars.

## Level 1 — What Thread is (~15 min)

Explain what Thread adds compared with Wi-Fi and Bluetooth, and where OpenThread fits.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/openthread) (~1 min) — the network layers it implements, mesh roles, and hardware abstraction.
- [ ] **~10 min** · Read: [What is Thread?](https://openthread.io/guides/thread-primer) (OpenThread docs, ~2 min) — the start of the Thread primer: low power, IPv6, mesh, and no single point of failure.

## Level 2 — Simulate a mesh (~35 min)

Form a Thread network on your machine, without hardware.

- [ ] **~35 min** · **Do:** Follow [Simulating a Thread network with OpenThread](https://openthread.io/codelabs/openthread-simulation-posix) (OpenThread codelab) to build OpenThread and start two simulated nodes. Form a network on the first, which becomes the Leader, join the second to it, and ping between them. Then stop the Leader and watch the other node's state. Done when you can explain what the Leader does, and what happens to the mesh without it.

## Wrap-up

This plan covers it for a generalist. The smart home standard that brought Thread into millions of homes is covered in [[Matter]].

## Review the blip

- [ ] **~5 min** · Re-read [OpenThread](https://www.thoughtworks.com/radar/platforms/openthread) now that you know the topic.

## Related blips

- **[[Matter]]**: the smart home standard that runs over Thread, among other networks.
- **[[LoRaWAN]]**: another low-power IoT network, for long range rather than a local mesh.
