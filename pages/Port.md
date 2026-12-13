- **Blip:** [Port](https://www.thoughtworks.com/radar/platforms/port)
- **Time:** ~45 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what an internal developer portal is, such as [[Backstage]].

---

## Current state (late 2026)

Internal developer portals give engineers one place to find services, owners and documentation, and to run self-service actions like creating a new service. Spotify's open-source Backstage made the idea popular, but running it takes a dedicated platform team. Port is a commercial alternative that offers the same capabilities as a product. The April 2026 Radar put it in Trial, for organizations that want a portal quickly with a small platform team, and noted that Port now exposes its catalog and actions to agents and IDEs through an API and MCP. Since then, Port has repositioned itself around AI, as a platform for an "AI software factory". It isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Know what Port provides, and how it's changing.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/port) (~1 min) — self-service, standards and a single source of truth, now reachable from the IDE through MCP.
- [ ] **~15 min** · Skim: [What is Port?](https://docs.port.io/) (Port docs) — the building blocks (blueprints, entities, scorecards, self-service actions) and the new focus on agents. Check the glossary for the terms.

## Level 2 — Build or buy? (~25 min)

Decide between a commercial portal and building your own.

- [ ] **~25 min** · **Do:** For an organization you know, list five things developers waste time on that a portal could fix, like finding a service's owner or creating a new repository with the right setup. For each, note whether Port's building blocks would cover it out of the box. Then compare two options: Port, or Backstage run by your own platform team. Write down the cost of each (licenses, people, time to first value) and the risk of depending on a vendor. Done when you've written a one-paragraph recommendation.

## Wrap-up

This plan covers it for a generalist. Treating the platform itself as a product, whatever tool you choose, is covered in [[Platform engineering product teams]].

## Review the blip

- [ ] **~5 min** · Re-read [Port](https://www.thoughtworks.com/radar/platforms/port) now that you know the topic.

## Related blips

- **[[Backstage]]**: the open-source developer portal that Port is the main commercial alternative to.
- **[[Platform engineering product teams]]**: the teams that build and run internal platforms and portals, whether built or bought.
