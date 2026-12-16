- **Blip:** [Score](https://www.thoughtworks.com/radar/languages-and-frameworks/score)
- **Time:** ~50 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know Docker Compose, and the basics of Kubernetes and internal developer platforms. The exercise needs Docker.

---

## Current state (late 2026)

Score is an open-source specification for describing a workload from the developer's point of view: which containers it runs, and which resources it needs, such as a database, a queue or a DNS name, without saying how they're provided. Platform tools then translate the same `score.yaml` into a concrete configuration for each environment, such as Docker Compose on a laptop and Kubernetes manifests in production, provisioning the resources as each platform sees fit. It was created by Humanitec, a company that sells platform orchestration, and joined the CNCF as a sandbox project in July 2024. Its reference implementations, score-compose and score-k8s, are open source. It's still a young standard, with modest adoption so far.

## Level 1 — What it is (~15 min)

Know what Score describes, and what it leaves to the platform.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/score) (~1 min) — a shared language for workload requirements across organizations' platforms.
- [ ] **~10 min** · Skim: [Score](https://score.dev/) (Score site) — the idea in one picture, and an example specification.

## Level 2 — One spec, two environments (~30 min)

Describe a workload once, and generate its configuration.

- [ ] **~30 min** · **Do:** Following [Get started with Score](https://docs.score.dev/docs/get-started/) (Score docs), write a `score.yaml` for a small service that needs a database, and turn it into a Docker Compose setup with score-compose. Run it. If you have a local Kubernetes cluster, generate manifests from the same file with score-k8s. Done when the same specification runs in both environments, and you can say which decisions moved from the developer to the platform.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Score](https://www.thoughtworks.com/radar/languages-and-frameworks/score) now that you know the topic.

## Related blips

- **[[Platform orchestration]]**: the systems that enforce organizational standards, which Score could give a shared language.
- **[[Open Application Model (OAM)]]**: an earlier attempt at a standard model for describing applications to a platform.
