- **Blip:** [Supabase](https://www.thoughtworks.com/radar/platforms/supabase)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know SQL and the basics of a web front end, such as React.

---

## Current state (late 2026)

Supabase, founded in 2020, started as "the open-source Firebase alternative": a backend as a service where you get a database, authentication, file storage, real-time updates and serverless functions, and call them directly from your front end. Unlike Firebase, it's built on PostgreSQL, so your data lives in an ordinary SQL database that you can query, extend and move elsewhere. It grew enormously with AI app builders: tools like Lovable and Bolt generate apps on top of Supabase, and many vibe-coded apps run on it. That popularity has a security side: Supabase relies on Postgres row-level security to protect data that the browser queries directly, and apps that forget to configure it have leaked their users' data.

## Level 1 — What it is (~20 min)

Know what Supabase gives you, and how it's built.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/supabase) (~1 min) — the services, the Postgres foundation, and the advice for prototypes and MVPs.
- [ ] **~15 min** · Read: [Architecture](https://supabase.com/docs/guides/getting-started/architecture) (Supabase docs, ~4 min) — how Supabase assembles open-source tools around Postgres, and what "open source, portable" means in practice.

## Level 2 — Build on it (~55 min)

Build a small app on Supabase, and secure it.

- [ ] **~55 min** · **Do:** Follow [Build a User Management App with React](https://supabase.com/docs/guides/getting-started/tutorials/with-react) (Supabase docs), or the same tutorial for your framework, on a free Supabase project. Then read the opening sections of [Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security) (Supabase docs), and check the policies on your tables: try to read another user's data from the browser console with the public key. Done when your app works, and you can explain why one user can't read another's data.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Supabase](https://www.thoughtworks.com/radar/platforms/supabase) now that you know the topic.

## Related blips

- **[[Firebase]]**: the platform Supabase offers an open-source alternative to, built on PostgreSQL instead.
