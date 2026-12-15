- **Blip:** [Competence envelope as a model for understanding system failures](https://www.thoughtworks.com/radar/techniques/competence-envelope-as-a-model-for-understanding-system-failures)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2025
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've been involved in production incidents, and read a postmortem or two.

---

## Current state (late 2026)

The competence envelope comes from resilience engineering, a field that studies how complex systems, from hospitals to power grids, cope with surprises. David Woods described it in his 2018 theory of graceful extensibility: every system, including the people who run it, has a range of situations it handles well, and it fails when it's pushed past that range without being able to stretch it. Software practitioners such as Lorin Hochstein have used these ideas to read incident reports, where overload ("saturation") is a common theme. Residuality theory, by the architect Barry O'Reilly, is a separate idea in the same spirit: design by imagining stressors and checking how the system survives them. These are ways of thinking rather than tools, and they're still mostly known among incident and resilience specialists. The blip hasn't come back since April 2025.

## Level 1 — What it is (~45 min)

Read a real outage through the lens of the competence envelope.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/competence-envelope-as-a-model-for-understanding-system-failures) (~2 min) — the competence envelope, the Canva outage and residuality theory.
- [ ] **~40 min** · Read: [The Canva outage: another tale of saturation and resilience](https://surfingcomplexity.blog/2024/12/21/the-canva-outage-another-tale-of-saturation-and-resilience/) (Lorin Hochstein, Surfing Complexity, Dec 2024, ~13 min) — the analysis that the blip links. Follow how a deployment pushed the system past what it could handle, and how the people involved adapted to bring it back.

## Level 2 — Find your system's limits (~30 min)

Use stressors to explore where a system's competence envelope ends.

- [ ] **~30 min** · **Do:** Pick a system you know. List ten stressors it could face, including unlikely ones: a traffic spike, a slow dependency, a bad deployment, an expired certificate, the one expert on vacation. For each, write down what the system (and its team) would do, and whether that would keep it working or push it into failure. Done when you've found two stressors that would break it, and one change that would extend what it can handle.

## If you have extra time

- [ ] **~2.5 hours** · Watch: [An Introduction to Residuality Theory](https://www.youtube.com/watch?v=0wcUG2EV-7E) (Barry O'Reilly, NDC Oslo, 2023, 53 min) — the author of residuality theory explains why architectures fail in a changing world, and how designing against random stressors produces more resilient systems. Watch it to go further with the Level 2 exercise.

## Wrap-up

This plan covers it for a generalist. The original theory is in David Woods' paper [The Theory of Graceful Extensibility](https://doi.org/10.1007/s10669-018-9708-3) (2018): it's dense academic reading, worth it only if the field grabs you.

## Review the blip

- [ ] **~5 min** · Re-read [Competence envelope as a model for understanding system failures](https://www.thoughtworks.com/radar/techniques/competence-envelope-as-a-model-for-understanding-system-failures) now that you know the topic.

## Related blips

- **[[Chaos Engineering]]**: tests a system's limits by deliberately introducing failures, as residuality theory suggests.
- **[[Risk-based failure modeling]]**: another way to think through how a system can fail, before it does.
