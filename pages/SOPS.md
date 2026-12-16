- **Blip:** [SOPS](https://www.thoughtworks.com/radar/tools/sops)
- **Time:** ~50 minutes
- **Radar edition:** October 2021, April 2023 and October 2024
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know why secrets shouldn't be committed to a repository in plain text.

---

## Current state (late 2026)

SOPS ("Secrets OPerationS") is an open-source tool for encrypting secrets inside files such as YAML, JSON and .env, so that they can live in a Git repository safely. It encrypts only the values and leaves the keys readable, so diffs and reviews still make sense, and it gets its encryption keys from cloud key services (AWS KMS, GCP KMS, Azure Key Vault), from PGP, or from age, a simple modern encryption tool. Mozilla created it in 2015. It was donated to the CNCF in 2023, and is maintained by a new group under the getsops name. It's widely used in GitOps setups, for example with Flux, which can decrypt SOPS files in a cluster. The Radar's preferred practice is still to keep secrets out of source code altogether, and SOPS is for the cases where that isn't possible, such as bootstrapping infrastructure.

## Level 1 — What it is (~10 min)

Know when SOPS is the right tool, and how it encrypts a file.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/sops) (~3 min for all versions) — seed secrets and legacy repositories, the key stores it works with, and the advice to decouple secrets from code where you can.

## Level 2 — Use it (~35 min)

Encrypt a secrets file, commit it, and decrypt it.

- [ ] **~35 min** · **Do:** Install SOPS and age, following the [SOPS docs](https://getsops.io/docs/), and generate an age key. Create a YAML file with a few fake secrets and some non-secret settings, and encrypt it, then look at the result: which parts are readable? Commit it to a test repository, change one value with `sops edit`, and look at the diff. Add a `.sops.yaml` rule so that files in a folder are encrypted automatically. Done when a teammate with the key could decrypt the file, and you can say what you'd do if the key leaked.

## Wrap-up

This plan covers it. The practice that SOPS is a fallback for is [[Decoupling secret management from source code]].

## Review the blip

- [ ] **~5 min** · Re-read [SOPS](https://www.thoughtworks.com/radar/tools/sops) now that you know the topic.

## Related blips

- **[[Decoupling secret management from source code]]**: the Radar's advice to keep secrets out of source code, which SOPS is a fallback for.
- **[[Infrastructure as code]]**: SOPS helps manage the seed secrets for bootstrapping infrastructure.
