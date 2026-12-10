- **Blip:** [PSake](https://www.thoughtworks.com/radar/tools/psake)
- **Time:** ~15 minutes
- **Radar edition:** March 2012 to May 2013 (three editions)
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

PSake is a niche tool today, so this is a quick plan. It assumes [[PowerShell]].

---

## Current state (late 2026)

In 2012, .NET builds were usually written in MSBuild's XML. PSake (pronounced "sake", like the Japanese drink) let developers write build tasks and their dependencies as a PowerShell script instead, in the style of Ruby's Rake. It fit the Radar's preference for language-based build tools over XML. PSake is still maintained, but .NET builds changed around it: the `dotnet` command line and simpler project files took over most of the work, and CI services describe the rest in YAML. Teams that want builds in code now often use Cake or NUKE, which let them write build scripts in C#.

## Level 1 — Builds as PowerShell scripts (~15 min)

What PSake looks like, and why the Radar liked it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/psake) (~1 min) — the May 2013 version. Note what it says PSake replaces.
- [ ] **~10 min** · Skim: [psake](https://github.com/psake/psake) (psake maintainers, README) — the idea and a short example of tasks with dependencies. Compare it with the Gradle build script you wrote in [[Gradle]], if you did.

## Wrap-up

This plan covers it. The argument for language-based build tools is in [[Gradle]] and [[Rake for Java & .NET]].

## Review the blip

- [ ] **~5 min** · Re-read [PSake](https://www.thoughtworks.com/radar/tools/psake) now that you know the topic.

## Related blips

- **[[PowerShell]]**: the language that PSake build scripts are written in.
- **[[Rake for Java & .NET]]**: the Ruby build tool that inspired PSake's syntax.
- **[[NuGet]]**: another .NET tool that the Radar recommended in the same editions.
