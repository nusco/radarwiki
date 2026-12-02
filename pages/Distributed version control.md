- **Blip:** [Distributed version control](https://www.thoughtworks.com/radar/tools/distributed-version-control)
- **Time:** ~40 minutes
- **Radar edition:** January 2010 and April 2010
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you use Git every day. Distributed version control won so completely that the plan is about how that happened, not about how to use it.

---

## Current state (late 2026)

In 2010, most companies used centralized version control, such as Subversion, and Git and Mercurial were spreading through open source. Distributed version control won: nearly every developer now uses Git, and GitHub, which the blip mentions as a "social" twist, became the center of open-source development and was bought by Microsoft in 2018. Mercurial lost the race (Bitbucket dropped it in 2020), though its ideas live on in tools like Meta's Sapling. The blip's warning still applies: long-lived branches, which DVCS made easy, work against continuous integration.

## Level 1 — Why it won (~40 min)

Understand what changed when version control became distributed.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/distributed-version-control) (~2 min) — read the January 2010 version. Note the closing advice on continuous integration and branches.
- [ ] **~15 min** · Read: [Distributed Version Control is here to stay, baby](https://www.joelonsoftware.com/2010/03/17/distributed-version-control-is-here-to-stay-baby/) (Joel Spolsky, Mar 2010, ~6 min) — a famous skeptic changes his mind. His point is that the key difference is not "distributed", but that the tools track changes instead of versions, which makes merging easy.
- [ ] **~20 min** · Read: [Version Control Tools](https://www.martinfowler.com/bliki/VersionControlTools.html) (Martin Fowler, Feb 2010, ~8 min) — the view from Thoughtworks at the time: a survey of its developers, and how to choose between Subversion, Git and Mercurial. Notice the cases where he'd still pick a centralized tool.

## Wrap-up

This plan covers it. What came before is in [[Subversion]], and why long-lived branches hurt is a topic for a plan on trunk-based development and continuous integration.

## Review the blip

- [ ] **~5 min** · Re-read [Distributed version control](https://www.thoughtworks.com/radar/tools/distributed-version-control) now that you know the topic.

## Related blips

- **[[Subversion]]**: the centralized tool that the blip compares with Git and Mercurial, and that the Radar kept in Adopt.
- **[[Git]]**: the distributed tool that won.
- **[[GitHub]]**: the "social coding" site that the blip credits with pushing DVCS into enterprises.
