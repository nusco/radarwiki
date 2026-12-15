- **Blip:** [React Hook Form](https://www.thoughtworks.com/radar/languages-and-frameworks/react-hook-form)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** April 2021 and April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[React JS]], and assumes that you've built a React component with state.

---

## Current state (late 2026)

React Hook Form, released in 2019, manages form state and validation in React with hooks. Its main idea is to leave form inputs "uncontrolled": the browser keeps each field's value, and the library reads it when needed, instead of storing every keystroke in React state. That avoids re-rendering the whole form on every change, which makes big forms fast. It plugs into schema libraries like Zod and Yup through "resolvers", and into component libraries like shadcn/ui. It overtook Formik, the previous favorite, and it's still actively developed. Newer options exist: React 19 added form actions for simple forms, and TanStack Form offers a fully type-safe alternative. For large forms, React Hook Form remains the default.

## Level 1 — The idea (~20 min)

Know the difference between controlled and uncontrolled inputs, and why it matters for forms.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/react-hook-form) (~2 min) — read both versions: uncontrolled components, validation libraries and integration.
- [ ] **~15 min** · Read: the section "Controlled and uncontrolled components" in [Sharing State Between Components](https://react.dev/learn/sharing-state-between-components) (React docs, ~4 min) — the distinction that React Hook Form is built on.

## Level 2 — Build a form (~45 min)

Build a form with validation, and see how little it re-renders.

- [ ] **~45 min** · **Do:** Following [Get Started](https://react-hook-form.com/get-started) (React Hook Form docs), build a registration form with five fields, including a select and a checkbox. Validate it with a Zod schema through the resolver, and show the error messages. Then add a `console.log` in the component's body, type into a field, and count the renders. Done when the form validates correctly, and you can explain why it doesn't re-render on every keystroke.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [React Hook Form](https://www.thoughtworks.com/radar/languages-and-frameworks/react-hook-form) now that you know the topic.

## Related blips

- **[[shadcn]]**: a library of controlled components that you can use with React Hook Form.
