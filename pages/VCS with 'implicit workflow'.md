- **Blip:** [VCS with “implicit workflow”](https://www.thoughtworks.com/radar/tools/vcs-with-implicit-workflow)
- **Time:** ~25 minutes
- **Radar edition:** July 2011 to October 2012 (three editions)
- **Quadrant:** Tools
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

The tools in the blip are mostly gone from new projects, so this is a quick historical plan. It assumes that you know a version control tool such as Git.

---

## Current state (late 2026)

The blip names two version control systems, IBM Rational ClearCase and Microsoft's Team Foundation Server (TFS), that built a process into the tool: check-out locks, mandatory work items, approval steps. They came from a culture of low trust in developers, and the Radar argued that a team's way of working should emerge, not be enforced by its tools. Git, which imposes almost no workflow, replaced both in most places. Microsoft itself moved to Git, both internally and as the default in TFS's successor, Azure DevOps. IBM still sells ClearCase, mostly to organizations with long-lived legacy codebases. The debate about process moved up a level: today, teams build their rules on top of Git, with branch protection and required reviews, and argue about which ones help and which only add ceremony.

## Level 1 — When the tool is the process (~25 min)

What it was like to work under a tool that enforced a workflow.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/vcs-with-implicit-workflow) (~1 min) — the October 2012 version. Note the word "premise": the problem is the assumption behind the tool, not a missing feature.
- [ ] **~20 min** · Read: [ClearCase as a leading indicator of small technology company failure](https://bitworking.org/news/2004/08/clearcase_as_a_leading_indicator_of_small_technology_company_failure/) (Joe Gregorio, Aug 2004, ~1 min, plus comments) — a short, provocative question, followed by dozens of developers' stories about ClearCase. Read the post, then the first twenty or so comments, which are the real content. Note how many of the complaints are about the process, not the code.

## Wrap-up

This plan covers it. A survey of the version control tools of the time, where ClearCase and TFS draw the most criticism, is in [[Distributed version control]].

## Review the blip

- [ ] **~5 min** · Re-read [VCS with “implicit workflow”](https://www.thoughtworks.com/radar/tools/vcs-with-implicit-workflow) now that you know the topic.

## Related blips

- **[[TFS]]**: one of the two tools the blip names, which later got its own blip.
- **[[Distributed version control]]**: the kind of tool that the Radar recommended instead.
- **[[Git]]**: the version control tool that replaced most of these systems, with no built-in workflow.
