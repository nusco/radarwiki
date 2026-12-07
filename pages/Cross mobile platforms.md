- **Blip:** [Cross mobile platforms](https://www.thoughtworks.com/radar/tools/cross-mobile-platforms)
- **Time:** ~25 minutes
- **Radar edition:** April 2010 to January 2011 (three editions)
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-07
- **Status:** #undone

The tools in the blip are gone, but the problem they solved is still with us, so this is a quick historical plan.

---

## Current state (late 2026)

In 2010, companies wanted apps on both iPhone and Android without writing everything twice. The blip names the two leading tools of the time: PhoneGap, which wrapped a web app in a native shell, and Appcelerator Titanium. Adobe bought PhoneGap in 2011 and donated its code to Apache as Cordova. Adobe shut PhoneGap down in 2020, saying that Progressive Web Apps had closed much of the gap with native apps, and Titanium faded too. The problem didn't go away, and the tools changed. Facebook's React Native (2015) and Google's Flutter (2017) now share code across platforms while drawing native or near-native interfaces, Kotlin Multiplatform shares only the logic, and Ionic's Capacitor carries on the web-wrapper approach.

## Level 1 — Bridging the gap (~25 min)

The web-wrapper approach, and why its creators wanted it to disappear.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/cross-mobile-platforms) (~1 min) — the January 2011 version, which describes PhoneGap and Titanium as a native compatibility layer for web apps.
- [ ] **~5 min** · Read: [Goodbye PhoneGap](https://cordova.apache.org/announcements/2020/08/14/goodbye-phonegap.html) (Apache Cordova contributors, Aug 2020, ~2 min) — the end of PhoneGap, and how it lived on as Cordova.
- [ ] **~15 min** · Read: [Mind the gap](https://adactio.com/journal/17309) (Jeremy Keith, Aug 2020, ~5 min) — a web developer's reaction to the same news: PhoneGap's own creator had said that its ultimate purpose was to cease to exist. Note his argument that a good tool aims to make itself unnecessary.

## Wrap-up

This plan covers it. The tools that followed have their own blips, starting with [[Cross-platform mobile toolkits]].

## Review the blip

- [ ] **~5 min** · Re-read [Cross mobile platforms](https://www.thoughtworks.com/radar/tools/cross-mobile-platforms) now that you know the topic.

## Related blips

- **[[Cross-platform mobile toolkits]]**: the later blip on the same problem.
- **[[PhoneGap-Apache Cordova|PhoneGap/Apache Cordova]]**: the tool that the January 2011 version names first, which later got its own blip.
- **[[iPhone]]**: the blip mentions Apple's attempts to block cross-platform tools for the iPhone.
