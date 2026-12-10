- **Blip:** [NuGet](https://www.thoughtworks.com/radar/tools/nuget)
- **Time:** ~25 minutes
- **Radar edition:** March 2012 to May 2013 (three editions)
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

NuGet is now simply part of .NET, so this is a quick plan.

---

## Current state (late 2026)

Until 2010, .NET developers added libraries to their projects by downloading DLL files and checking them into version control, while Ruby, Java and Linux developers had package managers. NuGet, launched in 2010 as an open-source project led by Microsoft's Phil Haack, filled the gap. The Radar moved it to Adopt in 2013. Today NuGet is built into the .NET command line and Visual Studio, and the nuget.org gallery hosts hundreds of thousands of packages. Like every public package registry, it has become a target for supply-chain attacks, such as malicious packages that imitate popular ones.

## Level 1 — Package management comes to .NET (~25 min)

What NuGet changed, from the person who led it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/nuget) (~2 min) — read the October 2012 and May 2013 versions. Note the other package managers it compares NuGet with.
- [ ] **~20 min** · Read: [Introducing NuGet Package Manager](https://haacked.com/archive/2010/10/06/introducing-nupack-package-manager.aspx) (Phil Haack, Oct 2010, ~6 min) — the launch post, written days after the project was renamed from NuPack. Note the pain it set out to remove, and the fact that Microsoft built it in the open, which was new at the time.

## Wrap-up

This plan covers it. The .NET community that pushed for tools like NuGet is covered in [[ALT.NET]].

## Review the blip

- [ ] **~5 min** · Re-read [NuGet](https://www.thoughtworks.com/radar/tools/nuget) now that you know the topic.

## Related blips

- **[[ALT.NET]]**: the .NET community that adopted open-source tools and practices from other platforms, which NuGet made easier.
- **[[PSake]]**: another .NET tool from the same editions, for build automation.
- **[[Maven]]**: the October 2012 version names Maven among the package managers of other platforms.
