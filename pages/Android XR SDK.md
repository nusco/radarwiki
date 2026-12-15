- **Blip:** [Android XR SDK](https://www.thoughtworks.com/radar/languages-and-frameworks/android-xr-sdk)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've built an Android app with Kotlin and Jetpack Compose. The exercise needs Android Studio.

---

## Current state (late 2026)

Android XR is Google's version of Android for extended reality devices, built with Samsung and Qualcomm and announced in December 2024. It runs most existing Android apps as floating panels, and its SDK lets you go further: "spatialize" an app with panels and 3D content placed around the user, or build fully immersive experiences, with Jetpack Compose, Unity, OpenXR, WebXR, and now also Godot and Unreal. The first device, Samsung's Galaxy XR headset, went on sale in October 2025, and glasses are coming, with developers getting early hardware. The SDK is still in developer preview: the fourth preview came out in May 2026, with its core libraries heading to beta. Its main rival is Apple's visionOS.

## Level 1 — What it is (~15 min)

Know what Android XR offers developers, and the choices it gives them.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/android-xr-sdk) (~1 min) — existing apps on XR, spatializing apps, and building new ones.
- [ ] **~10 min** · Read: [Build for Android XR](https://developer.android.com/develop/xr/get-started) (Android docs, ~3 min) — immersive and augmented experiences, the devices, and the tools for each.

## Level 2 — Spatialize an app (~1 hour)

Turn a regular Compose app into a spatial one, on the emulator.

- [ ] **~1 hour** · **Do:** Work through [Learn Android XR Fundamentals: Part 1](https://developer.android.com/codelabs/xr-fundamentals-part-1) (Android codelab), which sets up the Android XR emulator and turns a Compose app into one with spatial panels. Done when your app runs in full space on the emulator, and you can say how much of an existing app of yours would carry over.

## Wrap-up

This plan covers it for a generalist. XR is still a niche: if you don't build for headsets or glasses, the Level 1 overview is enough.

## Review the blip

- [ ] **~5 min** · Re-read [Android XR SDK](https://www.thoughtworks.com/radar/languages-and-frameworks/android-xr-sdk) now that you know the topic.

## Related blips

- **[[Jetpack Compose]]**: the UI toolkit the Android XR SDK builds on for spatial apps.
- **[[WebXR Device API]]**: the web standard for XR, one of the ways to build for Android XR.
