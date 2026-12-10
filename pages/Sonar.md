- **Blip:** [Sonar](https://www.thoughtworks.com/radar/tools/sonar)
- **Time:** ~1.5 hours
- **Radar edition:** July 2011 and March 2012
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

Sonar started in 2007 as an open-source dashboard that ran several Java code checkers, and kept their results over time, so that teams could see whether their code was getting better or worse. Its creators founded a company around it in 2008, renamed the tool SonarQube in 2013, and replaced the borrowed checkers with their own analyzers for dozens of languages, including security checks. SonarQube became one of the most common code quality tools, with a free Community Build next to paid editions, a cloud service, and an IDE plugin. The company, now called Sonar, pitches it as a check on code written by AI agents, which produce more code than people can review. The old criticism of such tools still applies: a dashboard of metrics is easy to produce, and hard to turn into the right decisions.

## Level 1 — Code quality on a dashboard (~25 min)

What Sonar set out to do, and how it grew.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/sonar) (~1 min) — the March 2012 version. Note the problem it starts from: each metric shows only one aspect of quality.
- [ ] **~20 min** · Read: [Seventeen years later, code quality is more relevant than ever](https://www.sonarsource.com/blog/sonars-17-year-anniversary/) (Olivier Gaudin, Sonar, Nov 2025, ~7 min) — a co-founder tells the story of the tool, from an open-source project in Geneva to its current pitch about AI-generated code. Read it as history told by the company, and note the choices that made the tool spread.

## Level 2 — Analyze your own code (~1 hour)

See what the tool finds, and decide what's worth acting on.

- [ ] **~1 hour** · **Do:** Follow [Try out SonarQube Server](https://docs.sonarsource.com/sonarqube-server/latest/try-out-sonarqube/) (Sonar docs) to start a local server with Docker, using the free `sonarqube:community` image, and analyze a project you know. Look at the issues it reports, the duplication, and the coverage if your tests produce it. Done when you've picked the three findings you would really fix, and three that you would ignore, with a reason for each.

## Wrap-up

This plan covers it. Other ways to read a codebase's health, such as hotspots from version control, are in [[Visualization and metrics]], and deciding which problems are worth fixing is in [[Categorization & prioritization of technical debt]].

## Review the blip

- [ ] **~5 min** · Re-read [Sonar](https://www.thoughtworks.com/radar/tools/sonar) now that you know the topic.

## Related blips

- **[[Visualization and metrics]]**: a technique from the same editions that makes code and process metrics visible.
- **[[Categorization & prioritization of technical debt]]**: a code quality tool finds problems, and this technique decides which ones matter.
