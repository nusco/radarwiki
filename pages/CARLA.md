- **Blip:** [CARLA](https://www.thoughtworks.com/radar/languages-and-frameworks/carla)
- **Time:** ~1 hour
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you can write a little Python. The exercise needs a computer with a dedicated GPU, running Linux or Windows.

---

## Current state (late 2026)

CARLA is an open-source simulator for autonomous driving research, started in 2017 by researchers at the Computer Vision Center in Barcelona with support from Intel and Toyota. It renders realistic cities, weather, vehicles and pedestrians with the Unreal game engine, simulates sensors such as cameras, lidar and radar, and exposes everything through a Python API, so you can script scenarios, like a pedestrian stepping into the road, and test how a driving system reacts, without risking anyone. It's widely used in research and by companies testing driving software, such as the Radar's teams. After years of pre-1.0 versions, CARLA [reached version 1.0](https://carla.org/) in November 2026, built on Unreal Engine 5.

## Level 1 — What it is (~20 min)

Know how CARLA simulates the world for a driving system.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/carla) (~1 min) — simulating scenarios with dynamic actors before production deployment.
- [ ] **~15 min** · Read: [Core concepts](https://carla.readthedocs.io/en/latest/core_concepts/) (CARLA docs, ~4 min) — the server and clients, the world, actors and sensors, and synchronous mode.

## Level 2 — Drive in the simulator (~35 min)

Run CARLA, and script a simple scenario.

- [ ] **~35 min** · **Do:** Install CARLA following [Quick start package installation](https://carla.readthedocs.io/en/latest/start_quickstart/) (CARLA docs), and run the simulator. Use the bundled Python examples to spawn traffic and to drive a vehicle manually. Then change one example to attach a camera to a car and save a few frames. Done when you have images from your simulated camera, and you can say what a team testing a driving system would script next.

## Wrap-up

This plan covers it for a generalist. Robotics software that often runs alongside CARLA is covered in [[ROS 2]].

## Review the blip

- [ ] **~5 min** · Re-read [CARLA](https://www.thoughtworks.com/radar/languages-and-frameworks/carla) now that you know the topic.

## Related blips

- **[[ROS 2]]**: the robotics framework that autonomous driving systems tested in CARLA are often built on.
- **[[Snapcraft build tool]]**: the Radar's teams packaged their autonomous driving system as a snap.
