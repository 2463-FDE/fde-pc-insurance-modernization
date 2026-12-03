# Project agent memory

This file is the project's committed home for project-intrinsic agent knowledge: build, test, release, architecture, and sharp-edge notes that should travel with the code.

- Keep execution local: `uv sync --locked --group dev`, `uv run python -m scripts.reset_db`, then `uv run python run.py` on `127.0.0.1:8765`.
- Validate with `uv run ruff check .`, `uv run ruff format --check .`, and `uv run pytest`.
- Treat `app/domain.py` and `docs/roles-and-security.md` as the authority for role and human-decision boundaries; UI visibility never replaces server checks.
- Seed state is fictional and deterministic. Do not add production credentials, external model calls, outbound messaging, or insurance records.
- Modernization work belongs behind `app/modernization/contracts.py`; preserve the explicit limitations in `docs/teaching-debt.md` until the owning change request is implemented.
- Refresh `.ua/knowledge-graph.json`, `docs/UA_ONBOARDING.md`, and `.archify/` artifacts when architecture-relevant files change.

## Review guidelines

For Codex (and any reviewer) on learner pull requests. Learners fork this repo for the FDE program; the PR to their fork's `main` is their end-of-week delivery and is treated as a production push.

- **Context:** Juniper Vale Mutual Loss Desk is a synthetic insurer's inherited policy, claim and evidence app. Learners work solo in Weeks 1-5. The client's asks are in `training/change_requests.json` (JVM-101 to JVM-505, one per week); the week's constraints are in `docs/curriculum-map.md`.
- **Review against the ask:** find the change request this PR targets (the PR or its review request names it; otherwise infer from the week). Judge whether the PR delivers that request and nothing it does not ask for.
- **Major (must fix before merging to `main`):** the PR misses or breaks the targeted request; it weakens role or human-decision boundaries in `app/domain.py` / `docs/roles-and-security.md`; modernization work lands outside `app/modernization/contracts.py`; it adds production credentials, real insurance data, outbound messaging, or model calls that bypass the gateway's budget and fallback; tests, lint or format fail; the demo path in `README.md` no longer runs.
- **Minor:** missing evidence or tests for new behavior, unclear naming, docs not updated, teaching-debt limits removed without the owning request.
- **Scope creep:** flag work beyond the targeted request (later weeks' topics, new services, new frameworks, speculative features) as a finding to remove or defer. Do not suggest new features, rewrites or extra infrastructure. Prefer the smallest change that meets the ask.
- **Output:** list major findings first, then minor, then scope creep; each with file and line and the concrete change to make. End with one line: `Delivery: ready` or `Delivery: fix first`.

## Maintaining this file

Keep this file for knowledge useful to almost every future agent session in this project.
Do not repeat what the codebase already shows; point to the authoritative file or command instead.
Prefer rewriting or pruning existing entries over appending new ones.
When updating this file, preserve this bar for all agents and keep entries concise.
