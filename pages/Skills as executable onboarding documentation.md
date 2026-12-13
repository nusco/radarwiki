- **Blip:** [Skills as executable onboarding documentation](https://www.thoughtworks.com/radar/techniques/skills-as-executable-onboarding-documentation)
- **Time:** ~1 hour
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know how to write [[Agent Skills]].

---

## Current state (late 2026)

Developers have long automated onboarding with a script, like the `./go` script that Thoughtworks consultants praised in 2014, plus a README for the steps that can't be scripted. In April 2026 the Radar suggested a skill that does both: the agent runs the scriptable steps and handles the rest with judgment, adapting to the state of the machine and the codebase. The same idea applies to libraries and platforms that ship skills for their users, through registries like Tessl. Teams had first done this with MCP servers, and are moving to skills. It isn't in the November 2026 Radar.

## Level 1 — From scripts to skills (~20 min)

Explain what a skill adds to a setup script and a README.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/skills-as-executable-onboarding-documentation) (~2 min) — the three levels: a codebase's setup, a library's or API's documentation, and onboarding to an internal platform.
- [ ] **~15 min** · Read: [In Praise of the ./go Script - Part I](https://www.thoughtworks.com/insights/blog/praise-go-script-part-i) (Pete Hodgson, Thoughtworks, Nov 2014, ~4 min) — the script the blip compares a setup skill to: one entry point that gets a new developer from a fresh checkout to a working build. Notice the steps a script can't do well, because that's where a skill helps.

## Level 2 — Write one (~40 min)

Turn a project's setup instructions into a skill, and test it on a fresh checkout.

- [ ] **~40 min** · **Do:** Pick a project of yours with setup instructions in its README. Write a `setup` skill that reads the current state (which tools are installed, which versions, whether the database is running) and gets a new developer to a passing test run, using scripts for the deterministic steps and instructions for the steps that need judgment. Test it on a fresh clone, ideally on a colleague's machine. Done when the skill has worked once without help, and you've noted one place where it noticed something a README would have missed.

## Wrap-up

This plan covers it. Like any documentation, a setup skill goes stale, but it fails loudly when it does, which a README doesn't. Shared instructions for a whole team are covered in [[Curated shared instructions for software teams]].

## Review the blip

- [ ] **~5 min** · Re-read [Skills as executable onboarding documentation](https://www.thoughtworks.com/radar/techniques/skills-as-executable-onboarding-documentation) now that you know the topic.

## Related blips

- **[[Agent Skills]]**: the format that onboarding skills are written in.
- **[[Curated shared instructions for software teams]]**: another way to share know-how with a team's agents, through committed instruction files.
- **[[Context engineering]]**: skills load onboarding knowledge only when the agent needs it, a context engineering technique.
