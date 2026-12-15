- **Blip:** [Just-in-time privileged access management](https://www.thoughtworks.com/radar/techniques/just-in-time-privileged-access-management)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2025
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know the basics of access control in a cloud provider, such as roles and permissions. It builds on [[Zero trust architecture]].

---

## Current state (late 2026)

Privileged access management (PAM) used to mean vaults full of admin passwords. Just-in-time PAM removes standing privileges instead: nobody has admin rights by default, and access is granted on request, for a task and a limited time, then revoked automatically. Cloud providers made this practical. Microsoft Entra has Privileged Identity Management, AWS published TEAM, an open-source solution for IAM Identity Center, and PAM vendors sell "zero standing privileges". The same idea now applies to non-human identities, such as CI pipelines and AI agents, which also shouldn't keep broad permissions they rarely use. The Radar's blip hasn't come back since April 2025, but the technique is steadily becoming standard.

## Level 1 — What it is (~40 min)

Know why standing privileges are a risk, and what a JIT access workflow looks like.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/just-in-time-privileged-access-management) (~2 min) — standing privileges, and the workflow the Radar's teams built: approval, temporary roles, and a time to live.
- [ ] **~35 min** · Read: [Managing temporary elevated access to your AWS environment](https://aws.amazon.com/blogs/security/managing-temporary-elevated-access-to-your-aws-environment/) (James Greenwood, Bikash Behera and Kevin Higgins, AWS Security Blog, Nov 2021, updated 2023, ~12 min for these sections) — a clear, vendor-neutral explanation of the concepts, despite the AWS examples. Read up to the description of the reference implementation: the risks it mitigates, the request and approval flow, session duration and logging. Skip the deployment details.

## Level 2 — Design one (~35 min)

Design a JIT access workflow for an environment you know.

- [ ] **~5 min** · Skim: [Solution workflow](https://aws-samples.github.io/iam-identity-center-team/docs/overview/workflow.html) (TEAM docs) — the personas (requester, approver, auditor, admin) and the lifecycle of a request in a real implementation.
- [ ] **~30 min** · **Do:** List the privileged access in a system you work on: admin roles, production database access, deploy rights, and the service accounts or agents that hold them. For each, note who has it now, and how often it's really used. Then design the JIT version: who's eligible, who approves (or whether approval is automatic), the maximum duration, and what gets logged. Done when you have a table you could hand to a platform team, and you know which privilege you'd move first.

## Wrap-up

This plan covers it for a generalist. To implement it, start from your cloud or identity provider's own JIT feature, such as Entra Privileged Identity Management or the AWS TEAM solution, before building your own workflow.

## Review the blip

- [ ] **~5 min** · Re-read [Just-in-time privileged access management](https://www.thoughtworks.com/radar/techniques/just-in-time-privileged-access-management) now that you know the topic.

## Related blips

- **[[Zero trust architecture]]**: JIT access applies least privilege in time, as zero trust does across the network.
- **[[Secrets as a service]]**: the other half of protecting credentials, with short-lived secrets instead of static ones.
