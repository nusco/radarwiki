- **Blip:** [shadcn](https://www.thoughtworks.com/radar/languages-and-frameworks/shadcn)
- **Time:** ~55 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[React JS]], and assumes that you know the basics of Tailwind CSS. The exercise needs Node.js.

---

## Current state (late 2026)

shadcn/ui, created by a developer known as shadcn in 2023, isn't a component library you install: it's a collection of well-designed, accessible React components whose source code you copy into your project, with a command-line tool, and then own and change freely. Under the hood they use unstyled, accessible primitives, originally from Radix UI and now also from Base UI, styled with Tailwind CSS. It became one of the most popular ways to build React interfaces. Its "open code" approach also suits AI tools, which can read and modify the components, and AI app builders like v0 generate code with it. It has grown into a distribution platform: anyone can publish components through registries that the CLI installs, and it now has an MCP server for coding agents. The idea has spread to other frameworks, such as [[spartan-ui|spartan/ui]] for Angular.

## Level 1 — What it is (~15 min)

Know why shadcn/ui hands you the code instead of a package.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/shadcn) (~1 min) — copy-and-paste components, full ownership, and the comparison with MUI and Chakra UI.
- [ ] **~10 min** · Read: [Introduction](https://ui.shadcn.com/docs) (shadcn/ui docs, ~4 min) — "this is not a component library": the principles of open code, composition and distribution.

## Level 2 — Own your components (~35 min)

Add components to a project, and change them.

- [ ] **~35 min** · **Do:** Following the installation guide for [Vite](https://ui.shadcn.com/docs/installation/vite) (shadcn/ui docs), or for your framework, add shadcn/ui to a React project and install three components, such as a button, a dialog and a form input. Find their source in your project, change the button's variants to match a design of yours, and build a small dialog with the three. Done when it works, and you can say what you'd gain and lose compared with a component library that you only configure.

## Wrap-up

This plan covers it. Building forms with these components is covered in [[React Hook Form]].

## Review the blip

- [ ] **~5 min** · Re-read [shadcn](https://www.thoughtworks.com/radar/languages-and-frameworks/shadcn) now that you know the topic.

## Related blips

- **[[Chakra UI]]**: a conventional component library, where customization is harder than with shadcn.
- **[[Tailwind CSS]]**: the utility-first CSS framework that shadcn's components are styled with.
