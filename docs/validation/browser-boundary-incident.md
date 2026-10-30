# Browser boundary correction

An early public-source research context did not have independently proven local isolation or pre-navigation egress denial. Its browser activity is excluded from passing QA evidence, and the context is permanently ineligible for reuse by this project.

The detailed exposure record is held in the task’s private Firstmate workspace rather than in learner documentation. This repository records only the resulting practice:

- Verify public-source facts through bounded unauthenticated reads of exact official URLs.
- Treat a session label or failed visible command as insufficient proof of browser ownership, isolation, or blocked navigation.
- Use browser QA only in a fresh context whose task ownership and local/synthetic boundary are independently established.
- Establish egress denial before the context’s first navigation.
- Do not inspect unrelated tabs, history, profiles, cookies, or shared browser processes.

The committed application and its automated tests do not require browser access or public network egress.
