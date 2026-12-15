- **Blip:** [Tamagui](https://www.thoughtworks.com/radar/languages-and-frameworks/tamagui)
- **Time:** ~50 minutes
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[React Native]], and assumes that you know React for the web too.

---

## Current state (late 2026)

Tamagui is an open-source style library and UI kit for apps that share code between React on the web and React Native on mobile, created by Nate Wienert. You write components once, with a styling API and design tokens, and they render natively on each platform. Its distinctive part is an optional compiler that flattens styled components ahead of time, into atomic CSS on the web and plain style objects on native, so that they cost little at runtime. It has a dedicated following among teams building universal apps, often together with Expo, and it's still actively developed, now in its third major version. Its main alternative for the same goal is NativeWind, which brings Tailwind CSS to React Native.

## Level 1 — What it is (~15 min)

Know what Tamagui shares between web and native, and why it has a compiler.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/tamagui) (~1 min) — shared styles, the design system, and the optimizing compiler.
- [ ] **~10 min** · Read: [Introduction](https://tamagui.dev/docs/intro/introduction) (Tamagui docs, ~4 min) — the parts of Tamagui, and what the compiler does.

## Level 2 — Build with it (~30 min)

Run a universal app, and see one component on two platforms.

- [ ] **~30 min** · **Do:** Following [Installation](https://tamagui.dev/docs/intro/installation) (Tamagui docs), create one of its starter apps for web and Expo. Change a shared component's style using a design token, and look at the result on the web and on a phone or simulator. Then inspect the web output in the browser to see the atomic CSS the compiler produced. Done when the same component looks right on both, and you can say how much of your UI code you could share this way.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Tamagui](https://www.thoughtworks.com/radar/languages-and-frameworks/tamagui) now that you know the topic.

## Related blips

- **[[React Native]]**: the mobile framework that Tamagui shares styles and components with, alongside React on the web.
