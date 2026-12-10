- **Blip:** [Selenium 2 testing of mobile websites](https://www.thoughtworks.com/radar/tools/selenium-2-testing-of-mobile-websites)
- **Time:** ~25 minutes
- **Radar edition:** July 2011
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-10
- **Status:** #undone

The drivers in the blip were retired years ago, so this is a quick historical plan. It assumes that you know roughly what Selenium does.

---

## Current state (late 2026)

Selenium 2 (2011) merged Selenium with WebDriver, which drove real browsers through their own automation hooks. It came with drivers for the browsers of iPhones, Android phones and BlackBerrys, so the same acceptance tests could run on desktop and mobile. In 2013, the Selenium project retired its own mobile drivers in favor of separate projects, and Appium won among them: it uses the same WebDriver protocol to test mobile websites, native apps and hybrid apps. WebDriver itself became a W3C standard in 2018. Today, most teams test mobile websites by emulating devices in desktop browsers, with tools like Playwright, and keep real devices, often rented from cloud device farms, for the final checks.

## Level 1 — One test suite, many devices (~25 min)

How Selenium reached phones, and who took over.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/selenium-2-testing-of-mobile-websites) (~1 min) — note the "key challenge" it mentions, and that it only needs solving once.
- [ ] **~10 min** · Read: [Android and iOS Support](https://www.selenium.dev/blog/2013/android-and-ios-support/) (Simon Stewart, Selenium blog, Dec 2013, ~3 min) — the creator of WebDriver tells how Selenium's mobile drivers came to be, and why the project handed them over to Selendroid, ios-driver and Appium.
- [ ] **~10 min** · Skim: [Appium Project History](https://appium.io/docs/en/latest/intro/history/) (Appium docs) — the project that took over, from a hack in 2011 to the standard tool for mobile testing.

## Wrap-up

This plan covers it. The tool that inherited the role is covered in [[Appium]].

## Review the blip

- [ ] **~5 min** · Re-read [Selenium 2 testing of mobile websites](https://www.thoughtworks.com/radar/tools/selenium-2-testing-of-mobile-websites) now that you know the topic.

## Related blips

- **[[Appium]]**: the WebDriver-based tool that took over mobile testing.
- **[[Mobile web]]**: the blip on mobile websites, which these tests were for.
- **[[Acceptance test of journeys]]**: the kind of acceptance tests that the blip wanted to run on every device.
