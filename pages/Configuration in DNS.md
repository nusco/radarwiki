- **Blip:** [Configuration in DNS](https://www.thoughtworks.com/radar/techniques/configuration-in-dns)
- **Time:** ~40 minutes
- **Radar edition:** October 2012
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

---

## Current state (late 2026)

The blip suggests giving dependent services short, standard names like `db` or `mail`, and letting DNS resolve them to the right host in each environment, so the same configuration works in test and in production. In 2012, that needed cooperation from the operations team that ran DNS. Today, it's built into the platforms. Kubernetes gives every service a DNS name and sets up DNS search domains, so an application in the `staging` namespace can call `db` and reach the staging database. Docker Compose does the same within an application, and service meshes and tools like Consul build service discovery on DNS. The technique won so completely that most developers use it without knowing it, until DNS misbehaves.

## Level 1 — Short names, different answers (~40 min)

How a short name like `db` resolves to a different host in each environment.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/configuration-in-dns) (~1 min). Note the two mechanisms it names: split-horizon DNS and search subdomains.
- [ ] **~5 min** · Read: [search domains](https://wizardzines.com/comics/search-domains) (Julia Evans, wizard zines, ~1 min) — a one-page comic on how a short name gets completed with a search domain.
- [ ] **~15 min** · Read: [DNS for Services and Pods](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/) (Kubernetes docs, ~5 min for the part) — read the introduction and the "Namespaces of Services" section, which shows the blip's technique as a platform feature.
- [ ] **~15 min** · **Do:** On a machine or container you use, open `/etc/resolv.conf` and find its search domains, if any. Then pick a service that your application reaches through an environment-specific hostname, and write down how you'd give it the same short name in every environment. Done when you know which mechanism you'd use (search domains, split-horizon DNS, or your platform's service discovery) and who would have to set it up.

## Wrap-up

This plan covers it. Service discovery as a tool has its own blips, such as [[Consul]].

## Review the blip

- [ ] **~5 min** · Re-read [Configuration in DNS](https://www.thoughtworks.com/radar/techniques/configuration-in-dns) now that you know the topic.

## Related blips

- **[[DevOps]]**: the blip notes that the technique needs developers and operations to work together.
- **[[Consul]]**: a later tool that offers service discovery through DNS, among other ways.
- **[[Kubernetes]]**: the platform that made DNS-based service names the default.
