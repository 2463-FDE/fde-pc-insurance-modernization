# Loss Desk onboarding guide

## Project overview

Juniper Vale Mutual Loss Desk is a fictional, local-only P&C operations starter for LTIM Weeks 1–5. It gives learners a complete policy, claim, evidence, and human-decision journey while leaving model, retrieval, agent, orchestration, and graph improvements visibly unsolved.

- **Runtime:** Python 3.12+, FastAPI, Jinja2, Uvicorn
- **State:** SQLite with deterministic synthetic seed data
- **Interface:** server-rendered HTML, local CSS, and a small progressive JavaScript layer
- **Verification:** Pytest, Ruff, JSON Schema, composed-page Hallmark checks, and a contained real-browser matrix
- **Hard boundary:** no production data, cloud credentials, outbound messaging, or external model calls

Start with [README.md](../README.md), then run:

```bash
uv sync --locked --group dev
uv run python -m scripts.reset_db
uv run python run.py
```

Open `http://127.0.0.1:8765/welcome` and choose a synthetic role.

## Architecture layers

### 1. Interface and delivery

The loopback entry point, FastAPI application factory, HTTP adapters, Jinja workbench, CSS system, and progressive JavaScript live here. Routes translate requests and authority into service calls; templates do not own business decisions.

Key files: `run.py`, `app/main.py`, `app/routes/web.py`, `app/routes/api.py`, `app/templates/base.html`, `app/templates/claim_detail.html`, and `app/static/`.

### 2. Domain and workflow authority

Shared roles, permissions, claim states, evidence states, transition rules, CSRF handling, and workflow services enforce the business boundary. Adjusters retain final decision authority.

Key files: `app/domain.py`, `app/auth.py`, `app/services/claims.py`, and `app/services/evidence.py`.

### 3. Persistence and synthetic state

Environment-backed settings select local paths. SQLite stores policies, claims, evidence, events, and audit records. The seed can recreate the same learning state at any time.

Key files: `app/config.py`, `app/db.py`, `app/repositories.py`, and `app/seed.py`.

### 4. Modernization seams

Provider-neutral protocols define learner-owned extension points. The included adapters are intentionally limited, deterministic, and explicit about what they are not.

Key files: `app/modernization/contracts.py` and `app/modernization/local_baseline.py`.

### 5. Scenario and operations tooling

Local commands reset state and reveal delayed stakeholder messages. Committed fixtures define unsolved change requests and retrieval evaluation cases.

Key files: `scripts/reset_db.py`, `scripts/scenario.py`, `training/change_requests.json`, `training/stakeholder_threads.json`, and `training/evaluation/rag_cases.json`.

### 6. Executable verification

Tests cover the full business journey, authorization, CSRF, escaping, headers, deterministic fixtures, modernization limitations, pages, and the handoff contract.

Key files: `tests/conftest.py`, `tests/test_business_journey.py`, `tests/test_security.py`, and `tests/test_modernization_baseline.py`.

### 7. Project and handoff contract

The Python manifest locks runtime intent. The engineering-evidence schema supports a file-only, domain-light handoff to the team payments project without introducing a live dependency.

Key files: `pyproject.toml`, `handoff/engineering-evidence-v1.schema.json`, `handoff/example-engineering-evidence.json`, and `handoff/payments-insurance-evidence.json`.

### 8. Documentation and decisions

Product intent, architecture, curriculum placement, security, teaching debt, source alignment, troubleshooting, and accepted ADRs define the operating envelope.

Key files: `PRODUCT.md`, `docs/architecture.md`, `docs/curriculum-map.md`, `docs/roles-and-security.md`, `docs/teaching-debt.md`, and `docs/adr/`.

## Key concepts

### Server authority, not hidden buttons

`app/domain.py` maps each role to explicit permissions. Every mutation route calls `require_permission`; removing a button in a template is never treated as authorization.

### Frozen coverage snapshots

First notice copies relevant policy facts onto the claim. Later mirror changes do not silently rewrite the decision context. This models an inherited insurance constraint and makes temporal reasoning visible.

### Append-only evidence and audit history

Evidence records, reviewer outcomes, claim events, and audit entries are added rather than overwritten. Service methods write business state and audit evidence in the same transaction.

### Human decision gate

Deterministic or future model output may support work, but it cannot approve, deny, or mutate claim status. The adjuster route and `ClaimService.decide` own that boundary.

### Honest modernization baselines

The local summary gateway says it is deterministic, keyword retrieval remains claim-scoped but semantically weak, and relationship export is labeled as relational JSON rather than Neo4j. See `docs/teaching-debt.md` before changing these seams.

### Progressive enhancement

Core navigation and forms work through ordinary server requests. `app/static/js/app.js` adds disclosure and in-flight feedback without becoming a second application runtime.

## Guided tour

1. **Read the contract:** `README.md`, `PRODUCT.md`, `docs/roles-and-security.md`, and `docs/curriculum-map.md`.
2. **Trace startup:** `run.py` → `app/main.py:create_app` → the web and API routers.
3. **Learn the vocabulary:** roles, permissions, statuses, and transition guards in `app/domain.py`; actor and CSRF checks in `app/auth.py`.
4. **Inspect state:** settings, schema, transactions, seed data, and repository aggregates in `app/config.py`, `app/db.py`, `app/seed.py`, and `app/repositories.py`.
5. **Walk a claim:** first notice, evidence prerequisites, transitions, and human decision logic in `app/services/claims.py`, alongside `tests/test_business_journey.py`.
6. **Review evidence:** append and review behavior in `app/services/evidence.py`, then see how `app/templates/claim_detail.html` exposes it.
7. **Find learner work:** compare `app/modernization/contracts.py` and `local_baseline.py` with `training/change_requests.json`.
8. **Close with evidence:** run the tests, inspect `docs/validation/browser-matrix.md` and `docs/teaching-debt.md`, and validate the bounded handoff in `docs/handoff.md`.

## File map

| Area | Files | Responsibility |
|---|---|---|
| Runtime | `run.py`, `app/main.py` | Loopback server and dependency wiring |
| HTTP | `app/routes/web.py`, `app/routes/api.py`, `app/routes/context.py` | HTML forms/pages, read APIs, shared context |
| Domain | `app/domain.py`, `app/auth.py` | Roles, permissions, states, transitions, CSRF |
| Workflow | `app/services/claims.py`, `app/services/evidence.py` | Transactional business mutations and audit writes |
| Data | `app/db.py`, `app/repositories.py`, `app/seed.py` | Schema, SQL queries, deterministic fixtures |
| UI | `app/templates/`, `app/static/` | Accessible workbench and progressive enhancement |
| Learning | `app/modernization/`, `training/` | Extension contracts, baselines, requests, evaluations |
| Validation | `tests/`, `scripts/render_hallmark_snapshots.py`, `docs/validation/browser-matrix.md` | Executable behavior, composed-page lint, and contained browser evidence |
| Handoff | `handoff/`, `docs/handoff.md` | Producer evidence truth and the explicit payments-compatible projection |

## Complexity hotspots

### `app/routes/web.py`

This is the largest adapter surface. Keep it thin: parse requests, enforce permission, delegate to services, and render or redirect. Do not move claim rules into handlers.

### `app/repositories.py`

Many screens depend on its joined dictionaries. Changes can alter templates, services, and tests at once. Preserve parameterized SQL and the transaction callback boundary.

### `app/services/claims.py`

Lifecycle rules, coverage snapshots, evidence prerequisites, and audit writes meet here. Add tests for every new transition or authority condition before changing it.

### `app/services/evidence.py`

Evidence is append-only and participates in decision readiness. Avoid updates that erase prior meaning or separate audit writes from the business transaction.

### `app/templates/claim_detail.html` and `app/static/css/app.css`

The main workbench combines the most states and role-gated controls. Check narrow screens, keyboard focus, long identifiers, untrusted text, empty evidence, and no-JavaScript behavior.

## Safe first change

Choose one change request in the Change Desk, add a failing test around its acceptance boundary, implement through the existing contract or service seam, update teaching debt, and rerun:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest
```
