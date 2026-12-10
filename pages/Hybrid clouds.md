- **Blip:** [Hybrid clouds](https://www.thoughtworks.com/radar/platforms/hybrid-clouds)
- **Time:** ~20 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[Private Clouds]].

---

## Current state (late 2026)

The blip describes hybrid clouds as a way to get the best of both worlds: run applications in your own data center, and "burst" into a public cloud for peak traffic. Cloud bursting turned out to be rare in practice, because data and latency don't move as easily as compute, and the setup is complex. Hybrid cloud survived with a different meaning: most large organizations run some systems in their own data centers and others in one or more public clouds, and want to manage them in the same way. Cloud providers now sell their own hardware for customers' data centers, such as AWS Outposts and Azure Stack, and Kubernetes is often used as a common layer across environments.

## Level 1 — The promise of bursting (~20 min)

Why the original idea of hybrid clouds didn't work as planned.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/hybrid-clouds) (~2 min) — read both versions. Note the two ways of combining clouds that the March 2012 version describes.
- [ ] **~15 min** · Read: [Why hybrid cloud bursting went nowhere](https://www.infoworld.com/article/3261567/why-hybrid-cloud-bursting-went-nowhere.html) (David Linthicum, InfoWorld, Mar 2018, ~3 min) — a cloud consultant on why few companies ever burst into the public cloud.

## Wrap-up

This plan covers it. The private side of the hybrid is covered in [[Private Clouds]], and the main public provider in [[AWS]].

## Review the blip

- [ ] **~5 min** · Re-read [Hybrid clouds](https://www.thoughtworks.com/radar/platforms/hybrid-clouds) now that you know the topic.

## Related blips

- **[[Private Clouds]]**: the private half of a hybrid cloud.
- **[[AWS]]**: the October 2012 version names Amazon's cloud as an option for overflow capacity.
