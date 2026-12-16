- **Blip:** [AWS Control Tower](https://www.thoughtworks.com/radar/tools/aws-control-tower)
- **Time:** ~55 minutes
- **Radar edition:** October 2022, September 2023 and October 2024
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know [[AWS]], and the idea of using several AWS accounts to separate teams and environments.

---

## Current state (late 2026)

Organizations on AWS usually spread their workloads across many accounts, one per team, environment or application, to contain mistakes and costs. Setting up and governing those accounts by hand is error-prone. AWS Control Tower automates it: it sets up a "landing zone" with a standard structure of accounts, centralized logging and single sign-on, and applies "controls" (preventive rules and detective checks) to every new account. Account Factory for Terraform (AFT) lets you create and customize accounts through an infrastructure-as-code pipeline instead of the console. It's AWS's standard answer for multi-account governance, and it keeps adding controls and integrations. The Radar's one complaint was that AWS doesn't accept community contributions to AFT.

## Level 1 — What it is (~20 min)

Know what a landing zone is, and what Control Tower sets up for you.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/aws-control-tower) (~3 min for all versions) — guardrails, the Account Factory, AFT, and "compliance at the point of change".
- [ ] **~15 min** · Read: [What Is AWS Control Tower?](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html) (AWS docs, ~4 min) — the landing zone, controls, the account factory and the dashboard.

## Level 2 — Accounts as code (~30 min)

Know how accounts are provisioned through a pipeline, and design your own structure.

- [ ] **~5 min** · Skim: [Overview of AWS Control Tower Account Factory for Terraform](https://docs.aws.amazon.com/controltower/latest/userguide/aft-overview.html) (AWS docs) — how an account request in a Git repository becomes a new, customized account.
- [ ] **~25 min** · **Do:** For an organization you know, sketch its AWS account structure: the organizational units, the accounts in each, and three controls you'd apply to all of them (for example, no public S3 buckets, logging always on, only approved regions). Mark which controls should prevent a change and which should only detect it. Done when you have the structure, and you can say how a team would get a new account without filing a ticket.

## Wrap-up

This plan covers it. The broader practice of building compliance into the delivery process is covered in [[Continuous compliance]].

## Review the blip

- [ ] **~5 min** · Re-read [AWS Control Tower](https://www.thoughtworks.com/radar/tools/aws-control-tower) now that you know the topic.

## Related blips

- **[[Infrastructure as code]]**: AFT lets Control Tower accounts be provisioned by an infrastructure-as-code pipeline.
- **[[GitHub Actions]]**: AFT can integrate with external tools like GitHub Actions, and set up roles for it in new accounts.
