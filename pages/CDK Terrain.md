- **Blip:** [CDK Terrain](https://www.thoughtworks.com/radar/tools/cdk-terrain)
- **Time:** ~45 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know Terraform. A short plan, because CDK Terrain matters mainly to teams that already use CDKTF.

---

## Current state (late 2026)

The Cloud Development Kit for Terraform (CDKTF) let teams write Terraform infrastructure in TypeScript, Python or Go instead of HCL, the way AWS CDK does for CloudFormation. It never caught on widely, and HashiCorp deprecated it in December 2025, citing a lack of product-market fit. Its GitHub repository is now archived. CDK Terrain is a community fork, under the Open Constructs organization on GitHub, that keeps the project going, releases monthly, and supports OpenTofu as well as Terraform. The April 2026 Radar put it in Assess: a lifeline for existing CDKTF users, with the usual risk of a community fork of an abandoned product. It isn't in the November 2026 Radar.

## Level 1 — What happened (~20 min)

Explain why CDKTF was abandoned, and what CDK Terrain offers.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/cdk-terrain) (~1 min) — the fork, the migration path it offers, and the advice to also consider moving away.
- [ ] **~5 min** · Skim: [CDK Terrain](https://github.com/open-constructs/cdk-terrain) (README) — what the fork is, its migration guides, and its FAQ about the fork.
- [ ] **~10 min** · Read: [CDKTF is deprecated: What's next for your team?](https://www.pulumi.com/blog/cdktf-is-deprecated-whats-next-for-your-team/) (Christian Nunciato, Pulumi, Dec 2025, ~7 min) — cited by the blip. It lays out the options after the deprecation. It's written by a competitor that wants your migration, so read it for the options, not for the recommendation.

## Level 2 — Decide (~25 min)

Weigh the options for a team that uses CDKTF.

- [ ] **~25 min** · **Do:** Imagine a team with a few years of CDKTF code in TypeScript, or use a real one if you have it. Compare three options: move to CDK Terrain, convert to plain HCL, or migrate to another tool like Pulumi. For each, write down the effort, the risk, and what the team would gain. Then write a one-paragraph recommendation, and the signal that would make you revisit it (for example, CDK Terrain releases slowing down).

## Wrap-up

This plan covers it. If you don't use CDKTF, the lesson is general: before you adopt a vendor's side project, check how central it is to the vendor's business.

## Review the blip

- [ ] **~5 min** · Re-read [CDK Terrain](https://www.thoughtworks.com/radar/tools/cdk-terrain) now that you know the topic.

## Related blips

- **[[CDKTF]]**: the deprecated HashiCorp project that CDK Terrain continues.
