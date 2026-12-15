- **Blip:** [Heroku](https://www.thoughtworks.com/radar/platforms/heroku)
- **Time:** ~1 hour 40 minutes
- **Radar edition:** January 2011 to March 2012 (three editions)
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-09
- **Status:** #undone

Heroku itself is winding down, but the way of building apps that it promoted is still the standard, so this plan spends most of its time on that. It builds on [[Google App Engine]], another early platform as a service.

---

## Current state (late 2026)

Heroku (2007) let developers deploy a web app with a `git push`, without thinking about servers, and it became the favorite platform of startups and Ruby developers. Salesforce bought it in 2010. Its engineers wrote down the rules that made apps easy to run on such a platform as "The Twelve-Factor App" (2011), which became a standard reference for cloud applications, and which Heroku turned into an open-source project in 2024. Heroku itself declined: Salesforce invested little in it, competitors like Render, Fly.io and Vercel copied its simplicity, and the free plan ended in 2022. In February 2026, Salesforce stopped selling new enterprise contracts and moved Heroku to a "sustaining engineering" model, with no new features.

## Level 1 — Deploy with a push (~20 min)

What made Heroku special, and what happened to it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/heroku) (~2 min) — read the January 2011 and March 2012 versions. Note what the Radar liked compared to other platforms: a standard stack, not a special programming model.
- [ ] **~15 min** · Read: [Salesforce puts Heroku out to PaaSture](https://www.theregister.com/2026/02/09/heroku_freeze/) (The Register, Feb 2026, ~6 min) — the end of Heroku's development, with some history and reactions from its users.

## Level 2 — The Twelve-Factor App (~1 hour 20 min)

The rules for building apps that a platform can run and scale for you.

- [ ] **~1 hour** · Read: [The Twelve-Factor App](https://12factor.net/) (Adam Wiggins and Heroku's engineers, 2011, ~20 min over twelve short pages) — each factor is a page: one codebase, explicit dependencies, configuration in the environment, stateless processes, logs as event streams, and so on. Note which ones containers and Kubernetes later took for granted.
- [ ] **~20 min** · **Do:** Take an application you work on, and check it against the twelve factors. Done when you've listed the factors it breaks, and picked the one that would hurt most if you moved the app to a new platform.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Heroku](https://www.thoughtworks.com/radar/platforms/heroku) now that you know the topic.

## Related blips

- **[[Google App Engine]]**: an earlier platform as a service, with the kind of platform-specific programming model that the January 2011 version contrasts with Heroku's standard stack.
- **[[Cloud Foundry]]**: an open-source platform as a service, inspired by Heroku, that enterprises could run themselves.
- **[[Ruby]]**: Heroku started as a platform for Ruby on Rails.
- **[[Railway]]**: a modern, full-stack alternative to Heroku for deploying applications quickly.
