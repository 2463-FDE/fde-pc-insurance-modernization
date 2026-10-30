# Architecture visualizations

These standalone local HTML views are generated with Archify from committed repository evidence. Open them directly in a browser; they do not load application data or require a running server.

- [System architecture](loss-desk-architecture.html) — modular monolith boundaries and dependency flow
- [Claim journey](claim-journey.html) — policy confirmation through the human decision
- [SQLite data model](loss-desk-erd.html) — actors, policies, claims, evidence, events, and audit records
- [Claim authority lifecycle](claim-authority-lifecycle.html) — guarded states and role-owned exits

The committed candidates live under `.archify/`; machine-specific delivery receipts are ignored. Regenerate a view when its cited source ranges or architecture meaning changes.
