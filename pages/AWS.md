- **Blip:** [AWS](https://www.thoughtworks.com/radar/platforms/aws)
- **Time:** ~1 hour
- **Radar edition:** July 2011, March 2012 and November 2018
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[EC2 & S3]], which covers how AWS began, and assumes that you know what a cloud provider is.

---

## Current state (late 2026)

AWS turned 20 in 2026, and it's still the largest cloud provider, with hundreds of services, from virtual machines and storage to databases, queues, machine learning and AI models. The Radar put it in Adopt in 2011, when it was the obvious default. In 2018, it moved AWS back to Trial: not because AWS got worse, but because Azure and Google Cloud had caught up, so choosing a provider had become a real decision. That's still true. Companies weigh where their data must live, which provider fits their strategy, and which provider's distinctive services they need, and many use more than one. The AI boom has added a new factor: which models and chips each provider offers.

## Level 1 — Hundreds of services (~25 min)

What AWS is today, beyond its first two services.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/aws) (~3 min) — read the November 2018 and July 2011 versions. Note the criteria the 2018 version gives for choosing a provider.
- [ ] **~20 min** · Read: [Amazon Web Services In Plain English](https://expeditedsecurity.com/aws-in-plain-english/) (Expedited Security, ~7 min) — what AWS's opaquely named services do, each with the name it "should have been called". Find the ten or so that most systems use, and skip the rest.

## Level 2 — Choosing a provider (~35 min)

Apply the 2018 blip's criteria to a real system.

- [ ] **~35 min** · **Do:** Take a system you know that runs in the cloud, or a typical web application with a database, file storage and a queue. List the AWS services it uses, or would use. Mark each one as a commodity, which every provider offers in a similar form, or as distinctive to AWS. Done when you can say which parts would be easy to move to another provider, and which would tie the system to AWS.

## Wrap-up

This plan covers AWS for a generalist. How AWS started is in [[EC2 & S3]], and its main competitors are in [[Azure]] and [[Google Cloud Platform]].

## Review the blip

- [ ] **~5 min** · Re-read [AWS](https://www.thoughtworks.com/radar/platforms/aws) now that you know the topic.

## Related blips

- **[[EC2 & S3]]**: the earlier blip on the two services that started AWS.
- **[[Azure]]**: one of the two competitors that the November 2018 version names.
- **[[Google Cloud Platform]]**: the other competitor that the November 2018 version names.
