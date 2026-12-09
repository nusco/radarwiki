- **Blip:** [ASP](https://www.thoughtworks.com/radar/tools/asp)
- **Time:** ~25 minutes
- **Radar edition:** January 2010 to August 2010 (three editions)
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-02
- **Status:** #undone

The blip is named "ASP", but its text is about ASP.NET MVC. Its successor is still in wide use, but the 2010 debate is long settled, so this is a quick historical plan.

---

## Current state (late 2026)

Microsoft's original web framework, ASP.NET Web Forms, hid HTTP behind page events and server controls, which made web apps hard to test. ASP.NET MVC (1.0 in early 2009) brought the model-view-controller style of Rails and the Java frameworks to .NET, and Microsoft released its source under an open-source license, a big change for the company at the time. In 2016, ASP.NET Core rebuilt the whole stack as a cross-platform, open-source framework, and merged MVC into it, together with newer options like Razor Pages, Blazor and minimal APIs. Web Forms never moved to the new platform.

## Level 1 — ASP.NET MVC in its time (~25 min)

Why the Radar recommended moving from Web Forms to MVC.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/asp) (~1 min) — the August 2010 version. Note the two reasons it gives: testability, and the open-source license.
- [ ] **~15 min** · Read: [Comparing Web Forms And ASP.NET MVC](https://learn.microsoft.com/en-us/archive/msdn-magazine/2009/brownfield/dino-esposito-on-comparing-web-forms-with-asp-net-mvc) (Dino Esposito, *MSDN Magazine*, Jul 2009, ~13 min) — a fair comparison from the time, by a well-known ASP.NET author. Read the sections "Drawbacks of Web Forms" and "Benefits of ASP.NET MVC", where testability comes up.
- [ ] **~5 min** · Read: [Microsoft ASP.NET MVC 1.0 is now Open Source MS-PL](https://www.hanselman.com/blog/microsoft-aspnet-mvc-10-is-now-open-source-mspl) (Scott Hanselman, Apr 2009, ~2 min) — the difference between "source opened" and open source, and why this was news.

## Wrap-up

This plan covers it. If you work with .NET today, the modern framework is covered in [[dotNET Core|.NET Core]].

## Review the blip

- [ ] **~5 min** · Re-read [ASP](https://www.thoughtworks.com/radar/tools/asp) now that you know the topic.

## Related blips

- **[[C-sharp 4.0|C# 4.0]]**: the language that ASP.NET MVC applications were written in, on the Radar at the same time.
- **[[dotNET Core|.NET Core]]**: the cross-platform, open-source rewrite of .NET that ASP.NET MVC was merged into.
