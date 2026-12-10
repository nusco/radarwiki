- **Blip:** [Code in configuration](https://www.thoughtworks.com/radar/tools/code-in-configuration)
- **Time:** ~25 minutes
- **Radar edition:** July 2011 and March 2012
- **Quadrant:** Tools
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

The blip describes a habit of organizations that fear change: since changing code means a long, risky release, teams move behavior into configuration files, which can be changed in production without the same testing. The configuration grows rules, conditions and scripts, until it's a second, untested programming language. Continuous delivery removed much of the original reason, because changing code became cheap and safe. The pattern came back in other forms, though: YAML files with loops and templates, in Kubernetes manifests and CI pipelines, rules engines that business users edit, and feature flags that pile up into a hidden layer of logic. The usual answer today is to treat configuration as code, with version control, review and tests, or to use real programming languages for it, as tools like Pulumi and the AWS CDK do.

## Level 1 — When configuration becomes a language (~25 min)

How configuration grows into code, and why that's a trap.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/code-in-configuration) (~1 min) — the March 2012 version. Note the cause it points to: a path to production that's too hard.
- [ ] **~20 min** · Read: [The Configuration Complexity Clock](http://mikehadlow.blogspot.com/2012/05/configuration-complexity-clock.html) (Mike Hadlow, May 2012, ~5 min) — written the same year: how an application's settings move from hard-coded values to config files, rules engines and DSLs, and end up back at code. Note where on the clock the systems you know are.

## Wrap-up

This plan covers it. A later blip asks to keep configuration small in the first place, in [[Minimizing application configuration]].

## Review the blip

- [ ] **~5 min** · Re-read [Code in configuration](https://www.thoughtworks.com/radar/tools/code-in-configuration) now that you know the topic.

## Related blips

- **[[Minimizing application configuration]]**: a later blip that argues for as little configuration as possible.
- **[[Continuous Delivery (CD)]]**: the blip's cure is a streamlined path to production, so that changes don't need to hide in configuration.
