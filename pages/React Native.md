- **Blip:** [React Native](https://www.thoughtworks.com/radar/languages-and-frameworks/react-native)
- **Time:** ~1 hour 40 minutes
- **Radar edition:** November 2015 to November 2016 (three editions) and April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know [[React JS]].

---

## Current state (late 2026)

Facebook released React Native in 2015: React's programming model, in JavaScript, rendering real native components on iOS and Android, unlike the web-view toolkits before it. It spread quickly, and also had famous departures, like Airbnb's in 2018, mostly over the "bridge" that slowed communication between JavaScript and native code. The New Architecture, enabled by default in late 2024, replaced the bridge with direct calls (JSI) and a new renderer (Fabric). With that, and the maturing Expo ecosystem, the April 2026 Radar moved React Native to Adopt as its default for cross-platform mobile apps. Its main competitor is [[Flutter]]. It isn't in the November 2026 Radar.

## Level 1 — What changed (~25 min)

Explain how React Native works, and what the New Architecture fixed.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/react-native) (~3 min for all versions) — read the April 2026 version for the move to Adopt, and the 2015 one for the original idea.
- [ ] **~20 min** · Read: [About the New Architecture](https://reactnative.dev/architecture/landing-page) (React Native docs, ~7 min) — why the old bridge was a bottleneck, and what synchronous calls and concurrent rendering make possible.

## Level 2 — Build an app (~1 hour 15 min)

Build a small mobile app with React Native and Expo, and run it on your phone.

- [ ] **~1 hour 15 min** · **Do:** Follow [Tutorial: Using React Native and Expo](https://docs.expo.dev/tutorial/introduction/) (Expo docs) through its first few chapters, and run the app on your own phone with Expo Go. Done when you've changed something in the code and seen it update on the phone instantly, and you can say how this compares with native development, if you know it.

## Wrap-up

This plan covers the basics. For a real app, the next topics are navigation and state management, both covered in the Expo docs. Why the Radar once warned against cross-platform toolkits is covered in [[Cross-platform mobile toolkits]].

## Review the blip

- [ ] **~5 min** · Re-read [React Native](https://www.thoughtworks.com/radar/languages-and-frameworks/react-native) now that you know the topic.

## Related blips

- **[[React JS]]**: React Native brings React's programming model to mobile.
- **[[Flutter]]**: Google's cross-platform framework, React Native's main alternative.
