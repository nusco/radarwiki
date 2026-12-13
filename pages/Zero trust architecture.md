- **Blip:** [Zero trust architecture](https://www.thoughtworks.com/radar/techniques/zero-trust-architecture)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** May 2020, October 2020, October 2021 and April 2026
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

---

## Current state (late 2026)

Zero trust started at Google, which moved its employees off the corporate VPN after the 2009 Aurora attacks and described the result as BeyondCorp (2014). NIST standardized the idea in SP 800-207 (2020), and the Radar made it a sensible default in 2021, after a wave of ransomware attacks that spread freely once inside the perimeter. It returned in April 2026 because of AI agents: autonomous, unpredictable software needs its own identity and least-privilege access, just like a person or a service. "Zero trust" is also a heavily marketed label, so expect many products that claim it. It's an architecture and a set of principles, not something you can buy.

## Level 1 — What it is (~20 min)

Explain why a network location shouldn't grant trust, and what replaces it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/zero-trust-architecture) (~2 min per version) — read the April 2026 version, about agents, and the October 2021 one, which explains the paradigm shift and lists enabling techniques.
- [ ] **~15 min** · Read: [Introduction to Zero Trust](https://www.ncsc.gov.uk/collection/zero-trust/introduction) (UK National Cyber Security Centre, ~4 min) — a short, vendor-neutral introduction: the assumption that the network is hostile, and the key terms (policy engine, signals, enforcement point).

## Level 2 — The principles in practice (~45 min)

Apply the principles to a system you know.

- [ ] **~15 min** · Read: [Zero trust architecture design principles](https://www.ncsc.gov.uk/collection/zero-trust/architecture-design-principles) (UK National Cyber Security Centre, ~4 min for the overview) — the eight principles, from "know your architecture" to "don't trust any network". Read the overview, then open the one or two principles that seem furthest from how your systems work.
- [ ] **~30 min** · **Do:** Pick a system you know, and list every place where something is trusted because of where it is on the network: an internal API with no authentication, a database reachable from the whole VPC, a long-lived API key shared by several services. For each one, write what would replace the network trust: an identity, a policy, short-lived credentials. Mark the one you'd fix first.

## Level 3 — Zero trust for agents (~15 min)

See how workload identity extends to AI agents.

- [ ] **~15 min** · Read: [SPIFFE: Securing the identity of agentic AI and non-human actors](https://www.hashicorp.com/en/blog/spiffe-securing-the-identity-of-agentic-ai-and-non-human-actors) (David Mills, HashiCorp, Apr 2026, ~4 min) — cited by the blip. It explains how SPIFFE gives each workload, including an agent, a verifiable identity without long-lived secrets. The second half promotes HashiCorp Vault: skim it.

Short-lived tokens instead of static keys in CI/CD pipelines, which the blip also mentions, are covered in [[Zero trust security for CI-CD|Zero trust security for CI/CD]].

## If you have extra time

- [ ] **~50 min** · Read: [BeyondProd](https://cloud.google.com/security/beyondprod) (Google Cloud, ~17 min) — recommended by the earlier blips. How Google applies zero trust to its own services: service identities, mutual authentication, and binary authorization. It's the architecture behind the principles, at Google's scale.

## Wrap-up

This plan covers the principles. Zero trust is a large field, and a full implementation touches identity, networking, monitoring and policy. If you have to implement it, read [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final), the standard behind most of the industry's vocabulary (about 50 pages).

The enabling techniques that the earlier blips list, such as security policy as code, service mesh, binary attestation and secure enclaves, are separate blips, and this plan doesn't cover them.

## Review the blip

- [ ] **~5 min** · Re-read [Zero trust architecture](https://www.thoughtworks.com/radar/techniques/zero-trust-architecture) now that you know the topic.

## Related blips

- **[[Zero trust security for CI-CD|Zero trust security for CI/CD]]**: the same principles applied to build pipelines, with short-lived credentials instead of static keys.
