- **Blip:** [Plerion](https://www.thoughtworks.com/radar/tools/plerion)
- **Time:** ~50 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know the basics of AWS security, such as IAM and security groups. The exercise needs an AWS account that you're allowed to scan.

---

## Current state (late 2026)

Plerion is a commercial cloud security platform from an Australian startup, backed by Atlassian Ventures among others. It belongs to the category that analysts call CNAPP (cloud-native application protection platform): it connects to your cloud accounts without agents, finds misconfigurations, vulnerabilities and exposed secrets, and ranks them by real risk, for example by whether a vulnerable server is reachable from the internet and holds sensitive data. [[Wiz]] is the best-known platform of this kind, and Plerion competes with it, mainly on AWS. Since the blip, Plerion has repositioned itself around securing AI agents in the cloud: tracing what each agent can access and do.

## Level 1 — What it is (~15 min)

Know what a cloud security platform like Plerion does.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/plerion) (~1 min) — risk-based prioritization, and "the 1% that matters".
- [ ] **~10 min** · Skim: [Plerion](https://www.plerion.com/) (Plerion's site) — how the product presents itself today, including its new focus on AI agents.

## Level 2 — Prioritize findings (~35 min)

See why prioritization is the hard part of cloud security scanning.

- [ ] **~35 min** · **Do:** Plerion is commercial, so use [Prowler](https://docs.prowler.com/getting-started/basic-usage/prowler-cli) (Prowler docs), an open-source scanner, to get the raw material. Run it against an AWS account you're allowed to scan, such as a personal or sandbox account. Look at how many findings it reports. Then do by hand what Plerion automates: pick the five findings that matter most, considering what's exposed to the internet, what holds sensitive data and what an attacker could reach from there. Done when you have your top five, and an idea of how long the prioritization would take on a real company's accounts.

## Wrap-up

This plan covers it. If your organization is choosing a cloud security platform, compare Plerion with [[Wiz]] on the clouds you use.

## Review the blip

- [ ] **~5 min** · Re-read [Plerion](https://www.thoughtworks.com/radar/tools/plerion) now that you know the topic.

## Related blips

- **[[Dropwizard]]**: the Radar lists it as related, but neither blip mentions the other, and they have nothing in common. It's probably a mistake on the Radar's site.
