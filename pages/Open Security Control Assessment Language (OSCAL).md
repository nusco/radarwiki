- **Blip:** [Open Security Control Assessment Language (OSCAL)](https://www.thoughtworks.com/radar/languages-and-frameworks/open-security-control-assessment-language-oscal)
- **Time:** ~55 minutes
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know what continuous compliance is, as covered in [[Continuous compliance]].

---

## Current state (late 2026)

Security compliance still runs largely on documents and spreadsheets: control catalogs, system security plans and assessment reports written by hand and checked by hand. OSCAL, led by the US National Institute of Standards and Technology (NIST), defines machine-readable formats in XML, JSON and YAML for all of them, so tools can generate, exchange and check compliance information. Catalogs like NIST SP 800-53 are published in OSCAL, and frameworks like FedRAMP in the US, Singapore's Cybersecurity Control Catalogue and Australia's Information Security Manual have adopted it. The November 2025 Radar put it in Assess: outside the public sector adoption is still limited, but it could replace box-ticking with automation in compliance-as-code platforms. It isn't in the 2026 Radars.

## Level 1 — What it is (~25 min)

Explain what OSCAL models, and how its layers fit together.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/open-security-control-assessment-language-oscal) (~1 min) — the formats, the frameworks that use it, and its potential for continuous compliance.
- [ ] **~20 min** · Read: [Layers and Models](https://pages.nist.gov/OSCAL/learn/concepts/layer/) (NIST, ~7 min) — the three layers, from control catalogs and profiles to system implementation and assessment, and how each model builds on the one before.

## Level 2 — Explore a catalog (~30 min)

Look at real controls as data, and connect one to your own systems.

- [ ] **~30 min** · **Do:** From NIST's [OSCAL content repository](https://github.com/usnistgov/oscal-content), download the SP 800-53 rev. 5 low baseline catalog in JSON. With `jq` or a short script, list its control families and the number of controls in each, then read one control, like `ac-2` (account management), in full. Write down how you'd prove that one of your systems meets it, and which part of that proof could be generated automatically. Done when you have that list.

## Wrap-up

This plan covers it for a generalist. To find tools that read and write OSCAL, browse [awesome-oscal](https://github.com/oscal-club/awesome-oscal), a community-curated list.

## Review the blip

- [ ] **~5 min** · Re-read [Open Security Control Assessment Language (OSCAL)](https://www.thoughtworks.com/radar/languages-and-frameworks/open-security-control-assessment-language-oscal) now that you know the topic.

## Related blips

- **[[Continuous compliance]]**: OSCAL could automate the compliance paperwork in continuous compliance platforms.
