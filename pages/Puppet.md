- **Blip:** [Puppet](https://www.thoughtworks.com/radar/tools/puppet)
- **Time:** ~30 minutes
- **Radar edition:** August 2010
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-09
- **Status:** #undone

Puppet is still used, but newer tools took most of its role, so this is a quick plan. It builds on [[Infrastructure as code]].

---

## Current state (late 2026)

Luke Kanies, a system administrator, started Puppet in 2005 to replace the scripts that admins wrote to configure servers. You describe the state that each machine should be in, and an agent on the machine brings it there. Puppet and Chef (2009) were the leading configuration tools when the Radar was young. Then Ansible (2012) won many teams over by needing no agent, and containers, immutable servers and tools like Terraform made it less common to configure long-lived servers at all. Perforce bought Puppet in 2022, and in 2025 it moved Puppet's development to private repositories. The community answered with OpenVox, an open-source fork that works as a drop-in replacement. Puppet and OpenVox still manage large fleets of servers, especially in universities, governments and big enterprises.

## Level 1 — Describing a server's state (~30 min)

How Puppet worked, from the person who created it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/puppet) (~1 min) — note the benefits the blip lists, which became the case for infrastructure as code.
- [ ] **~25 min** · Read: [Puppet](https://aosabook.org/en/v2/puppet.html) (Luke Kanies, *The Architecture of Open Source Applications*, 2012, ~8 min for the first two sections) — read "Introduction" and "Architectural Overview". Kanies explains the declarative model at Puppet's heart, and how an agent and a server cooperate to apply it. Skim the rest if you're curious about the design.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Puppet](https://www.thoughtworks.com/radar/tools/puppet) now that you know the topic.

## Related blips

- **[[Infrastructure as code]]**: the January 2011 version of that blip names Puppet as one of the two leading tools.
- **[[Vagrant]]**: a tool from the same editions, which can use Puppet to set up development environments.
- **[[Ansible]]**: the agentless tool that took over much of Puppet's role.
