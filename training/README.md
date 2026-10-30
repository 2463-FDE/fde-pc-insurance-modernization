# Synthetic scenario assets

Everything under `training/` is fictional and formative-only. It contains no learner data, scoring key, hidden solution, real client history, or external communication integration.

- `change_requests.json` contains the five unsolved Weeks 1–5 requests rendered in the technical-lead Change Desk.
- `stakeholder_threads.json` contains deterministic delayed pushback. A message is available when the supplied elapsed minute is greater than or equal to `available_after_minutes`.
- `evaluation/rag_cases.json` is the visible retrieval-quality starter set. Learners may add cases, but should not optimize only for this small set.

Inspect a thread without sending anything:

```bash
uv run python -m scripts.scenario JVM-202 --elapsed-minutes 45
```

The script prints only committed synthetic messages. It does not persist replies, call a model, or send email.
