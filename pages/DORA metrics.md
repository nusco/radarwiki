- **Blip:** [DORA metrics](https://www.thoughtworks.com/radar/techniques/dora-metrics)
- **Time:** ~1 hour 35 minutes
- **Radar edition:** November 2018, April 2019, October 2021, March 2022 and April 2026
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what [[Continuous Delivery (CD)]] is.

---

## Current state (late 2026)

The DORA research program (DevOps Research and Assessment) started in 2014 with the State of DevOps reports, and its book *Accelerate* (2018) made the four key metrics famous: change lead time, deployment frequency, time to restore service and change failure rate. Google acquired DORA in 2018, and the research continues at [dora.dev](https://dora.dev/). In 2024, DORA added a fifth metric, rework rate, and the metrics are now grouped into throughput and instability. The Radar brought them back in April 2026 because of AI: if coding agents write more code but lead time and stability don't improve, nothing really got faster. The metrics are stable and widely adopted. The ongoing problem is misuse: turning them into targets, or comparing teams.

## Level 1 — What the metrics are (~25 min)

Name the five metrics, and say what each one tells you about a team's delivery.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/dora-metrics) (~2 min) — the April 2026 version. It explains rework rate and why the metrics matter more with AI. The older versions are worth a skim for one lesson: stability metrics need real incident data, not just pipeline data.
- [ ] **~20 min** · Read: [DORA's software delivery performance metrics](https://dora.dev/guides/dora-metrics/) (Nathen Harvey, DORA, updated Jan 2026, ~6 min) — the official guide: the five metrics, how they split into throughput and instability, and how to use them. Read "Common pitfalls" carefully: the first one is setting metrics as goals.

## Level 2 — Use them in your team (~40 min)

Get a rough baseline for a team, and use it to start a conversation, not to build a dashboard.

- [ ] **~10 min** · Read: [A history of DORA's software delivery metrics](https://dora.dev/insights/dora-metrics-history/) (Nathen Harvey, DORA, Jan 2026, ~3 min) — how the metrics changed over a decade, why rework rate was added, and why reliability isn't one of them.
- [ ] **~30 min** · **Do:** For a team you know, estimate the five metrics for the last month from what you can find quickly: deployment logs, the pull request history, the incident list. Don't build any tooling. Then write the one question you'd bring to the team's next retrospective, based on the weakest metric. For example: "Our lead time is a week, but the code is reviewed in a day: where does the rest go?"

## Level 3 — How not to use them (~30 min)

Recognize the common ways the metrics get misused, and avoid them.

- [ ] **~30 min** · Read: [How Not to Use the DORA Metrics to Measure DevOps Performance](https://www.infoq.com/articles/dora-metrics-anti-patterns/) (David Rant, InfoQ, Apr 2023, 9 min) — a practitioner's list of anti-patterns, such as metrics as targets, comparing teams and measuring only the pipeline. Check your Level 2 question against it.

## If you have extra time

- [ ] **~30 min** · Skim: [The capability catalog](https://dora.dev/capabilities/) (DORA) — the practices that DORA's research links to better metrics, each with its own guide. Pick the capability that would most help the metric you questioned in Level 2, and read its page.

## Wrap-up

This plan covers the metrics. To go deeper into the research behind them, read *Accelerate* (Nicole Forsgren, Jez Humble and Gene Kim, IT Revolution, 2018), which takes a few hours. The DORA Quick Check, which the older blips recommend for retrospectives, is used in an exercise in [[Continuous Delivery (CD)]].

## Review the blip

- [ ] **~5 min** · Re-read [DORA metrics](https://www.thoughtworks.com/radar/techniques/dora-metrics) now that you know the topic.

## Related blips

- **[[Coding throughput as a measure of productivity]]**: the blip warns against measuring AI-assisted development by output, and recommends the DORA metrics instead.
