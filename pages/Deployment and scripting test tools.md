- **Blip:** [Deployment and scripting test tools](https://www.thoughtworks.com/radar/techniques/deployment-and-scripting-test-tools)
- **Time:** ~40 minutes
- **Radar edition:** October 2012
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-11
- **Status:** #undone

This plan builds on [[Infrastructure as code]], and assumes that you've written automated tests for application code.

---

## Current state (late 2026)

By 2012, deployment scripts and infrastructure code held more and more logic, but almost nobody tested them. The blip names two tools: Pester, which tests PowerShell, and TOFT, which tested Chef and Puppet code. TOFT disappeared, but Pester became the standard testing framework for PowerShell, and the idea spread to every infrastructure tool. Test Kitchen, Serverspec and InSpec tested servers, Terratest (2018) tests Terraform by creating real infrastructure and checking it, and Terraform now has a built-in `test` command. Static analysis tools that check infrastructure code for mistakes and security issues are now part of most pipelines. Testing infrastructure is still harder and slower than testing application code, because the real thing is a cloud account, not a function.

## Level 1 — Why and how to test infrastructure code (~40 min)

The kinds of tests that infrastructure code needs.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/deployment-and-scripting-test-tools) (~1 min).
- [ ] **~15 min** · Read: [Automated Testing for Terraform, Docker, Packer, Kubernetes, and More](https://www.infoq.com/news/2019/11/automated-testing-infrastructure) (Steef-Jan Wiggers, InfoQ, Nov 2019, ~4 min) — a summary of Yevgeniy Brikman's talk on testing infrastructure code, from static analysis to end-to-end tests. Note how the test pyramid still applies, with much more expensive tests at the top.
- [ ] **~20 min** · **Do:** Pick a deployment script or infrastructure configuration you know. List three things that could go wrong with it, and for each one, choose the cheapest kind of test that would catch it: static analysis, a unit test, or a test that deploys real infrastructure. Done when you've decided which one test you'd write first.

## Wrap-up

This plan covers it. Testing PowerShell has its own blip, [[Pester]], and testing infrastructure with Terraform has [[Terratest]].

## Review the blip

- [ ] **~5 min** · Re-read [Deployment and scripting test tools](https://www.thoughtworks.com/radar/techniques/deployment-and-scripting-test-tools) now that you know the topic.

## Related blips

- **[[Pester]]**: the PowerShell testing framework that the blip names.
- **[[Windows infrastructure automation]]**: a technique from the same edition, whose PowerShell scripts are the kind of code the blip wants tested.
- **[[Terratest]]**: a later tool for testing infrastructure code.
