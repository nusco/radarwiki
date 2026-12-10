- **Blip:** [PowerShell](https://www.thoughtworks.com/radar/tools/powershell)
- **Time:** ~1.5 hours
- **Radar edition:** July 2011 and March 2012
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This plan assumes that you know a Unix shell, such as Bash or Zsh.

---

## Current state (late 2026)

Windows was built for the mouse, which made it hard to manage hundreds of servers. In 2002, Jeffrey Snover proposed a shell for Windows administration in the "Monad Manifesto", and after years of resistance inside Microsoft, PowerShell shipped in 2006. Its big idea is that commands pass .NET objects to each other, instead of lines of text, so scripts read properties by name rather than parsing columns. PowerShell became the standard way to automate Windows, Exchange and later Azure. In 2016, Microsoft open-sourced it and made it run on Linux and macOS, and PowerShell 7 is the current, cross-platform version, while the older Windows PowerShell 5.1 still ships with Windows. Snover left Microsoft in 2022 and retired in 2026.

## Level 1 — A shell for Windows (~20 min)

Why Microsoft needed a shell, and how hard it was to get one.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/powershell) (~1 min) — the March 2012 version. Note what it says PowerShell brought to Windows: Unix-like scripting, across a server farm.
- [ ] **~15 min** · Read: [PowerShell architect retires after decades at the prompt](https://www.theregister.com/2026/01/22/powershell_snover_retires/) (Richard Speed, The Register, Jan 2026, ~4 min) — the story of PowerShell through its creator's career, from the Monad Manifesto and his demotion to the shell every Windows administrator uses.

## Level 2 — Objects, not text (~1 hour)

The idea that sets PowerShell apart from Unix shells.

- [ ] **~25 min** · Read: [Month of PowerShell - Embracing the Pipeline](https://sans.org/blog/month-of-powershell-embracing-the-pipeline) (Joshua Wright, SANS, Jul 2022, ~8 min) — how objects flow through a PowerShell pipeline, with examples you can type along. Note how a command can show only a few properties of an object while passing all of them on.
- [ ] **~35 min** · **Do:** [Install PowerShell](https://learn.microsoft.com/en-us/powershell/scripting/install/install-powershell) on your machine, whatever its operating system. Then list the five processes that use the most memory, showing only their name, ID and memory, first with `ps`, `sort` and `head` in your usual shell, then with `Get-Process`, `Sort-Object` and `Select-Object`. Finally, turn the PowerShell result into JSON with `ConvertTo-Json`. Done when you can say what each version would need if you wanted to add one more column.

## Wrap-up

This plan covers it, for someone who doesn't manage Windows. Automating Windows servers more broadly is covered in [[Windows infrastructure automation]].

## Review the blip

- [ ] **~5 min** · Re-read [PowerShell](https://www.thoughtworks.com/radar/tools/powershell) now that you know the topic.

## Related blips

- **[[Windows infrastructure automation]]**: a later blip on automating Windows environments, for which PowerShell is the basic tool.
- **[[Infrastructure as code]]**: PowerShell scripts were how many teams first applied the idea to Windows servers.
