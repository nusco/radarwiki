- **Blip:** [K9s](https://www.thoughtworks.com/radar/tools/k9s)
- **Time:** ~45 minutes
- **Radar edition:** May 2020 and October 2024
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know the basics of [[Kubernetes]], and that you've used `kubectl`. The exercise needs access to a cluster, such as a local one created with kind or minikube.

---

## Current state (late 2026)

K9s is an open-source terminal UI for Kubernetes, started in 2019. Instead of typing long `kubectl` commands, you browse the cluster's resources in a full-screen view that updates live, and act on them with single keys: read logs, open a shell in a container, describe, edit, delete or port-forward. It covers custom resources too, and works across contexts and clusters. It has become a standard tool for people who operate Kubernetes daily, and the Radar moved it to Adopt in 2024 as it improved its views and made itself friendlier to developers who aren't Kubernetes experts. The Radar's old caveat stands: it's for exploring and debugging, not a replacement for changes made through code.

## Level 1 — What it is (~10 min)

Know what K9s does that `kubectl` doesn't.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/k9s) (~2 min) — read both versions: an interactive interface for everything `kubectl` does, and its newer views and debugging integration.
- [ ] **~5 min** · Skim: [K9s](https://k9scli.io/) (K9s site) — the screenshots and the list of features.

## Level 2 — Use it (~30 min)

Explore and debug a cluster without typing `kubectl`.

- [ ] **~30 min** · **Do:** Install K9s and open it on a cluster you can use. Using the [Commands](https://k9scli.io/topics/commands/) (K9s docs) page and the `?` help screen, move between namespaces and resource types, follow a pod's logs, open a shell in a container, and port-forward a service. Then break something on purpose, such as a deployment with a wrong image name, and find the cause from K9s alone. Done when you've diagnosed the problem without leaving K9s, and you know the five keys you'd use most.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [K9s](https://www.thoughtworks.com/radar/tools/k9s) now that you know the topic.

## Related blips

- **[[Kubernetes]]**: the container platform that K9s gives an interactive terminal interface to.
- **[[Infrastructure as code]]**: the practice the Radar still prefers for making changes, with K9s for exploring.
