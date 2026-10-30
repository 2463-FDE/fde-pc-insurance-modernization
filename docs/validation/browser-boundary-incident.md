# Browser boundary correction record

Date: 2026-10-30 UTC

This record preserves a task-owned validation mistake so later evidence does not overstate browser isolation.

## What happened

Before the common build contract explicitly said the browser boundary applied to research contexts, the task-owned isolated browser session `fde-insurance-research` attempted an external Google search three times. The command reported that no page was selected, but each attempt still created an external tab that reached a Google automated-traffic interstitial. There was no pre-navigation egress denial, so these were external requests, not blocked-navigation proof.

After selecting an existing blank target, that same session reached these public pages:

- `https://www.ltimindtree.com/industries/insurance/`, which redirected to `https://www.ltm.com/industries/insurance`
- `https://www.ltm.com/industries/insurance/digital-engineering`
- `https://www.ltm.com/industries/insurance/leapfrog.html`, which normalized to the extensionless LTM URL

The selected Leapfrog page showed 157 browser network requests. The main LTM document and same-site assets returned responses, and at least one third-party Adobe tag asset also returned a response. Because egress denial was absent, page subresource egress was possible. The earlier statement that source navigation was authorized or proved isolated was incorrect.

## Bounded evidence and uncertainty

- Evidence inspected after correction was limited to the task-owned session’s target list and selected-page request list.
- No forbidden URL was replayed.
- No authenticated or personal browser profile was attached.
- No forms were submitted and no real customer, learner, or production data was entered.
- Cookies were not inspected. Public pages may have set ordinary site cookies; this remains unverified.
- The research browser is no longer used for source verification or QA.

## Corrected practice

Official-source facts are reverified with bounded unauthenticated HTTP reads of exact official URLs. Every later browser QA context must be a fresh task-owned context with local-only name resolution or equivalent egress denial established before its first navigation. This incident is excluded from passing browser QA evidence.
