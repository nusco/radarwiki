- **Blip:** [MailSlurp](https://www.thoughtworks.com/radar/tools/mailslurp)
- **Time:** ~50 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you write automated end-to-end or integration tests.

---

## Current state (late 2026)

Testing flows that send emails or text messages, such as sign-up confirmations, password resets and one-time codes, usually means faking the mail server or checking a shared inbox by hand. MailSlurp is a commercial API service that creates real, disposable inboxes and phone numbers on demand, so a test can wait for the message, read it and follow its links. It has a free tier and client libraries for the main languages. If you only need to catch emails your own app sends in a test environment, self-hosted fake SMTP servers like Mailpit do that for free. MailSlurp's advantage is that messages travel through real email and SMS networks, as in production. The blip hasn't come back since April 2025.

## Level 1 — What it is (~15 min)

Know what MailSlurp does for email and SMS testing.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/mailslurp) (~1 min) — the problem with testing email workflows, and the features for automated and manual testing.
- [ ] **~10 min** · Skim: [Email and SMS integration testing guide](https://docs.mailslurp.com/testing/) (MailSlurp docs) — the typical test flow: create an inbox, trigger the email, wait for it, then check its content and links.

## Level 2 — Test with it (~35 min)

Test an email flow end to end.

- [ ] **~35 min** · **Do:** Create a free MailSlurp account. In an application of yours that sends email, such as a sign-up or password reset, write an automated test that creates a MailSlurp inbox, uses its address in the flow, waits for the email, and follows the link or code in it. Use the client library for your test language. Done when the test passes against a real environment, and you can say whether a fake SMTP server would have been enough for this test.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [MailSlurp](https://www.thoughtworks.com/radar/tools/mailslurp) now that you know the topic.

## Related blips

- **[[Playwright]]**: an end-to-end testing tool, where MailSlurp can supply the email part of a user journey.
