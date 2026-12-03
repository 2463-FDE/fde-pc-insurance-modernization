from __future__ import annotations

import json

from app.config import TRAINING_DIR
from app.db import connect
from app.seed import ACTORS, CLAIMS, EVIDENCE, POLICIES, seed_database


def test_seed_is_deterministic_after_mutation(app, client):
    with connect(app.state.settings.database_path) as connection:
        connection.execute(
            "UPDATE claims SET summary = 'changed locally' WHERE claim_number = 'JVM-CL-260014'"
        )
        connection.commit()
    seed_database(app.state.settings.database_path, force=True)
    with connect(app.state.settings.database_path) as connection:
        counts = {
            "actors": connection.execute("SELECT COUNT(*) FROM actors").fetchone()[0],
            "policies": connection.execute("SELECT COUNT(*) FROM policies").fetchone()[0],
            "claims": connection.execute("SELECT COUNT(*) FROM claims").fetchone()[0],
            "evidence": connection.execute("SELECT COUNT(*) FROM evidence").fetchone()[0],
        }
        summary = connection.execute(
            "SELECT summary FROM claims WHERE claim_number = 'JVM-CL-260014'"
        ).fetchone()[0]
    assert counts == {
        "actors": len(ACTORS),
        "policies": len(POLICIES),
        "claims": len(CLAIMS),
        "evidence": len(EVIDENCE),
    }
    assert summary.startswith("A wind-thrown branch")


def test_change_requests_cover_weeks_one_through_five():
    payload = json.loads((TRAINING_DIR / "change_requests.json").read_text())
    requests = payload["requests"]
    assert payload["fictional"] is True
    assert [item["week"] for item in requests] == [1, 2, 3, 4, 5]
    assert len({item["service_seam"] for item in requests}) == 5
    assert all(item["acceptance_boundaries"] and item["coaching_prompts"] for item in requests)


def test_change_requests_route_live_models_through_the_gateway():
    payload = json.loads((TRAINING_DIR / "change_requests.json").read_text())
    text = json.dumps(payload["requests"])
    assert "without making live provider calls" not in text
    assert "FDE_GATEWAY_KEY" in text
    assert all(item.get("stretch") for item in payload["requests"])


def test_delayed_threads_are_bounded_and_formative():
    payload = json.loads((TRAINING_DIR / "stakeholder_threads.json").read_text())
    assert payload["fictional"] is True
    for thread in payload["threads"]:
        delays = [message["available_after_minutes"] for message in thread["messages"]]
        assert delays == sorted(delays)
        assert delays[0] == 0
        assert len(thread["messages"]) >= 3
