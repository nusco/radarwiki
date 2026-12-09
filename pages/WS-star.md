- **Blip:** [WS-*](https://www.thoughtworks.com/radar/platforms/ws)
- **Time:** ~20 minutes
- **Radar edition:** April 2010 to May 2013 (seven editions)
- **Quadrant:** Platforms
- **Ring:** Caution
- **Updated:** 2026-12-07
- **Status:** #undone

Few new systems use the WS-* standards, so this is a quick historical plan.

---

## Current state (late 2026)

"WS-*" was the family of web services standards built on SOAP and XML in the 2000s: WS-Security, WS-ReliableMessaging, WS-AtomicTransaction and dozens more, written by vendor committees. The basic layer, SOAP with WSDL descriptions, worked reasonably well across vendors, but the rest of the stack grew so large and complex that few developers could use it. The Radar kept WS-* on Hold (currently Caution) for years and pointed to simpler web techniques, such as REST and OAuth. That view won: new APIs are HTTP and JSON, with gRPC and GraphQL for some uses. SOAP survives in older enterprise, banking and government integrations, so you can still meet it, but nobody extends the stack anymore.

## Level 1 — Why the stack lost (~20 min)

What went wrong with WS-*, from a critic who was there.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/ws) (~2 min) — read the July 2011 and January 2011 versions. Note the line the Radar draws between the Basic Profile and everything beyond it.
- [ ] **~10 min** · Read: [The Loyal WS-Opposition](https://www.tbray.org/ongoing/When/200x/2004/09/18/WS-Oppo) (Tim Bray, Sep 2004, ~3 min) — one of the authors of XML explains why he opposes the WS-* stack. Compare his complaints with the Radar's.

## Wrap-up

This plan covers it. The simpler alternative is in [[Web as platform]], and the middleware that usually came with WS-* is in [[ESB]].

## Review the blip

- [ ] **~5 min** · Re-read [WS-*](https://www.thoughtworks.com/radar/platforms/ws) now that you know the topic.

## Related blips

- **[[Web as platform]]**: the blip names the simpler web techniques that it prefers to WS-*.
- **[[OAuth]]**: one of the web techniques that the blip names as a simpler alternative.
- **[[ESB]]**: the integration products that usually came with the WS-* stack, also on Hold.
