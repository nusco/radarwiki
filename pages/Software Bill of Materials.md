- **Blip:** [Software Bill of Materials](https://www.thoughtworks.com/radar/techniques/software-bill-of-materials)
- **Time:** ~1.5 hours
- **Radar edition:** October 2021, March 2022, October 2022 and April 2025
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know how your projects manage dependencies, and what a container image is.

---

## Current state (late 2026)

A Software Bill of Materials (SBOM) became a hot topic after a 2021 US executive order required them for software sold to the government, and after the Log4Shell vulnerability showed how hard it was to tell which systems contained a given library. Since then, the tools have matured, SPDX and CycloneDX have become the two main formats, and SBOMs have become a regulatory requirement: the EU's [Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act), in force since December 2024, requires manufacturers of software products sold in the EU to keep an SBOM, with its obligations phasing in until December 2027. The idea is also spreading beyond code, to AI models and to the context that coding agents use. The Radar moved SBOMs to Adopt in April 2025: they're now a sensible default, not an experiment.

## Level 1 — What it is (~30 min)

Know what an SBOM contains, and what it's used for.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/software-bill-of-materials) (~2 min) — read all four versions, from the 2021 executive order to "sensible default".
- [ ] **~25 min** · Read: [What You Need to Know About SBOM](https://trustedsec.com/blog/what-you-need-to-know-about-sbom) (Charles Yost, TrustedSec, Mar 2023, ~9 min) — a practitioner's overview: what an SBOM is, what it's used for, the formats, and what a real one looks like. Skim the long JSON examples.

## Level 2 — Generate and use one (~55 min)

Generate an SBOM for a real project, and use it to find vulnerabilities.

- [ ] **~10 min** · Skim: [Getting Started](https://oss.anchore.com/docs/guides/sbom/getting-started/) (Anchore docs) — how Syft generates an SBOM from a directory or a container image, and in which formats.
- [ ] **~45 min** · **Do:** Install [Syft](https://github.com/anchore/syft) and [Grype](https://github.com/anchore/grype). Generate a CycloneDX SBOM for a project of yours, and another for a container image you use. Open the files and find a direct dependency, a transitive one and a license. Then scan the SBOMs with Grype, as in its [Getting Started](https://oss.anchore.com/docs/guides/vulnerability/getting-started/) guide. Done when you can say how many components each SBOM lists, which vulnerabilities Grype finds, and how you'd answer "are we affected?" the next time a Log4Shell happens.

## Wrap-up

This plan covers it for a generalist. To make SBOMs part of the delivery pipeline, look at [[Chainloop]] and [[Continuous compliance]].

The blip lists several SBOM tools (Syft, Trivy, Snyk, FOSSA), the two formats and two government documents on SBOMs for AI systems. I picked Syft for the exercise because it's open source and focused on SBOMs, and left out the government documents: they're policy reading, not how-to.

## Review the blip

- [ ] **~5 min** · Re-read [Software Bill of Materials](https://www.thoughtworks.com/radar/techniques/software-bill-of-materials) now that you know the topic.

## Related blips

- **[[Syft]]**: a tool that generates SBOMs from source code and container images.
- **[[Trivy]]**: a scanner that can generate SBOMs and check them for vulnerabilities.
- **[[Snyk]]**: a security platform that generates SBOMs and scans them.
- **[[FOSSA]]**: a platform that brings SBOMs into security risk management.
- **[[Chainloop]]**: enforces security policies, such as required SBOMs, in CI/CD pipelines.
- **[[CycloneDX]]**: one of the two main SBOM formats, with SPDX.
