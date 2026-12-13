- **Blip:** [Claude Code plugin marketplace](https://www.thoughtworks.com/radar/tools/claude-code-plugin-marketplace)
- **Time:** ~35 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan builds on [[Agent plugin marketplace]], which covers the technique and has you build a marketplace. It assumes that you use [[Claude Code]].

A short plan, because the November 2026 blip covers the technique. This one only adds how a team rolls out a marketplace in Claude Code.

---

## Current state (late 2026)

Before plugins, teams shared commands, prompts and skills by copying them from wikis, and everyone ended up with a different version. Claude Code added plugins and Git-based marketplaces in late 2025, and by April 2026 teams were hosting their own internal marketplaces, which the Radar put in Trial. Other agents followed, like Cursor (now Grok Build) with its own team marketplace. In November 2026 the Radar widened the idea to any agent, in [[Agent plugin marketplace]]. This blip isn't in the November 2026 Radar.

## Level 1 — What it is (~5 min)

Say what problem a team marketplace solves.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/claude-code-plugin-marketplace) (~1 min) — version drift from copy-pasted instructions, and Git-based distribution as the fix.

## Level 2 — Roll it out to a team (~30 min)

Make a team's plugins available to everyone who works in a repository, and keep them up to date.

- [ ] **~10 min** · Skim: [Install and manage plugins](https://code.claude.com/docs/en/plugins/install) (Claude Code docs) — read "Choose an install scope" and "Keep plugins updated". The project scope is what a team uses: the setting is committed to the repository, so the plugin is enabled for everyone.
- [ ] **~20 min** · **Do:** Take the marketplace you built in [[Agent plugin marketplace]], or any marketplace you use, and enable one of its plugins at project scope in a repository you share. Commit the settings, then check, on a fresh clone or with a colleague, what they need to do to get the plugin, and how they'd receive an update. Write down the steps as onboarding instructions for your team.

## Wrap-up

This plan covers what's specific to Claude Code. The technique, and what to put in a marketplace, are covered in [[Agent plugin marketplace]] and [[Enterprise harness]].

## Review the blip

- [ ] **~5 min** · Re-read [Claude Code plugin marketplace](https://www.thoughtworks.com/radar/tools/claude-code-plugin-marketplace) now that you know the topic.

## Related blips

- **[[Cursor]]**: another coding agent with its own team plugin marketplace.
- **[[Agent Skills]]**: skills are among the main things a team shares through a marketplace.
