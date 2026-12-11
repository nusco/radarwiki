- **Blip:** [SaaS performance testing tools](https://www.thoughtworks.com/radar/tools/saas-performance-testing-tools)
- **Time:** ~25 minutes
- **Radar edition:** October 2012
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan. It builds on [[Locust]], which covers writing load tests as code.

---

## Current state (late 2026)

A realistic load test needs many machines, ideally spread across the world, and in 2012 that meant buying licenses and setting up a cluster. Services like Blitz.io offered load tests on demand instead, paid per test. Blitz.io is gone, and so are many of its competitors, but the idea won. Today, the cloud versions of open-source tools, such as Grafana Cloud k6 and BlazeMeter for JMeter scripts, run your own test code from many regions, and the big clouds offer load testing services of their own. Teams can also spin up their own load generators in the cloud in minutes, which makes the choice less about infrastructure and more about convenience and cost.

## Level 1 — Load from the cloud (~25 min)

When a hosted service beats running the load yourself.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/saas-performance-testing-tools) (~1 min).
- [ ] **~20 min** · **Do:** Take the load test you wrote in [[Locust]], or one for a system you know. Estimate how many simulated users you'd need for a realistic peak, and how many load-generating machines that takes. Then decide whether you'd run it from your own machines, from cloud instances you start yourself, or from a SaaS service. Done when you can name the deciding factor, such as cost, test frequency, or the need for traffic from several regions.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [SaaS performance testing tools](https://www.thoughtworks.com/radar/tools/saas-performance-testing-tools) now that you know the topic.

## Related blips

- **[[Performance testing as a first-class citizen]]**: the technique that these services make cheaper to practice.
- **[[Locust]]**: a load testing tool from the same edition, which you can run on your own machines.
