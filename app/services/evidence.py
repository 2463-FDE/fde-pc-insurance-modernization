from __future__ import annotations

import hashlib
from dataclasses import dataclass

from app.domain import Actor, DomainError, EvidenceStatus
from app.repositories import Repositories
from app.services.common import next_number, record_audit, utc_now


@dataclass(slots=True)
class EvidenceService:
    repositories: Repositories

    def add(
        self,
        *,
        actor: Actor,
        claim_number: str,
        title: str,
        category: str,
        source: str,
        body: str,
    ) -> str:
        if not all(value.strip() for value in (title, category, source, body)):
            raise DomainError("Title, category, source, and evidence text are required.")
        if len(body.strip()) < 20:
            raise DomainError("Evidence text must be at least 20 characters.")
        now = utc_now()
        with self.repositories.write() as connection:
            claim = connection.execute(
                "SELECT id FROM claims WHERE claim_number = ?", (claim_number,)
            ).fetchone()
            if claim is None:
                raise DomainError("Claim not found.")
            evidence_number = next_number(
                connection, table="evidence", column="evidence_number", prefix="JVM-EV-"
            )
            clean_body = body.strip()
            connection.execute(
                """
                INSERT INTO evidence(
                    claim_id, evidence_number, title, category, body, source, status,
                    added_by, created_at, sha256
                ) VALUES (?, ?, ?, ?, ?, ?, 'RECEIVED', ?, ?, ?)
                """,
                (
                    claim["id"],
                    evidence_number,
                    title.strip(),
                    category.strip(),
                    clean_body,
                    source.strip(),
                    actor.id,
                    now,
                    hashlib.sha256(clean_body.encode()).hexdigest(),
                ),
            )
            connection.execute(
                """
                INSERT INTO claim_events(
                    claim_id, event_type, from_status, to_status, note, actor_id, created_at
                ) VALUES (?, 'EVIDENCE_ADDED', NULL, NULL, ?, ?, ?)
                """,
                (claim["id"], f"Added {evidence_number}: {title.strip()}.", actor.id, now),
            )
            record_audit(
                connection,
                actor_id=actor.id,
                action="evidence.add",
                entity_type="evidence",
                entity_id=evidence_number,
                details={"claim_number": claim_number, "category": category.strip()},
                created_at=now,
            )
        return evidence_number

    def review(
        self,
        *,
        actor: Actor,
        evidence_number: str,
        status: EvidenceStatus,
        note: str,
    ) -> str:
        if status not in {EvidenceStatus.VERIFIED, EvidenceStatus.REJECTED}:
            raise DomainError("Evidence review must verify or reject the record.")
        if len(note.strip()) < 8:
            raise DomainError("Add a short evidence review note.")
        now = utc_now()
        with self.repositories.write() as connection:
            evidence = connection.execute(
                """
                SELECT e.*, c.claim_number FROM evidence e
                JOIN claims c ON c.id = e.claim_id
                WHERE e.evidence_number = ?
                """,
                (evidence_number,),
            ).fetchone()
            if evidence is None:
                raise DomainError("Evidence not found.")
            if evidence["status"] != EvidenceStatus.RECEIVED.value:
                raise DomainError("Only received evidence can be reviewed.")
            connection.execute(
                """
                UPDATE evidence SET status = ?, verified_by = ?, verified_at = ? WHERE id = ?
                """,
                (status.value, actor.id, now, evidence["id"]),
            )
            connection.execute(
                """
                INSERT INTO claim_events(
                    claim_id, event_type, from_status, to_status, note, actor_id, created_at
                ) VALUES (?, 'EVIDENCE_REVIEWED', NULL, NULL, ?, ?, ?)
                """,
                (
                    evidence["claim_id"],
                    f"{evidence_number} marked {status.value}: {note.strip()}",
                    actor.id,
                    now,
                ),
            )
            record_audit(
                connection,
                actor_id=actor.id,
                action="evidence.review",
                entity_type="evidence",
                entity_id=evidence_number,
                details={
                    "claim_number": evidence["claim_number"],
                    "status": status.value,
                    "note": note.strip(),
                },
                created_at=now,
            )
        return evidence["claim_number"]
