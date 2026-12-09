- **Blip:** [Git](https://www.thoughtworks.com/radar/tools/git)
- **Time:** ~2 hours
- **Radar edition:** August 2010 to March 2012 (four editions)
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-09
- **Status:** #undone

This plan assumes that you use Git every day, and that you've studied [[Distributed version control]]. It's about how Git came to be and how it works inside, not about its commands.

---

## Current state (late 2026)

Linus Torvalds wrote Git in a few days in April 2005, after the Linux kernel lost free access to BitKeeper, the commercial tool it used. When the blip appeared, Git and Mercurial were the two front-runners among distributed tools. Git won, largely thanks to GitHub, and it's now the version control system of almost every developer. Junio Hamano has maintained it since mid-2005. Git's commands are famously hard to learn, but its core model, a graph of immutable commits, has proven so solid that new tools such as Jujutsu keep Git's storage and only replace the interface on top of it.

## Level 1 — Where Git came from (~40 min)

Why Git exists, and why it looks the way it does.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/git) (~2 min) — read the March 2012 and January 2011 versions. Note the warning that Git "should be used with respect".
- [ ] **~35 min** · Read: [Git turns 20: A Q&A with Linus Torvalds](https://github.blog/open-source/git/git-turns-20-a-qa-with-linus-torvalds/) (Taylor Blau, GitHub, Apr 2025, ~15 min) — Torvalds tells how he built Git for his own needs in the kernel, which design choices he got right, and why he handed it over so soon. It explains a lot of Git's quirks.

## Level 2 — The model behind the commands (~1.5 hours)

Understand the few ideas that Git is built on, so that its commands stop being magic.

- [ ] **~45 min** · Read: [The Git Parable](https://tom.preston-werner.com/2009/05/19/the-git-parable.html) (Tom Preston-Werner, May 2009, ~18 min) — a GitHub founder invents a Git-like system step by step: snapshots, commits that point to their parents, branches as labels, content-addressed storage. It's a teaching story, not real history, but it shows why each idea is there.
- [ ] **~45 min** · **Do:** In a new scratch repository, make two commits, create a branch, and commit on it. Then look inside `.git`: use `git cat-file -p` to follow the chain from a branch to its commit, from the commit to its tree, and from the tree to a blob, and look at the branch's file in `.git/refs/heads`. Done when you can draw the graph of your repository's objects, and say which of them a new commit would add.

## If you have extra time

- [ ] **~1.5 hours** · Read: [Git from the inside out](https://maryrosecook.com/blog/post/git-from-the-inside-out) (Mary Rose Cook, ~25 min) — a more precise tour of the same graph, which follows what each command does to the files in `.git`, including merges, fetches and pushes.

## Wrap-up

This plan covers it, for a daily user of Git. How Git spread through open source is in [[GitHub]], and its old rival is in [[Mercurial]].

## Review the blip

- [ ] **~5 min** · Re-read [Git](https://www.thoughtworks.com/radar/tools/git) now that you know the topic.

## Related blips

- **[[Distributed version control]]**: the general blip that came first. In January 2011, the Radar narrowed it to Git and Mercurial.
- **[[GitHub]]**: the blip credits GitHub with Git's popularity.
- **[[Mercurial]]**: the other distributed tool that the Radar recommended next to Git.
- **[[Jujutsu]]**: a recent version control tool that uses Git's storage under a simpler interface.
