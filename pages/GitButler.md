- **Blip:** [GitButler](https://www.thoughtworks.com/radar/tools/gitbutler)
- **Time:** ~50 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you use [[Git]] and pull requests daily.

---

## Current state (late 2026)

GitButler is a Git client from a company co-founded by Scott Chacon, a co-founder of GitHub and the author of *Pro Git*. Its central idea is "parallel branches" (originally called virtual branches): you work on several branches at once in the same working directory, and assign each change to a branch as you go, instead of stashing and switching. It also supports stacked branches, which turn a big change into a chain of small pull requests reviewed one at a time, and an undo history for everything. It works on top of any Git repository. Its source is public under the Functional Source License, which becomes MIT after two years. Since the blip, it has also repositioned as "version control for your agents", with a CLI and skills that let coding agents manage branches and commits, since agents often work on several things in parallel.

## Level 1 — What it is (~15 min)

Know how parallel branches differ from Git's single current branch.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/gitbutler) (~1 min) — virtual branches, pull request integration, and the remark that trunk-based development avoids the problem.
- [ ] **~10 min** · Read: [Parallel Branches](https://docs.gitbutler.com/features/branch-management/virtual-branches) (GitButler docs, ~2 min) and [Create stacked branches and pull requests](https://docs.gitbutler.com/features/branch-management/stacked-branches) (GitButler docs, ~3 min) — the two ways GitButler organizes changes.

## Level 2 — Work with it (~30 min)

Work on two things at once in one checkout.

- [ ] **~30 min** · **Do:** Install GitButler and open a repository of yours, or a test one. Make two unrelated changes at the same time, such as a bug fix and a small feature, and assign them to two parallel branches. Commit each, then push one as a pull request while you keep working on the other. Finally, undo an operation from the history. Done when you can say whether this would replace your stashing and branch switching, or whether your workflow doesn't need it.

## Wrap-up

This plan covers it. Another tool that rethinks Git's workflow, by replacing its interface entirely, is [[Jujutsu]].

## Review the blip

- [ ] **~5 min** · Re-read [GitButler](https://www.thoughtworks.com/radar/tools/gitbutler) now that you know the topic.

## Related blips

- **[[GitHub]]**: GitButler integrates with GitHub to turn groups of changes into pull requests.
