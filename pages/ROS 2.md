- **Blip:** [ROS 2](https://www.thoughtworks.com/radar/languages-and-frameworks/ros-2)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you can write a little Python or C++. The exercise needs Ubuntu, natively or in a container or virtual machine.

---

## Current state (late 2026)

ROS (Robot Operating System) isn't an operating system, but a framework for building robot software: programs called "nodes" exchange messages over named topics, services and actions, and a large ecosystem of packages covers sensors, navigation, simulation and visualization. The original ROS (2007) became the standard in robotics research, but wasn't built for real-time control, security or production systems. ROS 2 is a redesign on top of DDS, an industrial messaging standard, with real-time support, security and quality-of-service settings. It's now the default, since ROS 1 reached end of life in May 2025, and it's spreading into industry, including the automotive software the Radar mentions. A new long-term support release comes out every two years: the latest is Lyrical Luth (May 2026), and the previous one, Jazzy (2024), which the exercise uses, is supported until 2029.

## Level 1 — What it is (~25 min)

Know the building blocks of a ROS 2 system.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/ros-2) (~1 min) — the improvements over ROS 1, and its rise in the automotive industry.
- [ ] **~20 min** · Read: [Interfaces, topics, services and actions](https://docs.ros.org/en/jazzy/Concepts/Basic/Interfaces-Topics-Services-Actions.html) and [About topics](https://docs.ros.org/en/jazzy/Concepts/Basic/About-Topics.html) (ROS 2 docs, ~6 min) — how nodes communicate, and when to use each mechanism.

## Level 2 — Drive a turtle (~1 hour)

Run nodes, and watch them talk.

- [ ] **~1 hour** · **Do:** Install ROS 2 Jazzy, then work through the first tutorials in [Beginner: CLI tools](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools.html) (ROS 2 docs), from [Using turtlesim](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Introducing-Turtlesim/Introducing-Turtlesim.html) to [Understanding topics](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Topics/Understanding-ROS2-Topics.html). Drive the simulated turtle, list the nodes and topics, and publish a message from the command line to move it. Done when you can draw the graph of nodes and topics of your running system.

## Wrap-up

This plan covers it for a generalist. If you go further, the next tutorials cover writing your own nodes in Python or C++. The ROS docs site uses a bot check that may make your browser wait a few seconds.

## Review the blip

- [ ] **~5 min** · Re-read [ROS 2](https://www.thoughtworks.com/radar/languages-and-frameworks/ros-2) now that you know the topic.

## Related blips

- **[[Cross mobile platforms]]**: the Radar lists it as related, but neither blip mentions the other, and they have little in common. It may refer to ROS 2's support for diverse platforms.
