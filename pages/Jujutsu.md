- **Blip:** [Jujutsu](https://www.thoughtworks.com/radar/tools/jujutsu)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you use [[Git]] every day, including branches and rebases.

---

## Current state (late 2026)

Jujutsu (its command is `jj`) is an open-source version control system started in 2019 by Martin von Zweigbergk, and now developed by him and others at Google, where it's used internally. It stores its data in ordinary Git repositories, so you can use it on a project while your teammates keep using Git, and push to GitHub as usual. Its model is simpler than Git's: the working copy is always a commit, there's no staging area, rebases happen automatically, conflicts can be committed and resolved later, and every operation can be undone. It has a devoted and growing following, and tools built for coding agents, like [[Agent Trace]] and [[Hunk]], have started to support it. It's still pre-1.0: commands and formats can change between releases.

## Level 1 — What it is (~30 min)

Know how Jujutsu's model differs from Git's.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/jujutsu) (~2 min) — Git as a storage backend, and first-class conflicts.
- [ ] **~25 min** · Read: [The Jujutsu version control system](https://neugierig.org/software/blog/2024/12/jujutsu.html) (Evan Martin, Dec 2024, ~8 min) — a short, big-picture introduction by the author of the Ninja build system, written because he found the docs too detailed. It explains the model without drowning you in commands.

## Level 2 — Use it (~1 hour)

Work on a real repository with `jj`, side by side with Git.

- [ ] **~1 hour** · **Do:** Read the first chapters of [Steve's Jujutsu Tutorial](https://steveklabnik.github.io/jujutsu-tutorial/) (Steve Klabnik), up to and including the part on working with branches and remotes, trying each command as you go. Then, in a clone of a project of yours, run `jj git init --colocate`, and do a small piece of work entirely in `jj`: make two changes, split or squash them, reorder them, and push one as a branch to your Git host. Done when you've done all that without touching `git`, and you can say which of your daily Git chores `jj` would make easier.

## Wrap-up

This plan covers it for a generalist. If you switch, the [Jujutsu docs](https://jj-vcs.github.io/jj/latest/) are the reference, including their page on Git compatibility.

## Review the blip

- [ ] **~5 min** · Re-read [Jujutsu](https://www.thoughtworks.com/radar/tools/jujutsu) now that you know the topic.

## Related blips

- **[[GitHub]]**: Jujutsu can push to and pull from existing Git servers and services, such as GitHub.
