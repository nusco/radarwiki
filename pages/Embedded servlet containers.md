- **Blip:** [Embedded servlet containers](https://www.thoughtworks.com/radar/tools/embedded-servlet-containers)
- **Time:** ~45 minutes
- **Radar edition:** March 2012 to May 2013 (three editions)
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[App containers]], which already covers the idea behind this blip: an application that brings its own web server. It assumes that you know a little Java.

---

## Current state (late 2026)

Traditionally, a Java web application was a file deployed into a servlet container, such as Tomcat or Jetty, that ran many applications. The blip recommended the reverse: embed the container inside the application, and start the whole thing with a plain `java` command. It went to Adopt in a year, and then became the norm. Spring Boot (2014) made the executable JAR with embedded Tomcat the default way to build Java services, and Dropwizard, Quarkus and Micronaut do the same. Container images completed the picture: each image runs one application with its own server. Other ecosystems, like Node.js and Go, always worked this way.

## Level 1 — An application that brings its own server (~45 min)

Build one and see how little is needed to run it.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/embedded-servlet-containers) (~2 min) — read the October 2012 and May 2013 versions. You read the March 2012 version in [[App containers]]. Note what the later versions say about testing.
- [ ] **~35 min** · **Do:** Generate a small web application on [Spring Initializr](https://start.spring.io/), with the "Spring Web" dependency, and add a controller that returns "hello". Build it, and run it with `java -jar`. Done when you can call it from a browser, and you can say which server it runs on, and where its version is decided.

## Wrap-up

This plan covers it. Why the traditional application servers fell out of favor is covered in [[Server - application container end-of-life|Server / application container end-of-life]].

## Review the blip

- [ ] **~5 min** · Re-read [Embedded servlet containers](https://www.thoughtworks.com/radar/tools/embedded-servlet-containers) now that you know the topic.

## Related blips

- **[[App containers]]**: the earlier blip on lightweight alternatives to application servers.
- **[[Server - application container end-of-life|Server / application container end-of-life]]**: the technique, from the same edition, of retiring shared application servers.
- **[[Out-of-container functional testing]]**: embedded servers made it fast to test a whole application from the outside.
- **[[Spring Boot]]**: the framework that made embedded containers the default in Java.
