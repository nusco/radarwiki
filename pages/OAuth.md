- **Blip:** [OAuth](https://www.thoughtworks.com/radar/platforms/oauth)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2010 to July 2011 (four editions)
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you know how HTTP requests and redirects work. OAuth is now everywhere, so the plan gets more time than most blips of its age.

---

## Current state (late 2026)

OAuth lets a user give one application limited access to their data in another, without handing over a password: think of "Allow this app to see your photos". When the blip appeared, OAuth 1.0 was about to become an RFC, and the Radar kept it in Assess because implementations were fragmented and OAuth 2.0 was coming. OAuth 2.0, published in 2012, won, though its lead editor quit in protest, calling it too loose and complex. It became the standard for API authorization, and OpenID Connect (2014) built login on top of it, behind every "Sign in with Google" button. Since then, best practices have tightened: the PKCE extension is now recommended for every client, and older flows are discouraged. OAuth 2.1, still a draft, collects these changes, and it's what the [[Model Context Protocol (MCP)]] uses to authorize access to remote servers.

## Level 1 — Delegated access (~5 min)

The problem OAuth solves.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/oauth) (~3 min) — read the July 2011 and April 2010 versions. The 2011 version has a clear example: letting a social network access your photos on a photo-sharing site.

## Level 2 — How OAuth 2.0 works (~1 hour 10 min)

The roles and flows of OAuth 2.0, and what they look like on the wire.

- [ ] **~40 min** · Read: [OAuth 2 Simplified](https://aaronparecki.com/oauth-2-simplified/) (Aaron Parecki, ~13 min) — the best-known introduction to OAuth 2.0, by one of the editors of its newer specs. Read "Roles", "Creating an App", "Authorization" and "Web Server Apps", and skim the rest. Note the role of each party: client, resource server, authorization server and resource owner.
- [ ] **~30 min** · **Do:** In the [OAuth 2.0 Playground](https://www.oauth.com/playground/) (Aaron Parecki, oauth.com), register a client and a user, then run the "Authorization Code" and "PKCE" flows step by step. Done when you can explain what the authorization code is for, and what attack PKCE prevents.

## If you have extra time

- [ ] **~25 min** · Read: [OAuth 2.0 and the Road to Hell](https://web.archive.org/web/20150104223414/http://hueniverse.com/2012/07/26/oauth-2-0-and-the-road-to-hell/) (Eran Hammer, Jul 2012, archived copy, ~8 min) — the lead editor of OAuth 2.0 explains why he resigned and removed his name from the spec. It's a one-sided view, but it explains why OAuth 2.0 is a framework with many options rather than a tight protocol.

## Wrap-up

This plan covers the essentials. Login built on OAuth is covered in [[OpenID Connect]], which has its own blip.

## Review the blip

- [ ] **~5 min** · Re-read [OAuth](https://www.thoughtworks.com/radar/platforms/oauth) now that you know the topic.

## Related blips

- **[[OpenID Connect]]**: the identity layer built on OAuth 2.0, for logging users in.
- **[[Web as platform]]**: the January 2011 version of that blip lists OAuth among the commodity pieces of the web.
- **[[WS-star|WS-*]]**: the heavyweight web services standards that the Radar contrasted with simpler techniques such as OAuth.
