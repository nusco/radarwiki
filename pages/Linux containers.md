- **Blip:** [Linux containers](https://www.thoughtworks.com/radar/platforms/linux-containers)
- **Time:** ~40 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

In 2012, containers were a niche technology: tools like OpenVZ and LXC used Linux kernel features to isolate processes, with much less overhead than a virtual machine, and hosting companies used them to pack many customers onto one server. The blip saw their promise for cloud platforms. A year later, in March 2013, Solomon Hykes of dotCloud, a platform-as-a-service company, showed Docker in a five-minute talk. Docker made containers easy to build, share and run, and changed how software is packaged and deployed. Kubernetes (2014) took over running them at scale. Containers are now the default unit of deployment, and they're also used to sandbox AI agents.

## Level 1 — What a container is (~40 min)

The kernel features behind containers, and the talk that made them popular.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/linux-containers) (~1 min) — the October 2012 version. Note the limitation it mentions, and why it doesn't mind.
- [ ] **~15 min** · Watch: [The future of Linux Containers](https://www.youtube.com/watch?v=9xciauwbsuo) (Solomon Hykes, PyCon US, Mar 2013, 5 min) — the lightning talk that introduced Docker to the world.
- [ ] **~20 min** · Read: [What even is a container: namespaces and cgroups](https://jvns.ca/blog/2016/10/10/what-even-is-a-container/) (Julia Evans, Oct 2016, ~3 min) — what a container really is: a normal Linux process, isolated by a few kernel features. Note the difference from a virtual machine.

## Wrap-up

This plan covers it. The tool that made containers mainstream has its own blip, [[Docker]].

## Review the blip

- [ ] **~5 min** · Re-read [Linux containers](https://www.thoughtworks.com/radar/platforms/linux-containers) now that you know the topic.

## Related blips

- **[[Docker]]**: the tool that made Linux containers mainstream a year later.
- **[[KVM]]**: the full virtualization that containers offered a lighter alternative to.
- **[[Domain-specific PaaS]]**: another platform from the same edition, which containers later made much easier to build.
