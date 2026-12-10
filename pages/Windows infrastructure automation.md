- **Blip:** [Windows infrastructure automation](https://www.thoughtworks.com/radar/techniques/windows-infrastructure-automation)
- **Time:** ~40 minutes
- **Radar edition:** March 2012 to January 2014 (four editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[PowerShell]] and [[Infrastructure as code]].

---

## Current state (late 2026)

In 2012, automating Windows servers was harder than automating Linux: tools like Puppet and Chef had weak Windows support, and administrators configured machines through dialog boxes. The blip pushed for command-line, scripted configuration instead. Things improved fast: Chef and Puppet caught up, and Microsoft added PowerShell Desired State Configuration (DSC) in 2013, a declarative way to describe a Windows machine's configuration. Ansible later added Windows support too. Today, Windows servers are increasingly replaced by Linux and managed cloud services, but where they remain, they're automated with the same infrastructure-as-code tools as everything else, and Microsoft released a cross-platform rewrite of DSC in 2025.

## Level 1 — Configuration as code, on Windows (~40 min)

How Microsoft brought declarative configuration to Windows.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/windows-infrastructure-automation) (~2 min) — read the October 2012 and January 2014 versions. Note what changed in the twelve months between them.
- [ ] **~25 min** · Read: [Configuration in a DevOps world - Windows PowerShell Desired State Configuration](https://devblogs.microsoft.com/powershell/configuration-in-a-devops-world-windows-powershell-desired-state-configuration/) (PowerShell Team, Microsoft, Nov 2013, ~7 min) — the introduction of DSC by the team that built it: a configuration written as code, applied by an agent on each machine. Compare it with the snowflake servers that the blip warns about.
- [ ] **~10 min** · **Do:** List the Windows machines, if any, in a system you know, and how each one is configured today: by hand, by script, or by a declarative tool. Done when you know which one is the riskiest to rebuild from scratch.

## Wrap-up

This plan covers it. The general practice is in [[Infrastructure as code]], and the shell behind it on Windows is in [[PowerShell]].

## Review the blip

- [ ] **~5 min** · Re-read [Windows infrastructure automation](https://www.thoughtworks.com/radar/techniques/windows-infrastructure-automation) now that you know the topic.

## Related blips

- **[[PowerShell]]**: the shell that both versions of the blip name as the basis of Windows automation.
- **[[Puppet]]**: one of the configuration tools whose Windows support the January 2014 version praises.
- **[[Infrastructure as code]]**: the practice that the blip applies to Windows.
