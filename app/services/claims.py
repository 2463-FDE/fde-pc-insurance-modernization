from __future__ import annotations

from dataclasses import dataclass

from app.domain import Actor, ClaimStatus, DomainError, assert_transition
from app.repositories import Repositories
from app.services.common import next_number, record_audit, utc_now


@dataclass(slots=True)
class ClaimService:
    repositories: Repositories

    def create_claim(
        self,
        *,
        actor: Actor,
        policy_number: str,
        incident_date: str,
        loss_type: str,
        summary: str,
        location: str,
    ) -> str:
        if not all(value.strip() for value in (incident_date, loss_type, summary, location)):
            raise DomainError("Every first-notice field is required.")
        if len(summary.strip()) < 20:
            raise DomainError("The loss summary must be at least 20 characters.")
        now = utc_now()
        with self.repositories.write() as connection:
            policy = connection.execute(
                "SELECT * FROM policies WHERE policy_number = ? AND status = 'ACTIVE'",
                (policy_number,),
            ).fetchone()
            if policy is None:
                raise DomainError("An active policy is required before a claim can be created.")
            if incident_date < policy["effective_date"] or incident_date > policy["expiry_date"]:
                raise DomainError("The incident date is outside the policy term.")
            claim_number = next_number(
                connection, table="claims", column="claim_number", prefix="JVM-CL-"
            )
            legacy_case_ref = f"AS400-{884000 + int(claim_number[-3:])}"
            cursor = connection.execute(
                """
                INSERT INTO claims(
                    claim_number, policy_id, incident_date, loss_type, summary, location,
                    coverage_snapshot_json, status, assigned_actor_id, created_by, created_at,
                    legacy_case_ref
                ) VALUES (?, ?, ?, ?, ?, ?, ?, 'SUBMITTED', 'eli.brooks', ?, ?, ?)
                """,
                (
                    claim_number,
                    policy["id"],
                    incident_date,
                    loss_type.strip(),
                    summary.strip(),
                    location.strip(),
                    policy["coverage_json"],
                    actor.id,
                    now,
                    legacy_case_ref,
                ),
            )
            connection.execute(
                """
                INSERT INTO claim_events(
                    claim_id, event_type, from_status, to_status, note, actor_id, created_at
                ) VALUES (?, 'CLAIM_CREATED', NULL, 'SUBMITTED', ?, ?, ?)
                """,
                (cursor.lastrowid, "First notice of loss recorded.", actor.id, now),
            )
            record_audit(
                connection,
                actor_id=actor.id,
                action="claim.create",
                entity_type="claim",
                entity_id=claim_number,
                details={"policy_number": policy_number, "status": "SUBMITTED"},
                created_at=now,
            )
        return claim_number

    def transition(
        self,
        *,
        actor: Actor,
        claim_number: str,
        target: ClaimStatus,
        note: str,
    ) -> None:
        if len(note.strip()) < 8:
            raise DomainError("Add a short reason for the state change.")
        now = utc_now()
        with self.repositories.write() as connection:
            claim = connection.execute(
                "SELECT * FROM claims WHERE claim_number = ?", (claim_number,)
            ).fetchone()
            if claim is None:
                raise DomainError("Claim not found.")
            current = ClaimStatus(claim["status"])
            assert_transition(current, target)
            verified_count = connection.execute(
                "SELECT COUNT(*) AS count FROM evidence WHERE claim_id = ? AND status = 'VERIFIED'",
                (claim["id"],),
            ).fetchone()["count"]
            if target is ClaimStatus.READY_DECISION and verified_count < 2:
                raise DomainError("Two verified evidence records are required for decision review.")
            if current is ClaimStatus.EVIDENCE_REQUIRED and target is ClaimStatus.UNDER_REVIEW:
                if verified_count < 1:
                    raise DomainError("Verify at least one evidence record before resuming review.")
            connection.execute(
                "UPDATE claims SET status = ? WHERE id = ?", (target.value, claim["id"])
            )
            connection.execute(
                """
                INSERT INTO claim_events(
                    claim_id, event_type, from_status, to_status, note, actor_id, created_at
                ) VALUES (?, 'STATUS_CHANGED', ?, ?, ?, ?, ?)
                """,
                (claim["id"], current.value, target.value, note.strip(), actor.id, now),
            )
            record_audit(
                connection,
                actor_id=actor.id,
                action="claim.transition",
                entity_type="claim",
                entity_id=claim_number,
                details={"from": current.value, "to": target.value, "note": note.strip()},
                created_at=now,
            )

    def decide(
        self,
        *,
        actor: Actor,
        claim_number: str,
        decision: ClaimStatus,
        reason: str,
    ) -> None:
        if decision not in {ClaimStatus.APPROVED, ClaimStatus.DENIED}:
            raise DomainError("Decision must be approved or denied.")
        if len(reason.strip()) < 20:
            raise DomainError("Decision rationale must be at least 20 characters.")
        now = utc_now()
        with self.repositories.write() as connection:
            claim = connection.execute(
                "SELECT * FROM claims WHERE claim_number = ?", (claim_number,)
            ).fetchone()
            if claim is None:
                raise DomainError("Claim not found.")
            if ClaimStatus(claim["status"]) is not ClaimStatus.READY_DECISION:
                raise DomainError("The claim must be ready for decision.")
            connection.execute(
                """
                UPDATE claims
                SET status = ?, decision = ?, decision_reason = ?, decided_at = ?
                WHERE id = ?
                """,
                (decision.value, decision.value, reason.strip(), now, claim["id"]),
            )
            connection.execute(
                """
                INSERT INTO claim_events(
                    claim_id, event_type, from_status, to_status, note, actor_id, created_at
                ) VALUES (?, 'HUMAN_DECISION', 'READY_DECISION', ?, ?, ?, ?)
                """,
                (claim["id"], decision.value, reason.strip(), actor.id, now),
            )
            record_audit(
                connection,
                actor_id=actor.id,
                action="claim.decide",
                entity_type="claim",
                entity_id=claim_number,
                details={"decision": decision.value, "reason": reason.strip()},
                created_at=now,
            )
