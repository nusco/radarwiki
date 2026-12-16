- **Blip:** [Spinnaker](https://www.thoughtworks.com/radar/tools/spinnaker)
- **Time:** ~45 minutes
- **Radar edition:** March 2017, November 2017 and October 2024
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know what a deployment pipeline is, for example from [[Automated deployment pipeline]].

---

## Current state (late 2026)

Spinnaker is an open-source continuous delivery platform that Netflix built for deploying its microservices to the cloud, and open-sourced with Google in 2015. Its focus is the deployment side: it manages clusters of servers across clouds and Kubernetes, bakes machine images, and supports deployment strategies like blue/green and canary releases with automated analysis. It's powerful and complex, with many services to run, which is why the Radar recommends it only for complex deployment needs. Its main commercial supporter, Armory, was bought by Harness, and many teams on Kubernetes now choose lighter GitOps tools like Argo CD instead. The project is still maintained: in late 2025 it merged its many service repositories into one, and it still publishes regular releases.

## Level 1 — What it is (~25 min)

Know how Spinnaker models applications and deployments.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/spinnaker) (~2 min for all versions) — cluster management and baked images as first-class features, and pipelines as code with the `spin` CLI.
- [ ] **~20 min** · Read: [Concepts](https://spinnaker.io/docs/concepts/) (Spinnaker docs, ~5 min) — applications, clusters and server groups, pipelines and stages, and the deployment strategies it supports.

## Level 2 — Is it for you? (~15 min)

Decide whether your deployments are complex enough for Spinnaker.

- [ ] **~15 min** · **Do:** Map a deployment process you know onto Spinnaker's concepts: what would be the applications, clusters and pipelines, and which deployment strategy would you use? Note the parts that your current tool already handles, and the parts Spinnaker would add, such as multi-cloud deployments or automated canary analysis. Done when you can say whether its complexity would pay off, or whether a simpler tool would do.

## Wrap-up

This plan covers it. Releasing to a small share of users first, which Spinnaker can automate, is covered in [[1% canary]].

## Review the blip

- [ ] **~5 min** · Re-read [Spinnaker](https://www.thoughtworks.com/radar/tools/spinnaker) now that you know the topic.

## Related blips

- **[[Immutable servers]]**: the practice behind Spinnaker's deployment of baked images.
- **[[Argo CD]]**: a GitOps tool for Kubernetes, the lighter choice for many teams today.
