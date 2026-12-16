- **Blip:** [SST](https://www.thoughtworks.com/radar/languages-and-frameworks/sst)
- **Time:** ~1 hour
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know TypeScript and the idea of [[Infrastructure as code]]. The exercise needs an AWS account.

---

## Current state (late 2026)

SST is an open-source framework for building applications on AWS, and on other clouds like Cloudflare, by defining the application and its infrastructure together in TypeScript. High-level components, such as an API, a queue or a Next.js site, expand into the right cloud resources, and its development mode connects your local code to real cloud resources with live reloading. Its first versions were built on AWS CDK. [Version 3](https://sst.dev/blog/sst-v3) (August 2024) moved to Pulumi and Terraform providers, which opened it to hundreds of providers and made deploys faster, and it's now on version 4. The team behind it, now called Anomaly, also builds [[OpenCode]], an open-source coding agent. SST also offers a console for managing deployments.

## Level 1 — What it is (~20 min)

Know what SST adds on top of infrastructure as code.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/sst) (~1 min) — a framework, not just an IaC tool, and its move from CloudFormation to Pulumi and Terraform.
- [ ] **~15 min** · Read: [What is SST](https://sst.dev/docs/) (SST docs, ~6 min) — components, linking resources to your code, and the development mode.

## Level 2 — Deploy an app (~35 min)

Deploy a small API with its resources, and develop against it live.

- [ ] **~35 min** · **Do:** Follow [API on AWS with SST](https://sst.dev/docs/start/aws/api) (SST docs) to create an API backed by a storage bucket. Run it in development mode, change the code and see the change live, then deploy it to a stage and remove it afterwards to avoid costs. Done when you can say how SST compares with how you define infrastructure today.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [SST](https://www.thoughtworks.com/radar/languages-and-frameworks/sst) now that you know the topic.

## Related blips

- **[[Infrastructure as code]]**: the practice SST builds on, as a framework rather than just a tool.
- **[[Terraform]]**: SST now uses Terraform providers, bridged through Pulumi.
- **[[Pulumi]]**: the deployment engine SST v3 is built on.
