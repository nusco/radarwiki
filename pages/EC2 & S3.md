- **Blip:** [EC2 & S3](https://www.thoughtworks.com/radar/platforms/ec2-s3)
- **Time:** ~55 minutes
- **Radar edition:** April 2010 to January 2011 (three editions)
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you've studied [[Cloud]], which covers the cloud as it was seen at the time. Most of this plan is about how Amazon built its first two services, which still underpin much of the cloud.

---

## Current state (late 2026)

Amazon launched S3, its storage service, in March 2006, and EC2, its virtual servers, five months later. They started Amazon Web Services (AWS) and the whole idea of renting infrastructure by the hour through an API. The Radar soon broadened the blip into a general AWS blip. AWS is still the largest cloud provider, with hundreds of services, but EC2 and S3 remain at its core. S3's API became the de facto standard for object storage, copied by other clouds and by open-source stores. Today, teams often use EC2 indirectly, through containers, Kubernetes or serverless functions, and the newest demand on it is for GPUs to train and run AI models.

## Level 1 — Servers by the hour (~15 min)

What Amazon offered in 2006.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/ec2-s3) (~2 min) — the January 2011 version. Note its point that the full benefit comes from applications designed for AWS, not just moved there.
- [ ] **~10 min** · Read: [Amazon EC2 Beta](https://aws.amazon.com/blogs/aws/amazon_ec2_beta/) (Jeff Barr, AWS News Blog, Aug 2006, ~2 min) — the launch post, with the one machine size you could rent, and its price per hour.

## Level 2 — Ten years later (~40 min)

How the people who built AWS think about running services at that scale.

- [ ] **~25 min** · Read: [10 Lessons from 10 Years of Amazon Web Services](https://www.allthingsdistributed.com/2016/03/10-lessons-from-10-years-of-aws.html) (Werner Vogels, Mar 2016, ~8 min) — Amazon's CTO on what they learned building S3, EC2 and the services that followed, starting with "Build evolvable systems". For each lesson, ask whether it applies to the systems you work on.
- [ ] **~15 min** · **Do:** Open the AWS pricing page for EC2 On-Demand instances, and find the cheapest instance with at least as much memory as the 2006 machine in the launch post. Compare its price with the 2006 price of 10 cents per hour. Done when you can say roughly how much cheaper, or more powerful, the same money buys today.

## Wrap-up

This plan covers the two services. AWS as a whole has its own blip, [[AWS]], and the other clouds of the time are in [[Azure]] and [[Google App Engine]].

## Review the blip

- [ ] **~5 min** · Re-read [EC2 & S3](https://www.thoughtworks.com/radar/platforms/ec2-s3) now that you know the topic.

## Related blips

- **[[AWS]]**: the later blip that covers Amazon's cloud as a whole.
- **[[Azure]]**: the April 2010 version shares its text with Azure's, and places the two clouds in different rings.
- **[[Google App Engine]]**: the platform-as-a-service offering that the April 2010 version compares with EC2.
