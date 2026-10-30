# Troubleshooting and ownership

## The app does not start

1. Confirm `python3 --version` is 3.12 or newer and `uv --version` works.
2. Run `uv sync --locked --group dev` from the repository root.
3. Reset synthetic state with `uv run python -m scripts.reset_db`.
4. Start on the documented loopback listener: `uv run python run.py`.
5. Confirm identity before browsing: `curl -s http://127.0.0.1:8765/api/health` must report `juniper-vale-loss-desk`, `synthetic-local`, and `synthetic`.

## A form returns 403

Check the selected role first. If the role should have authority, reload the page before resubmitting so the actor-bound CSRF token matches the current cookie. The role matrix is in `docs/roles-and-security.md`.

## The seed looks stale

Run the reset command. The local database under `.local/` is disposable and ignored by Git. Never replace committed seed definitions with real data.

## A learner request changed code shape

- Run tests and lint.
- Refresh `.ua/knowledge-graph.json` with `UNDERSTAND_NO_WORKTREE_REDIRECT=1` and keep auto-update disabled.
- Regenerate or update affected Archify candidates and HTML.
- Run the documentation drift tests.
- Update the ADR or teaching-debt row that explains the change.

## Ownership

Use `docs/architecture.md` for code ownership, `docs/roles-and-security.md` for authority, `docs/curriculum-map.md` for objective placement, and `docs/teaching-debt.md` before changing a seam. New learners should start with `docs/UA_ONBOARDING.md`.
