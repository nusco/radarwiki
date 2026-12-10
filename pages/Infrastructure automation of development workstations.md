- **Blip:** [Infrastructure automation of development workstations](https://www.thoughtworks.com/radar/techniques/infrastructure-automation-of-development-workstations)
- **Time:** ~40 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

The blip asks teams to automate the setup of developers' machines, as they already automated servers, so that a new developer, or a pair switching machines, gets a working environment without a day of manual setup. In 2012, that meant Puppet, Chef, or a careful script. The problem is still with us, but the tools changed. Many teams now keep a setup script in each repository, as GitHub popularized with its "scripts to rule them all", and pin tool versions with version managers like mise or asdf. Others skip local setup altogether, with dev containers or cloud development environments, and coding agents need the same thing: an environment they can rebuild from a file.

## Level 1 — From clone to running in one command (~40 min)

A simple convention that makes any project easy to set up.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/infrastructure-automation-of-development-workstations) (~1 min) — the October 2012 version. Note that it says heavy tools are optional.
- [ ] **~10 min** · Read: [Scripts to Rule Them All](https://github.blog/engineering/engineering-principles/scripts-to-rule-them-all/) (Jon Maddox, GitHub, Jun 2015, ~2 min) — the same script names in every repository, from `script/bootstrap` to `script/server`, so that anyone can get any project running.
- [ ] **~25 min** · **Do:** Clone a project you work on into a fresh directory, and time how long it takes to run its tests, writing down every manual step. Done when you have the list, and have turned the first few steps into a `script/bootstrap` file, or decided why you shouldn't.

## Wrap-up

This plan covers it. Describing a whole development machine in a file is covered in [[Vagrant]], which also points to dev containers, and the per-project tool versions in [[mise]].

## Review the blip

- [ ] **~5 min** · Re-read [Infrastructure automation of development workstations](https://www.thoughtworks.com/radar/techniques/infrastructure-automation-of-development-workstations) now that you know the topic.

## Related blips

- **[[Vagrant]]**: a tool of the same years for building development environments from a file.
- **[[Infrastructure as code]]**: the practice that the blip extends from servers to developers' machines.
- **[[Development environments in the cloud]]**: a later blip that moves the whole environment off the developer's machine.
