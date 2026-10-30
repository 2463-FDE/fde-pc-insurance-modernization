# Architecture and limits

## Chosen shape

Loss Desk is one FastAPI modular monolith with server-rendered HTML, progressive JavaScript, and SQLite. The application has one process, one database file, one authorization model, and no background worker. This is intentionally smaller than a microservice platform.

```text
Browser
  -> FastAPI web/API routes
     -> authorization and CSRF boundary
     -> claim/evidence business services
     -> repositories
     -> SQLite synthetic state

Modernization seams
  -> deterministic ModelGateway fallback
  -> keyword EvidenceRetriever
  -> read-only tool schemas
  -> empty workflow checkpoint protocol
  -> relational relationship export
```

## Why this stack

- The Weeks 1–5 curriculum is Python-heavy.
- Server rendering keeps the first-day journey usable without JavaScript or a Node build.
- FastAPI exposes clear request, service, authorization, and JSON seams.
- SQLite makes reset and inspection deterministic with no Docker requirement.
- A single deployment unit makes ownership and inherited coupling visible before learners choose where a seam deserves extraction.

## Honest limits

SQLite is not PostgreSQL. It serializes writes differently, lacks comparable operational behavior, and is not a production scaling claim. The keyword retriever is not Chroma or semantic retrieval. The relationship export is not Neo4j or GraphRAG. The deterministic gateway is not a model. The stakeholder thread is not email. The application has no production identity provider, network integration, hosted telemetry backend, cloud resources, or external document store.

## Inherited constraints

- Policy data is a synthetic overnight mirror and is read-only in Loss Desk.
- Claim creation freezes the policy coverage JSON at the loss date.
- Legacy case references remain visible because downstream reconciliation still expects them.
- Evidence is append-only. Review changes status and appends events; it never edits submitted text or checksum.
- Claims require two verified evidence records before decision review.
- Only adjusters can change claim state or record a decision.
- The local role switcher demonstrates authorization behavior; it is explicitly not production authentication.

## Service ownership

| Area | Authoritative code | Owns |
| --- | --- | --- |
| HTTP and security headers | `app/main.py`, `app/routes/` | local entrypoints, CSP, forms, JSON responses |
| Authorization | `app/auth.py`, `app/domain.py` | role permissions, CSRF, actor cookie lookup |
| Claim behavior | `app/services/claims.py` | first notice, state gates, human decisions, audit events |
| Evidence behavior | `app/services/evidence.py` | append-only evidence and review outcomes |
| Persistence | `app/db.py`, `app/repositories.py`, `app/seed.py` | schema, deterministic fixtures, query shape |
| Curriculum seams | `app/modernization/` | deterministic baseline interfaces and planned extension points |
| Scenario content | `training/` | unsolved requests, delayed messages, visible eval cases |

## Request trace

For one first-notice request, follow:

1. `app/templates/claim_new.html` submits a same-origin form with a CSRF token.
2. `app/routes/web.py:create_claim` checks the current role and token.
3. `app/services/claims.py:ClaimService.create_claim` validates policy term and business fields.
4. The service copies `policies.coverage_json` into `claims.coverage_snapshot_json`.
5. The same transaction appends `claim_events` and `audit_log`.
6. The route redirects to the claim detail, which reads through `app/repositories.py`.

The JSON API is inspectable but does not bypass these mutation rules; mutations are form endpoints with the same server checks.
