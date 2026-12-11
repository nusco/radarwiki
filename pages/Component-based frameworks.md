- **Blip:** [Component-based frameworks](https://www.thoughtworks.com/radar/languages-and-frameworks/component-based-frameworks)
- **Time:** ~30 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Languages & Frameworks
- **Ring:** Caution
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick, mostly historical plan.

---

## Current state (late 2026)

The blip is about server-side frameworks like JavaServer Faces (JSF) and ASP.NET Web Forms, which brought the desktop programming model to the web: a page is a tree of stateful widgets with events like "button clicked", and the framework hides the HTTP requests behind it. The Radar put them on Hold (currently Caution), and history agreed. Developers moved to frameworks that embrace requests and plain HTML, such as Rails and ASP.NET MVC, and Microsoft left Web Forms out of .NET Core. The word "component" made a comeback with React (2013), but with a twist: React's components run in the browser, render plain HTML, and talk to the server through explicit requests, instead of pretending that the network isn't there. Some newer frameworks, such as Blazor Server and Phoenix LiveView, keep component state on the server again, this time over a persistent connection, so the blip's warning is worth remembering.

## Level 1 — Desktop widgets on the web (~30 min)

Why stateful components fit badly on top of HTTP.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/component-based-frameworks) (~1 min) — the May 2013 version.
- [ ] **~25 min** · Read: [What's Ailing ASP.NET Web Forms?](https://www.codemag.com/article/070183/What%E2%80%99s-Ailing-ASP.NET-Web-Forms) (Rick Strahl, CODE Magazine, Nov 2007, ~8 min for the part) — a respected ASP.NET expert, not a critic of the platform, lists its problems. Read only "Web Forms and Leaky Abstraction", "ViewState: The Evil Within" and "PostBacks". Note how much machinery it takes to fake state on a stateless protocol.

## Wrap-up

This plan covers it. The best-known Java example has its own blip, [[JSF]].

## Review the blip

- [ ] **~5 min** · Re-read [Component-based frameworks](https://www.thoughtworks.com/radar/languages-and-frameworks/component-based-frameworks) now that you know the topic.

## Related blips

- **[[JSF]]**: the Java framework that the Radar later put on Hold for the same reasons.
- **[[GWT]]**: another framework of the time that hid the web's own technologies behind a Java programming model.
- **[[RIA]]**: rich internet applications, another attempt to bring desktop-style interfaces to the web.
