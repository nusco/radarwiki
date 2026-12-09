- **Blip:** [Vagrant](https://www.thoughtworks.com/radar/tools/vagrant)
- **Time:** ~20 minutes
- **Radar edition:** January 2011 to October 2012 (four editions)
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-09
- **Status:** #undone

Containers took over most of Vagrant's role, so this is a quick plan. It assumes that you know what a virtual machine and a container are.

---

## Current state (late 2026)

Mitchell Hashimoto started Vagrant in 2010, as a student, after losing too many hours setting up client projects on his laptop. A text file in the project described a virtual machine, and `vagrant up` built it, usually on VirtualBox and with a provisioning tool like Puppet or Chef. Vagrant became the first product of HashiCorp, the company behind Terraform. Docker, from 2013, gave developers lighter environments, and today the same idea lives on in Docker Compose files and in dev containers, a specification that editors like VS Code and services like GitHub Codespaces use to build a project's environment from a file in its repository. Vagrant is still maintained, under a source-available license since 2023, and still useful when a project needs a whole virtual machine, for example to test against a specific operating system.

## Level 1 — A development environment in a file (~20 min)

What Vagrant promised, and where that promise lives today.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/vagrant) (~1 min) — the October 2012 version.
- [ ] **~5 min** · Read: [Introduction to Vagrant](https://developer.hashicorp.com/vagrant/intro) (HashiCorp docs, ~2 min) — the pitch, including "Why Vagrant?". Note the "works on my machine" excuse that it set out to kill.
- [ ] **~10 min** · Read: [Development Containers overview](https://containers.dev/overview) (containers.dev, ~2 min) — the modern form of the same idea: a `devcontainer.json` file in the repository describes the environment, and tools build it as a container. Compare it with Vagrant's approach.

## Wrap-up

This plan covers it. The configuration tool that Vagrant often ran is in [[Puppet]], and the broader practice is in [[Infrastructure as code]].

## Review the blip

- [ ] **~5 min** · Re-read [Vagrant](https://www.thoughtworks.com/radar/tools/vagrant) now that you know the topic.

## Related blips

- **[[Puppet]]**: a configuration tool from the same editions, which Vagrant can use to set up its machines.
- **[[Infrastructure as code]]**: Vagrant applies the same idea, version-controlled descriptions of environments, to developer machines.
- **[[Docker]]**: the container tool that took over much of Vagrant's role.
