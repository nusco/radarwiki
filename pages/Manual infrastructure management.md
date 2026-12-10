- **Blip:** [Manual infrastructure management](https://www.thoughtworks.com/radar/techniques/manual-infrastructure-management)
- **Time:** ~15 minutes
- **Radar edition:** July 2011 and March 2012
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

This is the negative side of [[Infrastructure as code]], so it's a quick plan that assumes that one.

---

## Current state (late 2026)

The blip warned against changing production by hand: clicking through firewall consoles, editing load balancer settings, and pasting SQL scripts into production databases. Infrastructure as code became the norm since then, but manual changes never quite went away. They come back as "just this once" fixes during an incident, as changes clicked in a cloud console, and now as changes that an AI agent makes with broad permissions. Tools can detect the result, called configuration drift, by comparing the real infrastructure with its code, as `terraform plan` does. Rebuilding servers from scratch, instead of patching them, prevents drift altogether.

## Level 1 — Why hand-made changes hurt (~15 min)

What goes wrong when production is changed by hand, and one radical cure.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/manual-infrastructure-management) (~1 min) — the March 2012 version. Note its fallback: if not fully automated, at least scripted and repeatable.
- [ ] **~10 min** · Read: [Phoenix Server](https://www.martinfowler.com/bliki/PhoenixServer.html) (Martin Fowler, Jul 2012, ~1 min) — written in the same year: a server should be able to burn down and rise again from its configuration, and rebuilding servers regularly is how you prove it can.

## Wrap-up

This plan covers it. The practice that replaces manual management is in [[Infrastructure as code]], and servers that are replaced instead of changed are in [[Immutable servers]].

## Review the blip

- [ ] **~5 min** · Re-read [Manual infrastructure management](https://www.thoughtworks.com/radar/techniques/manual-infrastructure-management) now that you know the topic.

## Related blips

- **[[Infrastructure as code]]**: the practice the Radar recommended instead.
- **[[Automate database deployment]]**: the blip singles out DBAs pasting SQL scripts into production, the problem this other blip addresses.
- **[[Immutable servers]]**: a later blip that takes the idea to its end: never change a server, replace it.
