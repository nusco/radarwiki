- **Blip:** [Mercurial](https://www.thoughtworks.com/radar/tools/mercurial)
- **Time:** ~35 minutes
- **Radar edition:** August 2010 to July 2011 (three editions)
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-09
- **Status:** #undone

Mercurial lost to Git, so this is a quick historical plan. It assumes that you've studied [[Distributed version control]] and [[Git]].

---

## Current state (late 2026)

Matt Mackall started Mercurial in April 2005, for the same reason as Git: the Linux kernel had lost its version control tool. Mercurial was written mostly in Python, and was often praised as easier to learn than Git, with a cleaner set of commands. In the early 2010s, the two were neck and neck, and the Radar recommended both. Then GitHub made Git the default, and Mercurial faded: Bitbucket, its main hosting service, dropped it in 2020. Mercurial is still maintained, and its ideas survived at Meta, which scaled it for its giant monorepo and later turned its fork into Sapling, a tool that also works with Git repositories.

## Level 1 — The runner-up (~35 min)

Why Mercurial was a serious contender, and how it lost.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/mercurial) (~1 min) — the July 2011 version. Note the role it gives GitHub's network effect.
- [ ] **~20 min** · Read: [Scaling Mercurial at Facebook](https://engineering.fb.com/2014/01/07/core-infra/scaling-mercurial-at-facebook/) (Durham Goode and Siddharth Agarwal, Facebook, Jan 2014, ~8 min) — why Facebook chose to extend Mercurial instead of Git for its huge repository. It shows what Mercurial's design did better than Git's.
- [ ] **~10 min** · Read: [Sunsetting Mercurial support in Bitbucket](https://www.atlassian.com/blog/bitbucket/sunsetting-mercurial-support-in-bitbucket) (Atlassian, Aug 2019, ~4 min) — the end of mainstream Mercurial hosting. Note the numbers that Atlassian gives for Mercurial's decline.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Mercurial](https://www.thoughtworks.com/radar/tools/mercurial) now that you know the topic.

## Related blips

- **[[Git]]**: the other front-runner that the blip names, and the one that won.
- **[[Distributed version control]]**: the earlier, general blip that this one narrowed down.
- **[[GitHub]]**: the blip names GitHub's network effect as the reason to prefer it for open source.
