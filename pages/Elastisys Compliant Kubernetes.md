- **Blip:** [Elastisys Compliant Kubernetes](https://www.thoughtworks.com/radar/platforms/elastisys-compliant-kubernetes)
- **Time:** ~35 minutes
- **Radar edition:** October 2024
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know the basics of [[Kubernetes]], and what compliance frameworks like ISO 27001 or GDPR ask of a platform.

---

## Current state (late 2026)

Elastisys Compliant Kubernetes is an open-source Kubernetes distribution from Elastisys, a Swedish company, built for organizations in regulated sectors such as healthcare, finance and government. Plain Kubernetes leaves security and compliance to you; this distribution comes with them preconfigured: access control, network policies, policy enforcement, encrypted backups, logging and monitoring, mapped to controls like those of ISO 27001, and documentation written for security officers. It runs on several European clouds and on premises. Since the blip, it has been renamed Welkin, and positioned around digital sovereignty as well as compliance, as European organizations look for alternatives to American cloud providers.

## Level 1 — What it is (~15 min)

Know what a compliance-focused Kubernetes distribution adds.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/elastisys-compliant-kubernetes) (~1 min) — regulated industries, automated security, zero trust, and built-in compliance.
- [ ] **~10 min** · Read: [Overview](https://elastisys.io/welkin/ciso-guide/) of the guide for security officers (Welkin docs, ~3 min) — how the platform addresses each area a security officer has to answer for, with links to the details.

## Level 2 — Map your controls (~15 min)

See what a compliance-focused platform would take off your hands.

- [ ] **~15 min** · **Do:** For a Kubernetes platform you know, or one you'd build for a regulated client, list five controls an auditor would ask about, such as access logs, backups, network segmentation, vulnerability scanning and data residency. For each, note how it's handled today and how much work it took. Done when you can say which of them a distribution like this would cover out of the box.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Elastisys Compliant Kubernetes](https://www.thoughtworks.com/radar/platforms/elastisys-compliant-kubernetes) now that you know the topic.

## Related blips

- **[[Kubernetes]]**: the container platform that this distribution makes compliant out of the box.
- **[[Zero trust architecture]]**: the security model that the distribution is built on.
