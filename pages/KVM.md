- **Blip:** [KVM](https://www.thoughtworks.com/radar/platforms/kvm)
- **Time:** ~55 minutes
- **Radar edition:** August 2010 to March 2012 (four editions)
- **Quadrant:** Platforms
- **Ring:** Adopt
- **Updated:** 2026-12-09
- **Status:** #undone

KVM runs much of today's cloud, but few developers ever touch it directly, so this plan is short. It assumes that you know what a virtual machine is.

---

## Current state (late 2026)

KVM (Kernel-based Virtual Machine) turns the Linux kernel itself into a hypervisor: each virtual machine is an ordinary Linux process, and the processor's virtualization features do the heavy lifting. It joined the kernel in 2007. When the blip appeared, Xen was the leading open-source hypervisor and VMware ruled enterprises. KVM won the open-source race: it became the base of most public clouds, including Google Cloud and AWS's newer Nitro instances, and of OpenStack. It also powers Firecracker, the tiny virtual machines that run AWS Lambda, which are now popular for sandboxing untrusted code, such as code written by coding agents. VMware is still big in enterprise data centers, but its price rises under Broadcom have pushed some companies toward KVM-based alternatives like Proxmox.

## Level 1 — Linux as a hypervisor (~55 min)

How KVM works, and why it ended up everywhere.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/kvm) (~1 min) — it only says that KVM was included for visibility, so the next resource explains it.
- [ ] **~35 min** · Read: [Ten years of KVM](https://lwn.net/Articles/705160/) (Amit Shah, LWN, Nov 2016, ~12 min) — how KVM started, why its design was simpler than Xen's, and how it grew to run clouds. Read the first half carefully, and skim the list of features in the second half.
- [ ] **~15 min** · Read: [Firecracker – Lightweight Virtualization for Serverless Computing](https://aws.amazon.com/blogs/aws/firecracker-lightweight-virtualization-for-serverless-computing/) (Jeff Barr, AWS, Nov 2018, ~4 min) — a modern use of KVM: virtual machines so small and fast to start that AWS runs one per serverless function. Note what Firecracker leaves out to get there.

## Wrap-up

This plan covers it. Running agents in microVMs is covered in [[Agent sandboxing]].

## Review the blip

- [ ] **~5 min** · Re-read [KVM](https://www.thoughtworks.com/radar/platforms/kvm) now that you know the topic.

## Related blips

- **[[OpenStack]]**: the July 2011 version of that blip names KVM as one of the virtualization technologies that OpenStack builds on.
- **[[EC2 & S3]]**: the public cloud that eventually moved its virtual machines to a hypervisor based on KVM.
- **[[Agent sandboxing]]**: one of the main uses of KVM-based microVMs today, to contain what agents can do.
