- **Blip:** [Azure](https://www.thoughtworks.com/radar/platforms/azure)
- **Time:** ~50 minutes
- **Radar edition:** April 2010 to November 2018 (seven editions)
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you've studied [[EC2 & S3]], or that you know the basics of AWS: the plan explains Azure by comparing it with AWS.

---

## Current state (late 2026)

Microsoft launched Windows Azure in 2010 as a platform for .NET applications, not as a place to rent servers, and the Radar started it on Hold. Microsoft changed course fast: it added virtual machines for Windows and Linux in 2012, and renamed the platform Microsoft Azure in 2014, to signal that it was not just for Windows. By 2018, the Radar saw little difference in the core services of the big three clouds, and praised Azure for meeting European legal requirements. Azure is now the second-largest cloud provider, after AWS. Its partnership with OpenAI, starting in 2019, made it a major platform for AI. European data sovereignty, the blip's last theme, is a bigger issue than ever.

## Level 1 — From Windows to everything (~10 min)

How Azure changed from a .NET platform into a general cloud.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/azure) (~3 min) — read the November 2018 and May 2013 versions, and note how the Radar's opinion moved from Hold to Trial.
- [ ] **~5 min** · Read: [Upcoming Name Change for Windows Azure](https://azure.microsoft.com/en-us/blog/upcoming-name-change-for-windows-azure/) (Microsoft Azure Team, Mar 2014, ~1 min) — the announcement of the rename. Note the list of supported technologies, from .NET to Linux and Hadoop.

## Level 2 — Azure for AWS users (~40 min)

Find your way around Azure, using what you know about AWS.

- [ ] **~15 min** · Skim: [Azure for AWS Professionals](https://learn.microsoft.com/en-us/azure/architecture/aws-professional/) (Microsoft Learn) — read the "Similarities and differences" section, then open the comparison of compute services and of accounts and subscriptions. The rest of the comparisons are reference material for the exercise.
- [ ] **~25 min** · **Do:** Take a system you know that runs on AWS, or a typical one: a web app on EC2 or containers, a database, S3 storage and a queue. Map each part to its Azure equivalent, using the comparison pages. Done when you've found one part with no clear equivalent, and you can say how you'd handle it.

## Wrap-up

This plan covers it. The general story of the cloud is in [[Cloud]].

**Left out from the blip:** Azure Germany and Azure Stack, which the 2018 versions mention. Azure Germany closed in 2021, in favor of regular Azure regions in Germany, and Azure Stack is now part of Microsoft's hybrid cloud products.

## Review the blip

- [ ] **~5 min** · Re-read [Azure](https://www.thoughtworks.com/radar/platforms/azure) now that you know the topic.

## Related blips

- **[[EC2 & S3]]**: the April 2010 version of the blip shares its text with EC2's, and places the two clouds in different rings.
- **[[Google App Engine]]**: the third cloud that the 2010 versions compare with Azure.
- **[[AWS]]**: the 2018 versions compare Azure with the other two major providers, AWS and Google.
