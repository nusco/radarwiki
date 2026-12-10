- **Blip:** [Continuous Delivery (CD)](https://www.thoughtworks.com/radar/techniques/continuous-delivery-cd)
- **Time:** ~1 hour
- **Radar edition:** July 2011 and March 2012
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[Build pipelines]], the core tool of continuous delivery, and assumes you know what a deployment pipeline is.

---

## Current state (late 2026)

Jez Humble and Dave Farley, then both at Thoughtworks, named the practice in their book *Continuous Delivery* (2010): keep the software always ready to release, so that releasing becomes a business decision instead of a technical project. The idea won. "CI/CD" is now the default name for any build server, although many teams that use the label still can't release on demand. Humble went on to co-found DORA, whose research (summed up in the book *Accelerate*, 2018) showed that the practices of continuous delivery go with both faster delivery and more stable systems. Google bought DORA in 2018 and still runs its yearly research, which now also studies how AI coding tools affect delivery. With agents producing more changes than ever, the safety nets of continuous delivery matter more, not less.

## Level 1 — What it is (~25 min)

Always ready to release, with the business deciding when.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/continuous-delivery-cd) (~2 min) — the March 2012 version. Note the claim that if you aren't working toward continuous delivery, "you really haven't even started" with agile.
- [ ] **~10 min** · Read: [What is Continuous Delivery?](https://continuousdelivery.com/) (Jez Humble, ~3 min) — the definition from one of the book's authors, and the benefits he claims for it.
- [ ] **~10 min** · Read: [Principles](https://continuousdelivery.com/principles/) (Jez Humble, ~4 min) — the five principles behind the practices, such as working in small batches and letting computers do the repetitive tasks. Note that none of them names a tool.

## Level 2 — Why it pays (~40 min)

The case for continuous delivery, and where your own team stands.

- [ ] **~20 min** · Read: [The case for continuous delivery](https://www.oreilly.com/content/the-case-for-continuous-delivery/) (Jez Humble, O'Reilly, Feb 2014, ~6 min) — Humble's argument to managers: frequent releases let you test ideas with real users, lower the risk of each release, and cost less. Note the research he quotes, the seed of DORA.
- [ ] **~20 min** · **Do:** Take the [DORA Quick Check](https://dora.dev/quickcheck/) for a team you know: five questions about how often it deploys and how its changes fare. Then read the capabilities it suggests. Done when you've picked the one capability that would most help that team release on demand, and written down why.

## If you have extra time

- [ ] **~2.5 hours** · Watch: [Continuous Delivery Sounds Great But It Won't Work Here](https://vimeo.com/193849732) (Jez Humble, keynote, Software Acumen, 2016, 55 min) — six years of objections to continuous delivery ("we're regulated", "our customers don't want it", "we're not a website"), and how teams got past them. Watch it if your own organization raises the same objections.

## Wrap-up

This plan covers the idea. The pipeline that makes it work is in [[Build pipelines]], the step beyond it, where every change goes to production, is in [[Continuous deployment]], and the pitfalls of measuring delivery with DORA's metrics are in [[Coding throughput as a measure of productivity]]. The 2010 book by Humble and Farley is still the full reference, if you want to go deeper.

## Review the blip

- [ ] **~5 min** · Re-read [Continuous Delivery (CD)](https://www.thoughtworks.com/radar/techniques/continuous-delivery-cd) now that you know the topic.

## Related blips

- **[[Build pipelines]]**: the deployment pipeline is the central tool of continuous delivery.
- **[[Continuous deployment]]**: the blip contrasts the two: continuous deployment releases every change, continuous delivery makes every change releasable.
- **[[DevOps]]**: the January 2011 version of the DevOps blip calls it a key underpinning of continuous delivery.
