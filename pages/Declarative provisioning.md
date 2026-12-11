- **Blip:** [Declarative provisioning](https://www.thoughtworks.com/radar/techniques/declarative-provisioning)
- **Time:** ~30 minutes
- **Radar edition:** October 2012
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan. It builds on [[Infrastructure as code]], which covers configuring servers from code.

---

## Current state (late 2026)

In 2012, tools like Chef and Puppet configured servers that already existed. Declarative provisioning went a step further: describe a whole environment, with its machines, network and services, and let a tool create all of it, in the right order. The blip names Pallet, a Clojure tool that went quiet around 2018. The idea, though, became the standard way to manage infrastructure. AWS CloudFormation (2011) and Terraform (2014) let you declare cloud resources and their dependencies, and compute the steps to reach that state. Kubernetes applies the same idea continuously: you declare the desired state, and controllers keep working until reality matches it.

## Level 1 — Declare the environment, not the steps (~30 min)

How a declarative tool turns a description into actions.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/declarative-provisioning) (~1 min). Note the two differences it points out: creating instances separately from provisioning applications, and declaring dependencies between services.
- [ ] **~10 min** · Read: [What is Terraform?](https://developer.hashicorp.com/terraform/intro) (Terraform docs, ~3 min) — how the most popular declarative tool goes from a description to a plan of changes, including the dependency graph that decides the order.
- [ ] **~15 min** · **Do:** Take a script or runbook that sets up an environment you know, such as a test server with a database. Rewrite its first few steps as a declaration of the end state: which resources exist, and which depends on which. Done when you can say what a declarative tool would do if you ran it a second time, and what your script would do.

## Wrap-up

This plan covers it. A modern declarative tool has its own blip, [[Terraform]].

## Review the blip

- [ ] **~5 min** · Re-read [Declarative provisioning](https://www.thoughtworks.com/radar/techniques/declarative-provisioning) now that you know the topic.

## Related blips

- **[[Infrastructure as code]]**: the broader technique of managing infrastructure through code.
- **[[Terraform]]**: the tool that made declarative provisioning of cloud resources mainstream.
