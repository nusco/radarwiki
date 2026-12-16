- **Blip:** [Medusa](https://www.thoughtworks.com/radar/languages-and-frameworks/medusa)
- **Time:** ~1 hour
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know TypeScript and Node.js. The exercise needs Node.js and PostgreSQL, or Docker.

---

## Current state (late 2026)

E-commerce platforms tend to fall into two camps: hosted products like Shopify, quick to start but hard to bend to unusual needs, and big enterprise suites, flexible but heavy. Medusa is an open-source, "headless" commerce platform in TypeScript: a Node.js backend with modules for products, carts, orders, payments and more, an admin dashboard, and APIs for any storefront, such as its Next.js starter. You customize it by extending or replacing modules and writing workflows in code, which is how it avoids the "80/20 trap" the blip describes. Its version 2, released in late 2024, rebuilt it around that modular architecture. The company behind it also offers Medusa Cloud for hosting. It's actively developed, with frequent releases.

## Level 1 — What it is (~15 min)

Know how Medusa is built, and how you customize it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/medusa) (~1 min) — the 80/20 trap of e-commerce platforms, and Medusa's balance of modules and customization.
- [ ] **~10 min** · Read: [Introduction to Medusa Commerce](https://docs.medusajs.com/learn) (Medusa docs, ~4 min) — the architecture: commerce modules, the framework for customizing them, and the admin.

## Level 2 — Run a store (~40 min)

Run Medusa locally, and customize it.

- [ ] **~40 min** · **Do:** Follow [Set Up Medusa Locally](https://docs.medusajs.com/cloud/setup-locally) (Medusa docs) to create a project with the admin dashboard and the Next.js storefront. Add a product in the admin and buy it in the storefront. Then add one small customization from the docs' guides, such as a custom API route. Done when your customization works, and you can say how it would compare with doing the same in a hosted platform.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Medusa](https://www.thoughtworks.com/radar/languages-and-frameworks/medusa) now that you know the topic.

## Related blips

- **[[Next.js]]**: the React framework of Medusa's storefront starter.
