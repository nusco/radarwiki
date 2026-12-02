- **Blip:** [C# 4.0](https://www.thoughtworks.com/radar/languages-and-frameworks/c-4-0)
- **Time:** ~25 minutes
- **Radar edition:** January 2010 to January 2011 (four editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you can read Java or C#. A single language version from 2010 is history now, so the plan is short.

---

## Current state (late 2026)

C# 4.0 shipped with .NET 4 and Visual Studio 2010. The blip saw it as proof that C# was moving ahead of Java, borrowing from dynamic languages like Ruby: the `dynamic` keyword, named arguments and optional parameters. Named and optional parameters became everyday tools. `dynamic` turned out to be useful mostly for interop with COM, scripting languages and loosely typed data, and most C# code stays statically typed. C# kept evolving quickly, with async/await in C# 5 (2012), pattern matching and records later, and a new version every year alongside .NET (C# 14 came with .NET 10 in November 2025). Java eventually caught up on many features.

## Level 1 — A dynamic type in a static language (~25 min)

What C# 4.0 added, and why the blip compared it with Ruby.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/c-4-0) (~2 min) — the January 2011 version, the only one with text.
- [ ] **~20 min** · Read: [C# "dynamic"](https://learn.microsoft.com/en-us/archive/blogs/cburrows/c-dynamic) (Chris Burrows, C# compiler team, Oct 2008, ~7 min) — the feature explained on the day Microsoft announced it, with a look at what the compiler generates under the hood. Think about where you'd use `dynamic` in a statically typed language, and where you'd avoid it.

## Wrap-up

This plan covers it. Another .NET language from the same Radars is in [[F-sharp|F#]], and the web framework that ran on C# then is in [[ASP]].

**Left out from the blip:** the features of the previous release that it lists, such as lambdas and extension methods. They're now standard in most languages, Java included.

## Review the blip

- [ ] **~5 min** · Re-read [C# 4.0](https://www.thoughtworks.com/radar/languages-and-frameworks/c-4-0) now that you know the topic.

## Related blips

- **[[Java language end of life]]**: the other side of the blip's comparison: Java's slow progress while C# moved ahead.
- **[[F-sharp|F#]]**: the functional-first .NET language that the Radar tracked in the same years.
- **[[ASP]]**: ASP.NET MVC, the web framework that the Radar recommended on .NET at the time.
