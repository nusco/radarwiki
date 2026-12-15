- **Blip:** [Chainloop](https://www.thoughtworks.com/radar/platforms/chainloop)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[Software Bill of Materials]], and assumes that you know what a CI/CD pipeline is.

---

## Current state (late 2026)

Chainloop is an open-source platform for software supply chain security, started in 2023. Security teams write "contracts" that say which evidence each pipeline must produce, such as SBOMs, vulnerability reports and test results. A CLI step in the pipeline collects that evidence, signs it into an attestation, and sends it to a central control plane, which checks it against policies written in Rego, the language of [[Open Policy Agent (OPA)]]. The result is one auditable record of what went into each release. Since the blip, Chainloop has extended the same idea to AI coding agents: it now also records what agents did during a coding session, as signed evidence checked against policies, next to SBOMs and SLSA provenance.

## Level 1 — What it is (~25 min)

Know what Chainloop records, and why that helps compliance.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/chainloop) (~2 min) — the control plane, workflow contracts, Rego policies and attestations.
- [ ] **~20 min** · Read: [Welcome to Chainloop](https://docs.chainloop.dev/welcome) (Chainloop docs, ~8 min) — the problem it solves, the roles of security and development teams, and the main concepts: contracts, attestations and policies.

## Level 2 — Attest a build (~40 min)

Make a pipeline produce signed evidence, and check it against a policy.

- [ ] **~40 min** · **Do:** Follow the [Quickstart](https://docs.chainloop.dev/quickstart) (Chainloop docs) to create an account, a workflow and a contract that requires an SBOM. Run an attestation that attaches an SBOM you generated in the [[Software Bill of Materials]] exercise, then try one without it, and see how the policy check reports the difference. Done when you have a passing attestation in the control plane, and you can explain who defines the contract and who satisfies it.

## Wrap-up

This plan covers it. The framework that Chainloop's records help comply with is [[SLSA]].

## Review the blip

- [ ] **~5 min** · Re-read [Chainloop](https://www.thoughtworks.com/radar/platforms/chainloop) now that you know the topic.

## Related blips

- **[[Software Bill of Materials]]**: one of the security artifacts that workflow contracts can require.
- **[[Open Policy Agent (OPA)]]**: Chainloop validates attestations with Rego, OPA's policy language.
- **[[CycloneDX]]**: an SBOM format whose documents Chainloop can check, for example for version requirements.
- **[[SLSA]]**: Chainloop provides an SLSA level 3 compliant single source of truth for metadata, artifacts and attestations.
