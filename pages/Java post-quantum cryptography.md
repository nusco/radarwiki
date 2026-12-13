- **Blip:** [Java post-quantum cryptography](https://www.thoughtworks.com/radar/languages-and-frameworks/java-post-quantum-cryptography)
- **Time:** ~1 hour
- **Radar edition:** April 2025 and November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know Java, and have done the [[Post-quantum cryptography]] plan, which explains the threat and the migration.

---

## Current state (late 2026)

NIST standardized the first post-quantum algorithms in 2024: ML-KEM for exchanging keys and ML-DSA for signatures, both based on lattices. JDK 24, released in March 2025, added native Java implementations of both (JEP 496 and JEP 497), behind the same `KeyPairGenerator`, `KEM` and `Signature` APIs that Java developers already use, so no third-party library is needed. .NET 10 added similar support. The Radar covered the topic in Assess twice in 2025, advising teams on these platforms to start adopting quantum-safe algorithms now. In November 2026 it moved the general technique, [[Post-quantum cryptography]], to Adopt, and this language-specific blip isn't in the 2026 Radars.

## Level 1 — What Java offers (~20 min)

Know which post-quantum algorithms the JDK supports, and through which APIs.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/java-post-quantum-cryptography) (~2 min for both versions) — the April version explains why, the November version urges adoption.
- [ ] **~15 min** · Read: [JEP 496: ML-KEM](https://openjdk.org/jeps/496) (OpenJDK, ~7 min) — the Summary, Motivation and the first code examples under Description: how ML-KEM plugs into the existing key and KEM APIs.

## Level 2 — Use it (~40 min)

Exchange a key and sign a message with quantum-resistant algorithms in Java.

- [ ] **~40 min** · **Do:** With JDK 24 or later, write a small program that generates an ML-KEM key pair, encapsulates a shared secret with the public key and decapsulates it with the private key, then checks that both sides got the same secret. Then sign and verify a message with ML-DSA, following the examples in [JEP 497](https://openjdk.org/jeps/497). Compare key and signature sizes with RSA and ECDSA. Done when both work, and you can say what the size difference would mean for a system you know.

## Wrap-up

This plan covers it for a generalist. The JDK's algorithms are building blocks: for TLS, check what post-quantum key exchange your JDK version and TLS stack support.

## Review the blip

- [ ] **~5 min** · Re-read [Java post-quantum cryptography](https://www.thoughtworks.com/radar/languages-and-frameworks/java-post-quantum-cryptography) now that you know the topic.

## Related blips

- **[[Post-quantum cryptography]]**: the general technique, which the Radar moved to Adopt in November 2026.
