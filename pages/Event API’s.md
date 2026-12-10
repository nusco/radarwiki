- **Blip:** [Event API’s](https://www.thoughtworks.com/radar/techniques/event-api-s)
- **Time:** ~1 hour
- **Radar edition:** July 2011 and March 2012
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This plan focuses on webhooks. The blip's other option, a feed of events that clients poll, is covered in [[ATOM]].

---

## Current state (late 2026)

The blip asked API designers to tell clients when something happens, not just answer questions. Of its two options, webhooks won: the API calls a URL that the client registered, with an HTTP POST. Jeff Lindsay named the idea in 2007, and GitHub, Stripe, Slack and nearly every SaaS product now offer webhooks. Atom-style feeds that clients poll lost out, although the idea of an ordered log of events that consumers read at their own pace lives on in tools like Kafka. Webhooks proved easy to start and hard to get right: deliveries fail, arrive twice or out of order, and need signatures so the receiver can trust them. The Standard Webhooks specification (2023) collects the conventions that well-run providers converged on.

## Level 1 — Callbacks for the web (~20 min)

Where webhooks came from, and why they're so simple.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/event-api-s) (~1 min) — the March 2012 version. Note the two forms it offers, and what it says each is good for.
- [ ] **~15 min** · Read: [Web hooks to revolutionize the web](https://progrium.xyz/articles/2007/web-hooks-to-revolutionize-the-web) (Jeff Lindsay, May 2007, ~4 min) — the post that named webhooks, as the web's answer to Unix pipes.

## Level 2 — Webhooks in practice (~45 min)

What it takes to offer webhooks that clients can rely on.

- [ ] **~35 min** · Read: [Should You Build a Webhooks API?](https://brandur.org/webhooks) (Brandur Leach, Sep 2017, ~12 min) — an engineer who worked on Stripe's API on what webhooks are good for, and their costs: failed deliveries, ordering, security, and clients that go down. Note his alternative, an event log that clients read, which brings back the blip's second option.
- [ ] **~10 min** · Skim: [Standard Webhooks](https://www.standardwebhooks.com/) (Standard Webhooks contributors) — the conventions in short: an ID for each message, a timestamp, and a signature. Check which of Leach's problems they solve.

## Wrap-up

This plan covers it. Polling a feed of events, the blip's other option, is in [[ATOM]].

## Review the blip

- [ ] **~5 min** · Re-read [Event API’s](https://www.thoughtworks.com/radar/techniques/event-api-s) now that you know the topic.

## Related blips

- **[[ATOM]]**: the blip suggests an Atom feed as the alternative to webhooks.
- **[[Casual management of webhooks]]**: a later blip on the risks of webhooks that nobody tracks.
- **[[Web as platform]]**: event APIs extend the idea of building integrations on plain web technologies.
