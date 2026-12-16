- **Blip:** [Infrastructure as code](https://www.thoughtworks.com/radar/techniques/infrastructure-as-code)
- **Time:** ~2 hours
- **Radar edition:** January 2011 to October 2012 (four editions), and May 2020
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-09
- **Status:** #undone

This plan assumes that you know what a server and a container are. For the exercise, you'll need Docker on your machine.

---

## Current state (late 2026)

In 2011, infrastructure as code meant configuring servers with tools like Puppet and Chef, which the blip names. The cloud turned it into the default: when infrastructure is an API call, describing it in code is the natural way to manage it. Terraform (2014) became the most common tool for describing cloud resources. When HashiCorp moved it to a source-available license in 2023, the community forked it as OpenTofu, and IBM bought HashiCorp in 2025. Pulumi lets you write infrastructure in general-purpose languages, and Kubernetes made declarative configuration ordinary for applications too. The Radar brought the blip back in 2020 with a different worry: everyone writes infrastructure code now, but not everyone applies the software practices that make code maintainable, such as testing and modularity. Kief Morris, a Thoughtworker, wrote the standard book on the topic, now in its third edition (2025).

## Level 1 — What it is (~35 min)

Define infrastructure in files that you version, test and apply, instead of configuring it by hand.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/infrastructure-as-code) (~4 min) — read the January 2011 and May 2020 versions. Note what the 2020 version adds about software practices.
- [ ] **~10 min** · Read: [Snowflake Server](https://martinfowler.com/bliki/SnowflakeServer.html) (Martin Fowler, Jul 2012, ~3 min) — the problem that infrastructure as code solves: servers so hand-tuned that nobody dares to touch them.
- [ ] **~15 min** · Read: [Infrastructure As Code](https://martinfowler.com/bliki/InfrastructureAsCode.html) (Martin Fowler, Mar 2016, ~4 min) — the definition and the main practices, taken from Kief Morris's book.

## Level 2 — Infrastructure in a few files (~1.5 hours)

Describe some infrastructure in code, change it, and watch the tool reconcile the real world with the code.

- [ ] **~1 hour** · Skim: [Get Started - Docker](https://developer.hashicorp.com/terraform/tutorials/docker-get-started) (HashiCorp tutorials) — install Terraform, then follow the tutorials to build, change and destroy an Nginx container on your own machine, with no cloud account needed. Read each `plan` output before you confirm it.
- [ ] **~30 min** · **Do:** Put your configuration from the tutorial in a Git repository and apply it. Then remove the container by hand with `docker rm -f`, and run `terraform plan` again. Done when you can explain what the plan proposes and why, and how that protects you from snowflake servers.

## If you have extra time

- [ ] **~1 hour** · Read: [Infrastructure as Code, 3rd Edition](https://www.thoughtworks.com/insights/books/infrastructure-as-code-3rd-ed) (Kief Morris, O'Reilly, Mar 2025) — Thoughtworks offers a free chapter of the book. Read it to see how the practices scale beyond a single tool.

## Wrap-up

This plan covers the technique. The tools have their own plans, from [[Puppet]] to [[Terraform]] and [[OpenTofu]]. The culture around it is in [[DevOps]].

## Review the blip

- [ ] **~5 min** · Re-read [Infrastructure as code](https://www.thoughtworks.com/radar/techniques/infrastructure-as-code) now that you know the topic.

## Related blips

- **[[DevOps]]**: the July 2011 version presents infrastructure as code as part of the DevOps movement.
- **[[Puppet]]**: one of the two tools that the January 2011 version names.
- **[[Terraform]]**: the tool that became the most common way to describe cloud infrastructure.
- **[[Immutable servers]]**: a technique built on infrastructure as code, which replaces servers instead of changing them.
- **[[SST]]**: a framework that defines applications and their infrastructure together in TypeScript.
