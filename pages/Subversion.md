- **Blip:** [Subversion](https://www.thoughtworks.com/radar/tools/subversion)
- **Time:** ~30 minutes
- **Radar edition:** January 2010 to July 2011 (five editions)
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-02
- **Status:** #undone

Few teams still choose Subversion, so this is a quick historical plan.

---

## Current state (late 2026)

Subversion (SVN), started in 2000 as "a better CVS", was the standard version control tool of the 2000s. The Radar moved it back to Adopt in 2011, as a solid choice for teams that didn't need the power of Git or Mercurial. Then Git took over almost everywhere. Subversion is still maintained by the Apache Software Foundation, and it survives in older corporate codebases and in fields with large binary files, such as games, where its file locking is useful. For most developers today, it matters as the model that distributed version control reacted against.

## Level 1 — Versions versus changes (~30 min)

How centralized version control works, and why Git users find it strange.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/subversion) (~2 min) — read the July 2011 version, where Subversion moves back to Adopt.
- [ ] **~25 min** · Read: [Subversion Re-education](https://hginit.github.io/00.html) (Joel Spolsky, HgInit, 2010, archived copy, ~10 min) — the opening chapter of a Mercurial tutorial, written for Subversion users. It explains how Subversion works, central server and all, and why its model of branching and merging was painful.

## Wrap-up

This plan covers it. The story of the tools that replaced Subversion is in [[Distributed version control]].

**Left out from the blip:** GitHub, which the July 2011 version introduces. It's covered in [[Distributed version control]].

## Review the blip

- [ ] **~5 min** · Re-read [Subversion](https://www.thoughtworks.com/radar/tools/subversion) now that you know the topic.

## Related blips

- **[[Distributed version control]]**: the two blips shared their text, and compared Subversion with Git and Mercurial.
- **[[Git]]**: the tool that replaced Subversion in most teams.
