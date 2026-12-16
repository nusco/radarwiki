- **Blip:** [CocoaPods](https://www.thoughtworks.com/radar/tools/cocoapods)
- **Time:** ~25 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Caution
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know the basics of iOS or macOS development.

---

## Current state (late 2026)

CocoaPods was the main dependency manager for iOS and macOS projects for over a decade, from 2011, long before Apple offered one. Apple's own Swift Package Manager, integrated into Xcode, gradually took its place. In August 2024 the CocoaPods team [announced](https://blog.cocoapods.org/CocoaPods-Support-Plans/) that the project was in maintenance mode, and the Radar put it on Hold (currently Caution) two months later. The team then made its central registry, the "trunk", read-only, so that no new pods or versions can be published, while existing ones keep working. In other words, projects that still use CocoaPods keep building, but their dependencies will stop getting updates. Migrating to Swift Package Manager is the way forward.

## Level 1 — What happened (~15 min)

Know why CocoaPods wound down, and what it means for existing projects.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/cocoapods) (~1 min) — maintenance mode, and the advice to move to Swift Package Manager.
- [ ] **~10 min** · Read: [CocoaPods Support & Maintenance Plans](https://blog.cocoapods.org/CocoaPods-Support-Plans/) (Orta Therox, CocoaPods blog, Aug 2024, ~4 min) — the maintainer explains why, after 13 years, the project is in maintenance mode, and what that means in practice.

## Level 2 — Plan a migration (~5 min)

Check what moving off CocoaPods would take.

- [ ] **~5 min** · **Do:** If you have an app that uses CocoaPods, list its pods from the `Podfile`, and check which ones are available through Swift Package Manager. Done when you know which dependencies block the migration, if any.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [CocoaPods](https://www.thoughtworks.com/radar/tools/cocoapods) now that you know the topic.

## Related blips

- **[[Swift Package Manager]]**: Apple's dependency manager, integrated into Xcode, which CocoaPods' team recommends moving to.
