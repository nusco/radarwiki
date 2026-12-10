- **Blip:** [Out-of-container functional testing](https://www.thoughtworks.com/radar/techniques/out-of-container-functional-testing)
- **Time:** ~35 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[Test at the appropriate level]].

---

## Current state (late 2026)

In 2012, Java web applications usually ran inside an application server, so testing one end to end meant deploying it first: slow, and hard to control. Once applications started embedding their own HTTP server, like Jetty, tests could start the whole application in a few seconds, call it through its real HTTP interface, and replace its databases and downstream services with fakes. That's the blip's technique. It became standard practice under the name "component tests": Spring Boot, Ktor, ASP.NET Core and most modern frameworks offer test helpers that start the app in-process, and tools like WireMock and Testcontainers provide the fakes or real dependencies in throwaway containers.

## Level 1 — Testing the service at its boundary (~35 min)

How to test a whole service quickly, without deploying it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/out-of-container-functional-testing) (~1 min) — the October 2012 version. Note the two benefits it claims: fast feedback and high coverage.
- [ ] **~15 min** · Read: [Testing Strategies in a Microservice Architecture](https://martinfowler.com/articles/microservice-testing/fallback.html) (Toby Clemson, martinfowler.com, Nov 2014, ~5 min for the section) — read only the "Component Testing" section, which describes this technique two years later, under a new name. Note the difference between in-process and out-of-process component tests.
- [ ] **~15 min** · **Do:** Look at the test suite of a service you know. Find out whether it has tests that start the whole service and call it through its API, and what they use in place of its database and the services it calls. Done when you can say how long those tests take, and which bugs they catch that unit tests don't.

## Wrap-up

This plan covers it. Running the application with its own embedded server, which makes these tests easy, is covered in [[Embedded servlet containers]].

## Review the blip

- [ ] **~5 min** · Re-read [Out-of-container functional testing](https://www.thoughtworks.com/radar/techniques/out-of-container-functional-testing) now that you know the topic.

## Related blips

- **[[Embedded servlet containers]]**: the embedded HTTP servers that made out-of-container tests fast.
- **[[Test at the appropriate level]]**: a blip from the same edition on testing each behavior as close to the code as possible.
- **[[Testcontainers]]**: a later tool that runs real dependencies in disposable containers, for tests like these.
