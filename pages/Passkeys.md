- **Blip:** [Passkeys](https://www.thoughtworks.com/radar/techniques/passkeys)
- **Time:** ~1 hour 25 minutes
- **Radar edition:** April 2023, October 2024 and April 2026
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

---

## Current state (late 2026)

Passkeys are FIDO2/WebAuthn credentials, made usable for everyone by Apple, Google and Microsoft in 2022, when they started syncing them across devices. The Radar followed them from Assess (2023) to Adopt (April 2026), as the old objections faded: there are now over 15 billion eligible accounts, NIST accepts synced passkeys since July 2025, and the FIDO Credential Exchange Protocol lets users move passkeys between password managers. The big identity providers support them out of the box. The open problem is no longer the technology, but account recovery: a phishable fallback, like an SMS code, brings back the risk that passkeys remove.

## Level 1 — What they are (~15 min)

Use a passkey, and say why it can't be phished.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/passkeys) (~3 min) — the April 2026 version. Note why passkeys are phishing-resistant (each credential is bound to its domain) and the warning about fallbacks.
- [ ] **~10 min** · **Do:** On [passkeys.io](https://www.passkeys.io/), a demo site recommended by the 2023 blip, create an account with a passkey and sign in with it. Then sign in again from another device, for example by scanning the QR code with your phone, and notice that you never typed a secret.

## Level 2 — How they work (~45 min)

Explain the key pair, the role of the authenticator, and the difference between synced and device-bound passkeys.

- [ ] **~45 min** · Read: [Passkeys: A No-Frills Explainer On The Future Of Password-Less Authentication](https://www.smashingmagazine.com/2023/10/passkeys-explainer-future-password-less-authentication/) (Neal Fennimore, Smashing Magazine, Oct 2023, ~17 min) — a clear walkthrough for developers: what happens at registration and sign-in, what the browser and the authenticator do, and where WebAuthn and FIDO2 fit. It predates the latest adoption numbers, but the mechanics haven't changed.

## Level 3 — Roll them out (~25 min)

Plan the user journeys around passkeys, especially recovery.

- [ ] **~25 min** · Read: [Passkeys user journeys](https://developers.google.com/identity/passkeys/ux/user-journeys) (Google for Developers, ~8 min) — when to offer a passkey (at sign-in, in settings, after recovery), how to label passkeys, and how to make sure a new account has a recovery method. While you read, think about the account recovery of a system you know: what would an attacker need to take over an account that has a passkey?

## If you have extra time

- [ ] **~30 min** · Read: [Passkey Best Practices for Service Providers](https://docs.yubico.com/hardware/yubikey-guidance/best-practices/sp-bestpractices-passkeys.html) (Yubico, ~7 min) — the developer's checklist: which WebAuthn options to set, why to let users pick their own authenticator, and why recovery still needs a plan when passkeys sync. Read it before you implement passkeys yourself.

## Wrap-up

This plan covers it for a generalist. If you have to implement passkeys, most teams use their identity provider's support rather than raw WebAuthn, so start from your provider's docs. The blip's note on hardware security keys for the highest assurance level (AAL3), such as privileged access, is a pointer: that's the territory of device-bound credentials, which this plan only touches on.

## Review the blip

- [ ] **~5 min** · Re-read [Passkeys](https://www.thoughtworks.com/radar/techniques/passkeys) now that you know the topic.

## Related blips

- **[[Zero trust architecture]]**: strong, phishing-resistant identity is the foundation of zero trust, and passkeys provide it for people.
