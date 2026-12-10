- **Blip:** [Cross-platform mobile toolkits](https://www.thoughtworks.com/radar/tools/cross-platform-mobile-toolkits)
- **Time:** ~35 minutes
- **Radar edition:** July 2011 and March 2012
- **Quadrant:** Tools
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[Cross mobile platforms]], which tells the story of the first cross-platform tools.

---

## Current state (late 2026)

The Radar put cross-platform mobile toolkits on Hold (currently Caution), because they delivered compromised apps on every platform, just as cross-platform desktop toolkits had before them. That was true of the tools of 2012, and the debate went on for a decade. React Native (2015) and Flutter (2017) shared most of the code while giving apps a native feel, and the Radar later recommended both. They still ran into the blip's problems, though: Airbnb dropped React Native in 2018 after two years, citing both technical and organizational costs. Today, cross-platform frameworks are a mainstream choice, and Kotlin Multiplatform offers a middle way that shares the logic and keeps the user interface native. The trade-off the blip describes hasn't disappeared, it has just become cheaper.

## Level 1 — Why "write once" disappoints (~35 min)

The blip's skepticism, and a well-documented case that proved it partly right.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/cross-platform-mobile-toolkits) (~1 min) — the March 2012 version. Note the comparison with desktop toolkits.
- [ ] **~30 min** · Read: [Sunsetting React Native](https://medium.com/airbnb-engineering/sunsetting-react-native-1868ba28e30a) (Gabriel Peal, Airbnb Engineering, Jun 2018, ~10 min) — the part of Airbnb's series that explains why they went back to native apps after two years of React Native. Note which reasons are about the technology, and which are about the teams.

## Wrap-up

This plan covers it. The modern frameworks have their own blips, such as [[React Native]] and [[Flutter]].

## Review the blip

- [ ] **~5 min** · Re-read [Cross-platform mobile toolkits](https://www.thoughtworks.com/radar/tools/cross-platform-mobile-toolkits) now that you know the topic.

## Related blips

- **[[Cross mobile platforms]]**: the earlier blip on the same problem, which named PhoneGap and Titanium.
- **[[PhoneGap-Apache Cordova|PhoneGap/Apache Cordova]]**: one of the toolkits of the time, which later got its own blip.
- **[[React Native]]**: a later cross-platform framework, which the Radar recommended.
- **[[Flutter]]**: Google's cross-platform framework, another later answer to the same problem.
