- **Blip:** [Continuous integration in the cloud](https://www.thoughtworks.com/radar/platforms/continuous-integration-in-the-cloud)
- **Time:** ~25 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan: hosted CI is now the default.

---

## Current state (late 2026)

In 2012, most teams ran their own CI server, such as Jenkins or CruiseControl, on a machine that somebody had to maintain. Hosted services like Travis CI (2011), which built every commit on a GitHub repository for free if the project was open source, showed that CI could just be a service. The blip's prediction came true, but the winners changed. Travis CI dominated open source for years, then cut its free tier in 2020, just as GitHub Actions (announced in 2018) offered CI built into the place where the code already lived. Today, most projects use the CI of their code host, such as GitHub Actions or GitLab CI, or a dedicated service like CircleCI. Self-hosted CI survives where security, cost or special hardware demand it.

## Level 1 — From your own server to a service (~25 min)

What hosted CI gave a real project, and why services come and go.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/continuous-integration-in-the-cloud) (~1 min) — the May 2013 version.
- [ ] **~20 min** · Read: [Bye bye Travis CI](https://daniel.haxx.se/blog/2021/06/14/bye-bye-travis-ci/) (Daniel Stenberg, Jun 2021, ~7 min) — the maintainer of curl on eight years of hosted CI: what it changed for the project, and why it left Travis CI. Note how a project can come to depend on a service it doesn't control.

## Wrap-up

This plan covers it. Today's dominant hosted CI has its own blip, [[GitHub Actions]].

## Review the blip

- [ ] **~5 min** · Re-read [Continuous integration in the cloud](https://www.thoughtworks.com/radar/platforms/continuous-integration-in-the-cloud) now that you know the topic.

## Related blips

- **[[GitHub Actions]]**: the CI service built into GitHub, which took over much of what hosted CI services did.
- **[[CircleCI]]**: a hosted CI service that the Radar featured later.
- **[[Automated deployment pipeline]]**: a technique from the same edition, which needs CI servers that support pipelines.
