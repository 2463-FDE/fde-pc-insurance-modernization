# Hallmark validation

The Jinja files inherit `base.html`, so linting template fragments individually produces false floor findings for focus, overflow, and interaction states that are supplied by the composed shell. Validate composed pages instead.

```bash
uv run python -m scripts.render_hallmark_snapshots
node .local-tools/hallmark/sloplint.mjs \
  .ua/tmp/hallmark-snapshots \
  --genre editorial \
  --scope app \
  --stage page \
  --json
```

`.local-tools/hallmark/` is an ignored, pinned validation utility rather than an application dependency. The committed renderer uses an isolated disposable SQLite database and FastAPI's in-process test client. It makes no browser or network request.

Expected result: nine composed pages, with `0 FAIL`, `0 REFLEX`, and `0 WARN`.

This is static composed-page lint, not browser acceptance evidence. The separately contained real-browser matrix is recorded in [browser-matrix.md](browser-matrix.md).
