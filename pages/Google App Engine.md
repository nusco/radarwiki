- **Blip:** [Google App Engine](https://www.thoughtworks.com/radar/platforms/google-app-engine)
- **Time:** ~30 minutes
- **Radar edition:** April 2010 and August 2010
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-07
- **Status:** #undone

App Engine still exists, but newer Google services have taken over most of its role, so this is a short plan about the ideas it introduced.

---

## Current state (late 2026)

Google launched App Engine in April 2008: you uploaded your code, and Google ran it and scaled it on its own infrastructure, with no servers to manage. It was one of the first platforms as a service, together with Heroku, and it was strict: at first only Python, a sandbox with many restrictions, and Google's own Datastore for data. That made it easy to scale and hard to leave. App Engine grew more flexible over the years, but containers changed the game, and Google's Cloud Run (2019) now covers most of the same ground with fewer limits. Its central idea, that developers write code and the platform does the rest, lives on in serverless platforms.

## Level 1 — Code without servers (~30 min)

What App Engine offered, and what it led to.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/google-app-engine) (~1 min) — the April 2010 version, which places App Engine next to EC2 and Azure.
- [ ] **~10 min** · Read: [Happy Birthday](https://cloudplatform.googleblog.com/2010/04/happy-birthday.html) (App Engine team, Google, Apr 2010, ~4 min) — App Engine's second birthday, in the same month as the blip. Note the comparison with the IBM System/360: an application that grows without being rewritten.
- [ ] **~15 min** · Read: [Reflecting on our ten year App Engine journey](https://cloud.google.com/blog/products/gcp/reflecting-on-our-ten-year-app-engine-journey) (Max Ross, Google Cloud, Apr 2018, ~4 min) — one of the original engineers looks back. Find the App Engine concepts that he says are still relevant, and name one service you know that uses each of them today.

## Wrap-up

This plan covers it. App Engine's launch, and Google's broader pitch to companies at the time, are in [[Google as corporate platform]].

## Review the blip

- [ ] **~5 min** · Re-read [Google App Engine](https://www.thoughtworks.com/radar/platforms/google-app-engine) now that you know the topic.

## Related blips

- **[[Google as corporate platform]]**: the blip on building internal systems on App Engine, as Thoughtworks was evaluating at the time.
- **[[EC2 & S3]]**: the April 2010 version compares App Engine, a platform as a service, with Amazon's infrastructure as a service.
- **[[Heroku]]**: the other early platform as a service, which the Radar covered soon after.
