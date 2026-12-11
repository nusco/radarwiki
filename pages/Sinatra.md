- **Blip:** [Sinatra](https://www.thoughtworks.com/radar/languages-and-frameworks/sinatra)
- **Time:** ~40 minutes
- **Radar edition:** October 2012 to January 2014 (three editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-11
- **Status:** #undone

This plan assumes that you know some Ruby, or can read it.

---

## Current state (late 2026)

Sinatra (2007), by Blake Mizerany, is a tiny Ruby web framework: an application can be a single file, where each route is a line like `get '/hello' do ... end`. Next to Rails, which gave you everything, it showed that a web service could be just a few routes, and it inspired micro-frameworks in other languages, most famously Express for Node.js, as well as Scalatra and others that the blip names. That style is now everywhere: Express, Flask and FastAPI in Python, and the minimal APIs of ASP.NET all look like Sinatra. Sinatra itself is still maintained and used, mostly for small services and internal tools, while most Ruby web development stays on Rails.

## Level 1 — A web app in one file (~40 min)

What a micro-framework looks like, and why it caught on.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/sinatra) (~1 min) — the January 2014 version. Note the list of similar frameworks in other languages.
- [ ] **~10 min** · Skim: [Sinatra](https://github.com/sinatra/sinatra) (Sinatra README, GitHub) — read the opening example and the "Routes" section.
- [ ] **~25 min** · **Do:** Write a small Sinatra app with two routes, one that returns plain text and one that returns JSON built from a URL parameter, and run it locally. You need Ruby installed. Done when both routes work, and you can say what you'd miss from a full framework if the app grew.

## Wrap-up

This plan covers it. The trend toward small, focused frameworks is also in [[JavaScript micro frameworks]].

## Review the blip

- [ ] **~5 min** · Re-read [Sinatra](https://www.thoughtworks.com/radar/languages-and-frameworks/sinatra) now that you know the topic.

## Related blips

- **[[JavaScript micro frameworks]]**: the same move toward small frameworks, on the client side.
- **[[Microservices]]**: micro-frameworks like Sinatra suit small services that do one thing.
- **[[Ruby]]**: the language Sinatra is written in.
