- **Blip:** [Unleash](https://www.thoughtworks.com/radar/tools/unleash)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know what a feature toggle is. The exercise needs Docker.

---

## Current state (late 2026)

Unleash is an open-source feature flag platform, started in Norway in 2014 and now developed by a company of the same name, which offers a hosted version and enterprise features. It manages flags centrally, with SDKs for most languages that evaluate them locally, so a flag check doesn't need a network call, and with strategies for gradual rollouts, user segments and A/B tests. The Radar still recommends the [[Simplest possible feature toggle]] first, and Unleash for when many teams and many toggles make hand-made ones hard to manage. Its competitors include LaunchDarkly, the commercial leader, and open-source alternatives like Flagsmith and GrowthBook. [[OpenFeature]], the vendor-neutral standard API for feature flags, now has providers for Unleash, which lets you switch platforms more easily.

## Level 1 — Why a flag platform (~30 min)

Know how feature flags grow from a simple `if` into something that needs managing.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/unleash) (~1 min) — when hand-crafted toggles stop scaling, and Unleash's segmentation and gradual rollouts.
- [ ] **~25 min** · Read: the section "A Toggling Tale" of [Feature Toggles (aka Feature Flags)](https://martinfowler.com/articles/feature-toggles.html) (Pete Hodgson, martinfowler.com, Oct 2017, ~8 min for this section) — a story of one flag that becomes dynamic, then a canary release, then an A/B test, which is the journey a platform like Unleash supports.

## Level 2 — Roll out a feature (~30 min)

Run Unleash, and release a feature gradually.

- [ ] **~30 min** · **Do:** Run Unleash locally following the [Quickstart](https://docs.getunleash.io/get-started/quickstart) (Unleash docs). Create a flag, and wire it into a small app with the SDK for your language. Set a gradual rollout strategy to 10% of users, and check from the app which users see the feature. Then turn the flag off from the UI and see the app change without a redeploy. Done when you can explain how the SDK decides who gets the feature, and what happens to your app if the Unleash server goes down.

## Wrap-up

This plan covers it. The kinds of toggles and how to manage their lifecycle are covered in [[OpenFeature]], and the advice to start simple in [[Simplest possible feature toggle]].

## Review the blip

- [ ] **~5 min** · Re-read [Unleash](https://www.thoughtworks.com/radar/tools/unleash) now that you know the topic.

## Related blips

- **[[Simplest possible feature toggle]]**: the Radar's recommended approach, until scale makes hand-crafted toggles hard to manage.
