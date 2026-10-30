from __future__ import annotations

import hashlib
import json
from pathlib import Path

from app.db import initialize, transaction

SEED_VERSION = "2026-10-30.1"

ACTORS = [
    ("maya.chen", "Maya Chen", "service_rep", "Policy service representative"),
    ("eli.brooks", "Eli Brooks", "adjuster", "Claims adjuster"),
    ("priya.nair", "Priya Nair", "evidence_reviewer", "Evidence reviewer"),
    ("theo.martin", "Theo Martin", "technical_lead", "Technical lead"),
]

POLICIES = [
    (
        "JVM-HO-20481",
        "Avery Holloway",
        "418 Lantern Pine Road, Alder Fork, Oregon",
        "2026-01-01",
        "2026-12-31",
        "ACTIVE",
        {"dwelling": 420000, "other_structures": 42000, "deductible": 2500},
        "2026-10-29T02:10:00Z",
    ),
    (
        "JVM-PA-18732",
        "Morgan Bell",
        "92 Quarry Lane, Bellwether, Pennsylvania",
        "2026-04-15",
        "2027-04-14",
        "ACTIVE",
        {"personal_auto_liability": 300000, "collision_deductible": 1000},
        "2026-10-29T02:10:00Z",
    ),
    (
        "JVM-HO-19307",
        "Riley North",
        "707 Moss Harbor Avenue, Cedar Reach, Washington",
        "2025-11-20",
        "2026-11-19",
        "ACTIVE",
        {"dwelling": 365000, "other_structures": 36500, "deductible": 1500},
        "2026-10-29T02:10:00Z",
    ),
]

CLAIMS = [
    (
        "JVM-CL-260014",
        "JVM-HO-20481",
        "2026-10-24",
        "Wind and falling branch",
        "A wind-thrown branch opened a section of the detached garage roof.",
        "Detached garage at insured property",
        "UNDER_REVIEW",
        "eli.brooks",
        "maya.chen",
        "2026-10-24T16:18:00Z",
        "AS400-884219",
    ),
    (
        "JVM-CL-260015",
        "JVM-PA-18732",
        "2026-10-26",
        "Low-speed collision",
        "The insured vehicle was struck while stopped at a signed intersection.",
        "Stonebridge Avenue and 4th Street",
        "EVIDENCE_REQUIRED",
        "eli.brooks",
        "maya.chen",
        "2026-10-26T21:42:00Z",
        "AS400-884227",
    ),
    (
        "JVM-CL-260016",
        "JVM-HO-19307",
        "2026-10-28",
        "Water discharge",
        "A supply line released water into the kitchen cabinet and flooring area.",
        "Kitchen at insured property",
        "SUBMITTED",
        "eli.brooks",
        "maya.chen",
        "2026-10-28T13:05:00Z",
        "AS400-884233",
    ),
]

EVIDENCE = [
    (
        "JVM-EV-260041",
        "JVM-CL-260014",
        "Repair estimate",
        "estimate",
        "Synthetic estimate: replace 180 square feet of roofing and inspect sheathing. "
        "Example total $4,800 before deductible review.",
        "Policyholder portal simulation",
        "VERIFIED",
        "maya.chen",
        "2026-10-25T09:12:00Z",
        "priya.nair",
        "2026-10-25T15:30:00Z",
    ),
    (
        "JVM-EV-260042",
        "JVM-CL-260014",
        "Loss statement",
        "statement",
        "Synthetic statement: wind began after 14:00 local time. A branch was observed "
        "on the garage roof after the storm passed.",
        "Recorded call transcript simulation",
        "VERIFIED",
        "maya.chen",
        "2026-10-24T16:29:00Z",
        "priya.nair",
        "2026-10-25T15:34:00Z",
    ),
    (
        "JVM-EV-260043",
        "JVM-CL-260015",
        "Driver statement",
        "statement",
        "Synthetic statement: the vehicle was stationary at the sign when contact occurred "
        "at the rear bumper.",
        "Policyholder portal simulation",
        "RECEIVED",
        "maya.chen",
        "2026-10-27T08:05:00Z",
        None,
        None,
    ),
]


def seed_database(path: Path, *, force: bool = False) -> None:
    initialize(path)
    with transaction(path) as connection:
        existing = connection.execute(
            "SELECT value FROM app_meta WHERE key = 'seed_version'"
        ).fetchone()
        if existing and existing["value"] == SEED_VERSION and not force:
            return
        for table in ("audit_log", "claim_events", "evidence", "claims", "policies", "actors"):
            connection.execute(f"DELETE FROM {table}")  # noqa: S608 - fixed internal names
        connection.executemany(
            "INSERT INTO actors(id, name, role, title) VALUES (?, ?, ?, ?)", ACTORS
        )
        for policy in POLICIES:
            connection.execute(
                """
                INSERT INTO policies(
                    policy_number, holder_name, property_address, effective_date,
                    expiry_date, status, coverage_json, mirror_updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (*policy[:6], json.dumps(policy[6], sort_keys=True), policy[7]),
            )
        policy_ids = {
            row["policy_number"]: row["id"]
            for row in connection.execute("SELECT id, policy_number FROM policies")
        }
        for claim in CLAIMS:
            connection.execute(
                """
                INSERT INTO claims(
                    claim_number, policy_id, incident_date, loss_type, summary, location,
                    coverage_snapshot_json, status, assigned_actor_id, created_by, created_at,
                    legacy_case_ref
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    claim[0],
                    policy_ids[claim[1]],
                    *claim[2:6],
                    connection.execute(
                        "SELECT coverage_json FROM policies WHERE id = ?", (policy_ids[claim[1]],)
                    ).fetchone()["coverage_json"],
                    *claim[6:],
                ),
            )
        claim_ids = {
            row["claim_number"]: row["id"]
            for row in connection.execute("SELECT id, claim_number FROM claims")
        }
        for item in EVIDENCE:
            body = item[4]
            connection.execute(
                """
                INSERT INTO evidence(
                    evidence_number, claim_id, title, category, body, source, status,
                    added_by, created_at, verified_by, verified_at, sha256
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    item[0],
                    claim_ids[item[1]],
                    item[2],
                    item[3],
                    body,
                    item[5],
                    item[6],
                    item[7],
                    item[8],
                    item[9],
                    item[10],
                    hashlib.sha256(body.encode()).hexdigest(),
                ),
            )
        for claim_number, claim_id in claim_ids.items():
            claim = connection.execute(
                "SELECT status, created_by, created_at FROM claims WHERE id = ?", (claim_id,)
            ).fetchone()
            connection.execute(
                """
                INSERT INTO claim_events(
                    claim_id, event_type, from_status, to_status, note, actor_id, created_at
                ) VALUES (?, 'CLAIM_CREATED', NULL, ?, ?, ?, ?)
                """,
                (
                    claim_id,
                    claim["status"],
                    f"Synthetic seed created {claim_number}.",
                    claim["created_by"],
                    claim["created_at"],
                ),
            )
        connection.execute(
            "INSERT OR REPLACE INTO app_meta(key, value) VALUES ('seed_version', ?)",
            (SEED_VERSION,),
        )
