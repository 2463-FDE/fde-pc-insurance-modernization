# Bounded teaching debt

These limitations are intentional learner surfaces. They are deterministic, documented, and isolated from accidental insecurity.

| Debt | Current behavior | Why it remains | Request |
| --- | --- | --- | --- |
| Extractive local summary | Clips input words and marks `fallback_used=true` | Creates a safe provider seam without completing model integration | JVM-101 |
| Literal keyword retrieval | Scores token overlap inside one claim | Produces visible paraphrase, negation, and ranking misses | JVM-202 |
| Tool schemas without an agent | Two read-only schemas exist, no loop executes them | Lets learners defend one-agent design and authority | JVM-303 |
| Checkpoint protocol without runtime | Interface only | Forces orchestration choice from workflow evidence, not starter bias | JVM-404 |
| Relational edge export | Returns nodes/edges from SQLite and labels itself non-Neo4j | Supports graph modeling before infrastructure | JVM-505 |
| Local role switcher | Any local user can choose a synthetic persona | Demonstrates authorization but is not production identity | Cross-cutting, not a learner security defect |
| Plain-text evidence | No PDF/OCR pipeline | Keeps fixtures inspectable and avoids private documents | JVM-202 |

Do not “fix” a row silently. A change should reference its learner request or a new ADR, update the visible limitation, add executable evidence, and refresh Understand Anything and Archify artifacts.
