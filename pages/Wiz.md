- **Blip:** [Wiz](https://www.thoughtworks.com/radar/tools/wiz)
- **Time:** ~45 minutes
- **Radar edition:** September 2023 and October 2024
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know the basics of cloud security, such as identities, permissions and network exposure.

---

## Current state (late 2026)

Wiz is a commercial cloud security platform, founded in 2020 by the team behind Microsoft's cloud security group, that became one of the fastest-growing software companies ever. It connects to cloud accounts without agents and maps everything into a security graph: misconfigurations, vulnerabilities, exposed secrets, identities and what can reach what. It then flags "toxic combinations", like an internet-exposed server with a critical vulnerability and admin permissions, instead of long lists of isolated findings. The Radar moved it to Adopt in 2024 as its teams' platform of choice. In March 2026, Google [completed its acquisition](https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz) of Wiz for $32 billion, the largest in its history. Wiz kept its brand, and Google says it will keep supporting AWS, Azure and the other clouds. Its research team is also known for finding serious vulnerabilities in cloud and AI services.

## Level 1 — What it is (~15 min)

Know what a cloud security platform like Wiz does.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/wiz) (~2 min) — read both versions: continuous scanning of live workloads and undeployed artifacts, and context for prioritizing.
- [ ] **~10 min** · Skim: [Welcoming Wiz to Google Cloud](https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz) (Google Cloud, Mar 2026) — the acquisition, and Google's plans for Wiz, including support for other clouds.

## Level 2 — How risks combine (~25 min)

See the kind of risk that a security graph is designed to catch.

- [ ] **~25 min** · Read: [38TB of data accidentally exposed by Microsoft AI researchers](https://www.wiz.io/blog/38-terabytes-of-private-data-accidentally-exposed-by-microsoft-ai-researchers) (Wiz Research, Sep 2023, ~10 min) — how an overly permissive storage token, shared in a public GitHub repository for AI training data, exposed internal backups. Notice how several small misconfigurations combined into a serious leak. It's from Wiz's own research team, so it also shows what its product looks for.

## Wrap-up

This plan covers it. A smaller competitor focused on AWS has its own plan, [[Plerion]], with an exercise on prioritizing cloud security findings.

## Review the blip

- [ ] **~5 min** · Re-read [Wiz](https://www.thoughtworks.com/radar/tools/wiz) now that you know the topic.

## Related blips

- **[[Plerion]]**: a similar cloud security platform with risk-based prioritization, mainly for AWS.
- **[[Prowler]]**: an open-source cloud security scanner, for teams that don't need a commercial platform.
