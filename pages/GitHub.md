- **Blip:** [GitHub](https://www.thoughtworks.com/radar/tools/github)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** April 2010 to March 2012 (five editions)
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you've studied [[Distributed version control]], and that you've used Git a little. You'll need a GitHub account for the exercise.

---

## Current state (late 2026)

GitHub launched in 2008 as "social coding": Git hosting with profiles, forks and, above all, pull requests, which turned contributing to someone else's project into a few clicks. The Radar credited it with making Git the leading version control tool. GitHub became the center of open source, and much of corporate development too. Microsoft bought it in 2018, and it grew from a code host into a whole platform: GitHub Actions for CI/CD, security scanning, and Copilot, the AI coding assistant, launched in 2021. Pull requests are now the default way most teams review code, including code written by coding agents. GitLab and Bitbucket are its main competitors.

## Level 1 — Social coding (~45 min)

What GitHub added to Git, and the workflow it made popular.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/github) (~2 min) — read the March 2012 and January 2011 versions. Note why the Radar thinks enterprises used GitHub.
- [ ] **~40 min** · Read: [GitHub Flow](https://scottchacon.com/2011/08/31/github-flow/) (Scott Chacon, Aug 2011, ~13 min) — one of GitHub's founders describes how GitHub itself worked: short-lived branches, pull requests for every change, and deploying many times a day. It's the post that made "GitHub flow" a standard, as a simpler alternative to the git-flow branching model.

## Level 2 — The pull request (~20 min)

Go through the workflow yourself.

- [ ] **~20 min** · **Do:** In a repository of yours on GitHub, or a new one, follow GitHub flow for one small change: create a branch, commit, push, open a pull request, review your own diff and leave a comment on a line, then merge and delete the branch. Done when the change is on the main branch, and you can say which steps of Chacon's process your team skips, or adds.

## Wrap-up

This plan covers it. GitHub's automation platform has its own blip, [[GitHub Actions]].

## Review the blip

- [ ] **~5 min** · Re-read [GitHub](https://www.thoughtworks.com/radar/tools/github) now that you know the topic.

## Related blips

- **[[Git]]**: the March 2012 version says that Git's popularity is supported by GitHub.
- **[[Distributed version control]]**: the January 2011 version calls GitHub one of the main reasons why Git became the leading distributed version control tool.
- **[[GitHub Actions]]**: GitHub's CI/CD platform, a later blip.
- **[[Jujutsu]]**: a newer version control system that works with Git repositories hosted on GitHub.
