- **Blip:** [Continuous compliance](https://www.thoughtworks.com/radar/techniques/continuous-compliance)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** April 2024 and November 2025
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what a CI/CD pipeline is.

---

## Current state (late 2026)

Regulated organizations used to prove compliance with periodic manual audits, which slowed delivery and caught problems late. Continuous compliance moves the checks into the delivery pipeline: rules written as code, evidence like software bills of materials (SBOMs) generated on every build, and supply chain guidance like SLSA applied automatically. The Radar put it in Trial in 2024 and in Adopt in November 2025, saying the practices and tools are now mature, and that AI-generated code makes automated checks more important than ever. Standards for machine-readable controls, like OSCAL, are starting to automate the paperwork too. It isn't in the April or November 2026 Radar, which for an Adopt technique most likely means it's now a given.

## Level 1 — What it is (~10 min)

Explain what moves from audits into the pipeline.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/continuous-compliance) (~3 min for both versions) — read the November 2025 version for the tools, and the 2024 one for the benefits, including for safety-critical industries.

## Level 2 — How it works in practice (~40 min)

Know the patterns for building compliance controls into delivery, and their trade-offs.

- [ ] **~40 min** · Read: [Compliance in a DevOps Culture](https://martinfowler.com/articles/devops-compliance.html) (Carl Nygard, martinfowler.com, Nov 2021, ~23 min in full, ~13 min for these sections) — a Thoughtworks practitioner on integrating controls and audit into CI/CD. Read "Theory" and "Patterns", and skim the rest. Notice the second-order effects: what happens when every team builds its own controls.

## Level 3 — Write a policy as code (~40 min)

Turn one compliance rule into an automated check in a pipeline.

- [ ] **~40 min** · **Do:** Pick a rule that matters where you work, like "no container runs as root" or "every service declares an owner". Write it as a policy for [Conftest](https://www.conftest.dev/), which uses Open Policy Agent's Rego language, and test it against a configuration file in one of your repositories: a Kubernetes manifest, a Terraform plan or a Dockerfile. Add it to the pipeline. Done when a violation fails the build with a message that tells the developer what to fix.

## Wrap-up

This plan covers it for a generalist. The building blocks have their own plans: [[Security policy as code]], [[Open Policy Agent (OPA)]], [[Software Bill of Materials]] and [[SLSA]]. Machine-readable compliance controls are covered in [[Open Security Control Assessment Language (OSCAL)]].

## Review the blip

- [ ] **~5 min** · Re-read [Continuous compliance](https://www.thoughtworks.com/radar/techniques/continuous-compliance) now that you know the topic.

## Related blips

- **[[Security policy as code]]**: writing rules as code is how continuous compliance checks become automatic.
- **[[Open Policy Agent (OPA)]]**: a policy engine the blip names for codifying compliance rules.
- **[[Complacency with AI-generated code]]**: the risk that makes embedding compliance into development more critical.
- **[[Software Bill of Materials]]**: SBOMs generated in the pipeline are part of the compliance evidence.
- **[[SLSA]]**: supply chain guidance that continuous compliance aligns with.
