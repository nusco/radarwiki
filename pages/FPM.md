- **Blip:** [FPM](https://www.thoughtworks.com/radar/tools/fpm)
- **Time:** ~20 minutes
- **Radar edition:** March 2012
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

Container images replaced native packages for most applications, so this is a quick plan.

---

## Current state (late 2026)

FPM ("Effing Package Management") is a command-line tool by Jordan Sissel, also the creator of Logstash. It turns a directory, a Ruby gem, a Python package or another package into a Debian, RPM or macOS package with one command, without learning each format's build tools. In 2012, native packages were a good way to deploy applications to Linux servers, and FPM made them easy. Container images took over most of that job a few years later, since an image bundles the application with everything it needs. FPM is still maintained, and still the quickest way to produce a native package when one is needed, for example to distribute a command-line tool.

## Level 1 — A package in one command (~20 min)

What FPM does, and why native packages mattered for deployment.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/fpm) (~1 min) — note the advantage it assumes: deploying components as OS-native packages.
- [ ] **~15 min** · Skim: [fpm](https://github.com/jordansissel/fpm) (Jordan Sissel, README) — the project's goal and principles, and its list of supported sources and targets. Note the principle "If a newbie has a bad time, it's a bug".

## Wrap-up

This plan covers it. The tools that took over the packaging of applications, starting with [[Docker]], have their own blips.

## Review the blip

- [ ] **~5 min** · Re-read [FPM](https://www.thoughtworks.com/radar/tools/fpm) now that you know the topic.

## Related blips

- **[[Docker]]**: the container tool that replaced native packages for deploying most applications.
- **[[Logstash & Graylog2]]**: Jordan Sissel, FPM's author, also created Logstash, which the Radar covered later.
