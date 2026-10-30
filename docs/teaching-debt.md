# Bounded teaching debt

These limitations are intentional learner surfaces. They are deterministic, documented, and isolated from accidental insecurity.

| Debt | Current behavior | Why it remains | Request |
| --- | --- | --- | --- |
| Extractive local summary | Clips input words and marks `fallback_used=true` | Creates a safe provider seam without completing model integration | JVM-101 |
| Literal keyword retrieval | Scores token overlap inside one claim | Produces visible paraphrase, negation, and ranking misses | JVM-202 |
| Migrated evidence noise | AS400 rows share a migration banner; some have `sha256 = ''` because the backfill paused | Forces honest ingestion provenance instead of a clean corpus | JVM-202 |
| Tool schemas without an agent | Two read-only schemas exist, no loop executes them | Lets learners defend one-agent design and authority | JVM-303 |
| Checkpoint protocol without runtime | Interface only | Forces orchestration choice from workflow evidence, not starter bias | JVM-404 |
| Unresolved payload drift | A conflicting bridge retry is audited and refused, then goes nowhere | The escalation workflow is a real design decision, not plumbing | JVM-404 |
| Relational edge export | Returns nodes/edges from SQLite and predates the bridge, outbox, and mirror lineage tables | Supports graph modeling over a genuinely incomplete inherited export | JVM-505 |
| Generation-1 snapshots | Old claims keep `schemaVersion: 1` cents/codes shapes, including the `lim: 0` unmigrated sentinel | Decided claims are immutable; every reader must accept both generations forever | Cross-cutting; surfaces in JVM-101/303/505 |
| v1 wire dialect | `/api/v1/fnol` speaks MMDDYYYY, cause codes, and pinned acks beside the modern UI | Partner clients cannot be redeployed; extraction must preserve the contract | Cross-cutting; constrains JVM-404 |
| File-ledger dispatcher | The outbox dispatcher appends to a local file at-least-once | Teaches outbox/idempotency discipline without pre-building Week 6 streaming | Cross-cutting; Week 6+ territory |
| Local role switcher | Any local user can choose a synthetic persona | Demonstrates authorization but is not production identity | Cross-cutting, not a learner security defect |
| Plain-text evidence | No PDF/OCR pipeline | Keeps fixtures inspectable and avoids private documents | JVM-202 |

Do not “fix” a row silently. A change should reference its learner request or a new ADR, update the visible limitation, add executable evidence, and refresh Understand Anything and Archify artifacts.
