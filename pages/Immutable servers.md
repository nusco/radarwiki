- **Blip:** [Immutable servers](https://www.thoughtworks.com/radar/tools/immutable-servers)
- **Time:** ~40 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-11
- **Status:** #undone

This plan builds on [[Infrastructure as code]] and [[Manual infrastructure management]], which cover snowflake servers and rebuilding servers from code.

---

## Current state (late 2026)

An immutable server is never changed once it's running: to deploy a new version or a fix, you build a new server image and replace the old servers with it. The earlier idea of the phoenix server, which you can rebuild from scratch at any time, still allowed changes in place. Immutable servers forbid them, so the servers can't drift from their configuration. In 2013, this meant baking virtual machine images with tools like Packer. Docker arrived the same year, and containers made the idea the default: a container image is immutable, and a deployment replaces containers instead of changing them. Kubernetes, minimal operating systems like Talos Linux, and serverless platforms all take it for granted. The original blip's lessons still apply to the virtual machines that remain.

## Level 1 — Replace, don't repair (~40 min)

Why you'd forbid changes to a running server.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/immutable-servers) (~1 min) — the May 2013 version.
- [ ] **~15 min** · Read: [Immutable Server](https://martinfowler.com/bliki/ImmutableServer.html) (Kief Morris, martinfowler.com, Jun 2013, ~4 min) — the definition, how it differs from a phoenix server, and the practical problems, such as where to keep data and logs.
- [ ] **~20 min** · Read: [Trash Your Servers and Burn Your Code: Immutable Infrastructure and Disposable Components](https://web.archive.org/web/20201208034457/http://chadfowler.com/2013/06/23/immutable-deployments.html) (Chad Fowler, Jun 2013, ~3 min) — the post that helped popularize "immutable infrastructure", written while it was still unusual. Note which of its predictions containers made ordinary.

## Wrap-up

This plan covers it. The tools that made immutable servers ordinary have their own blips, such as [[Docker]] and [[Packer]].

## Review the blip

- [ ] **~5 min** · Re-read [Immutable servers](https://www.thoughtworks.com/radar/tools/immutable-servers) now that you know the topic.

## Related blips

- **[[Infrastructure as code]]**: the technique that makes rebuilding servers from scratch possible.
- **[[Manual infrastructure management]]**: the habit that produces the "snowflake servers" the blip warns against.
- **[[Docker]]**: containers made immutable deployments the default.
- **[[Packer]]**: a tool for building the machine images that immutable servers are made from.
