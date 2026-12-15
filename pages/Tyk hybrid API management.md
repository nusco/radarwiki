- **Blip:** [Tyk hybrid API management](https://www.thoughtworks.com/radar/platforms/tyk-hybrid-api-management)
- **Time:** ~30 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Caution
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what an API gateway does.

---

## Current state (late 2026)

Tyk is an API management platform, with an open-source gateway at its core. In its hybrid setup, Tyk hosts the control plane (where you configure APIs, policies and keys) in its cloud, while you run the gateways that carry your API traffic in your own infrastructure, on any cloud or on premises. The idea is sound, and other vendors offer the same split. The Radar's caution in April 2025 was about the execution: control plane incidents that customers noticed before Tyk did, slow ticket-based support, thin documentation and immature companion products. Tyk's site now stresses that gateways keep serving traffic if the control plane is down, and bundles an enhanced support plan with its paid plans. The blip hasn't come back since, so there's no newer verdict.

## Level 1 — What it is (~15 min)

Know how a hybrid API management setup splits responsibilities.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/tyk-hybrid-api-management) (~1 min) — the appeal of the hybrid model, and the problems teams ran into.
- [ ] **~10 min** · Skim: [Deploy Hybrid Gateways with Tyk Cloud](https://tyk.io/docs/tyk-cloud/environments-deployments/hybrid-gateways) (Tyk docs) — the introduction and the architecture: what runs in Tyk Cloud, what runs in your infrastructure, and how they talk.

## Level 2 — Judge a managed control plane (~10 min)

Know what to check before you depend on a vendor's control plane.

- [ ] **~10 min** · **Do:** For a hybrid setup like Tyk's, write down what happens to your API traffic when the vendor's control plane is down for an hour, and what you couldn't do during that time (for example, issue new keys or change a rate limit). List three questions you'd ask any vendor before choosing it, based on the blip's complaints. Done when you have the list, and know which answers would rule a vendor out.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Tyk hybrid API management](https://www.thoughtworks.com/radar/platforms/tyk-hybrid-api-management) now that you know the topic.

## Related blips

- **[[Kong API Gateway]]**: another API gateway with an open-source core, which also offers a hybrid deployment model.
- **[[Overambitious API gateways]]**: another warning about API gateways, about putting too much logic in them.
