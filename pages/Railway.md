- **Blip:** [Railway](https://www.thoughtworks.com/radar/platforms/railway)
- **Time:** ~50 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[Heroku]], the platform Railway is often compared with. The exercise needs a GitHub account.

---

## Current state (late 2026)

Railway is a platform as a service in the tradition of Heroku: you connect a GitHub repository or a Docker image, and it builds, deploys and runs it, together with databases like Postgres and Redis, with logs and metrics built in. Unlike front-end platforms like [[Vercel]], it runs any kind of backend service, and it bills by the resources you actually use. It belongs to the generation of platforms, with Render and Fly.io, that took over Heroku's customers as Heroku declined. Like them, it now also markets itself for deploying AI agents. The blip's caveat holds: for an app you'll host for years, compare costs carefully.

## Level 1 — What it is (~15 min)

Know what Railway handles for you, and in what terms.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/railway) (~1 min) — Heroku's heir for full-stack apps, and the advice on costs.
- [ ] **~10 min** · Read: [The Basics](https://docs.railway.com/platform/the-basics) (Railway docs, ~4 min) — the vocabulary: projects, services, variables, environments and volumes.

## Level 2 — Deploy with it (~35 min)

Deploy an app with a database, and see how changes reach production.

- [ ] **~35 min** · **Do:** Following [Quick Start Tutorial](https://docs.railway.com/quick-start) (Railway docs), deploy a small web app of yours from GitHub, and add a Postgres database to the same project, connected through a variable. Push a change and watch it deploy, then look at the logs and metrics. Done when the app is live and talks to the database, and you can estimate its monthly cost from Railway's usage page.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Railway](https://www.thoughtworks.com/radar/platforms/railway) now that you know the topic.

## Related blips

- **[[Heroku]]**: used to be the go-to platform for quick releases, and Railway is a modern alternative to it.
- **[[Vercel]]**: a deployment platform that's lightweight and easy to use, but designed for front-end applications.
- **[[Continuous deployment]]**: Railway's deployments integrate well with continuous deployment.
