- **Blip:** [Server-driven UI](https://www.thoughtworks.com/radar/techniques/server-driven-ui)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** March 2022, October 2022 and April 2026
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know how native mobile apps are built and released.

---

## Current state (late 2026)

Server-driven UI (SDUI) became a hot topic in mobile development around 2021, when Airbnb, Lyft and others described their in-house frameworks: the server sends the structure of a screen, and the app renders it from a library of native components, so many changes skip the app store review. The Radar was cautious at first, having seen "horrendous, overly configurable messes", and moved the technique back to Trial in April 2026, because the patterns had stabilized. It's still mostly a big-company technique: there's no dominant open-source framework, so most teams build their own. It isn't in the November 2026 Radar.

## Level 1 — What it is (~10 min)

Explain how SDUI splits the work between the server and the app, and what it buys.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/server-driven-ui) (~4 min for all versions) — read the April 2026 version, then the 2022 ones, to see why the Radar was wary, and what changed its mind.

## Level 2 — How it works (~35 min)

Follow a real SDUI system from the data model to the rendered screen.

- [ ] **~35 min** · Read: [A Deep Dive into Airbnb's Server-Driven UI System](https://medium.com/airbnb-engineering/a-deep-dive-into-airbnbs-server-driven-ui-system-842244c5f5) (Ryan Brooks, Airbnb Engineering, Jun 2021, 11 min) — the best-known write-up: a shared GraphQL schema for web, iOS and Android, built from *sections*, *screens* and *actions*. Notice how much shared infrastructure it takes. That's the investment the blip warns about.

## Level 3 — When it's worth it (~25 min)

Decide where SDUI pays off in an app, and where it doesn't.

- [ ] **~25 min** · **Do:** Pick a mobile app you work on or use often, and list its screens. Mark the ones that change often or differ per user (promotions, onboarding, home feeds) and the ones that are stable or need rich, custom interactions (a checkout, a map, an editor). For the first group, sketch the few section types the server would need to send. Then write down what you'd lose: offline behavior, debuggability, and the risk that the protocol grows into the "god-protocol" the blip warns about.

## If you have extra time

- [ ] **~2.5 hours** · Watch: [Server Driven UI - Streamlining Mobile Development and Release](https://www.infoq.com/presentations/sduie/) (Thomas Chao, InfoQ, 50 min) — a full talk on the trade-offs between SDUI approaches, and when SDUI is worth it at all. Watch it if your team is seriously considering building one.

## Wrap-up

This plan covers it for a generalist. If your team is about to build an SDUI framework, study two or three real systems first, since every company's solution is different.

## Review the blip

- [ ] **~5 min** · Re-read [Server-driven UI](https://www.thoughtworks.com/radar/techniques/server-driven-ui) now that you know the topic.

## Related blips

- **[[Micro frontends for mobile]]**: the 2022 blip calls it an earlier take on the same goal, scaling mobile development across teams.
- **[[SPA by default]]**: SDUI pushes back against doing everything client-side, the habit this blip cautions against.
