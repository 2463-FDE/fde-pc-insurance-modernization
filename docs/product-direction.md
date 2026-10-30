# Product direction

## Design read

An internal insurance operations surface for service representatives, evidence reviewers, adjusters, and technical leads. The interface must feel dependable under daily use, make authority and evidence obvious, and avoid both generic blue enterprise dashboards and consumer-insurance marketing.

## Impeccable direction contract

- **THESIS:** Loss Desk behaves like a surveyor’s field book: every claim is a measured record with visible boundaries, annotations, and a traceable chain of evidence. It refuses interchangeable KPI cards and ornamental insurance imagery.
- **OWN-WORLD:** Cool green-gray paper, deep juniper ink, one safety-orange action signal, hairline survey rules, square data fields, and restrained 12–16px radii only where containment is functional.
- **STORY:** The worker sees the queue, confirms coverage, follows one claim’s evidence, performs only the actions their role permits, and leaves an audit trail.
- **FIRST VIEWPORT:** A narrow dark work rail, a role-and-environment bar, then a wide open-work ledger. The next authorized action sits beside the claim that needs it, not in a generic hero.
- **FORM:** Operate mode, grounded candidate 4, seed key `315005ef`. Code-led because no image-generation tool is available and the product itself is the visual material.
- **FINISH:** unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance

## Grounded candidates considered

1. Chain-of-custody evidence register
2. Claims jacket with indexed dividers
3. Incident-command status board
4. Surveyor’s field book and parcel annotations, selected by the direction roll
5. Underwriting manual with endorsement slips
6. Adjuster’s field notebook
7. Courthouse docket register

The category rut was a blue enterprise dashboard with equal metric cards. Its predictable opposite was a cinematic consumer-insurance experience. Neither was used.

## Challenger weighing

- **Darkroom exposure record:** declined on audience identification and product clarity. Kept discipline: overlapping rules must make conflicts visible without relying on color alone.
- **Crouwel construction grid:** declined on audience identification and product clarity. Kept discipline: alignment must be systematic enough to remain obvious at dense states.
- **Monochrome claim-and-proof marketing:** declined because it is a persuasion surface, not a work surface. Kept discipline: every automation statement should sit beside inspectable evidence.
- **Botanical life-stage folio:** declined on audience identification. Kept discipline: state progression should stay comparable at a fixed visual scale.
- **Jet-age ticket wallet:** competitive on workflow clarity, weaker on insurance-worker identification. Kept discipline: cancelled and superseded records remain visible rather than disappearing.
- **Airport wayfinding:** competitive on next-action clarity, weaker on domain identification. Kept discipline: each state should name one next authorized decision.

## Hallmark picks

**Hallmark · v2.0.0, reviewed source commit `6033bab2a8051b5454552d2e8e6cb8f27c483a42`**

- **Shape:** app-screen workbench, with the implemented product as the primary visual material
- **Theme:** custom functional world, surveyor’s field book translated into an insurance work surface
- **Chrome:** persistent work rail on desktop, compact horizontal destination strip on small screens
- **First screen:** open-work ledger and role boundary, not a marketing hero
- **Signature:** the evidence line, a claim’s coverage, evidence, state, and authority shown as one traceable record
- **Material:** real within this repository means executable screens and explicitly synthetic fixtures; absent means no logos, testimonials, customer metrics, photos, or real-client records
- **Motion:** only state feedback, 120–220ms, with reduced-motion fallbacks and no entrance choreography

## Physical scene

Claims staff use the application for long stretches in ordinary office light, often comparing dense records while speaking with another person. The default surface is light, with a dark navigation rail for orientation and no automatic dark mode. This is a task-specific choice, not a category default.
