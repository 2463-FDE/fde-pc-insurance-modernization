from __future__ import annotations

import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent


def test_engineering_evidence_example_validates_and_contains_no_records():
    schema = json.loads((ROOT / "handoff/engineering-evidence-v1.schema.json").read_text())
    example_path = ROOT / "handoff/example-engineering-evidence.json"
    example = json.loads(example_path.read_text())
    Draft202012Validator(schema).validate(example)
    serialized = example_path.read_text()
    forbidden = ["JVM-CL-", "JVM-HO-", "policyholder", "loss_desk_actor", "evidence text"]
    assert all(term not in serialized for term in forbidden)


def test_payments_projection_matches_consumer_shape_and_source_evidence():
    projection_path = ROOT / "handoff/payments-insurance-evidence.json"
    projection = json.loads(projection_path.read_text())
    assert set(projection) == {
        "contractVersion",
        "sourceProject",
        "exportedAt",
        "syntheticOnly",
        "compatibilityStatus",
        "decisions",
        "evaluationBaselines",
        "graphPatterns",
        "evidenceFiles",
    }
    assert projection["contractVersion"] == "1.0"
    assert projection["sourceProject"] == "fde-pc-insurance-modernization"
    assert projection["syntheticOnly"] is True
    assert projection["compatibilityStatus"] == "example-only-not-tested"
    decision_keys = {"id", "title", "status", "summary"}
    assert all(decision_keys == set(item) for item in projection["decisions"])
    assert "JVM-" not in projection_path.read_text()

    for evidence in projection["evidenceFiles"]:
        source = ROOT / evidence["path"]
        assert source.is_file()
        assert hashlib.sha256(source.read_bytes()).hexdigest() == evidence["sha256"]


def test_handoff_is_file_only_and_domain_light():
    text = (ROOT / "docs/handoff.md").read_text()
    assert "does not need a running Loss Desk service" in text
    assert "must not write into this repository" in text
    assert "engineering-evidence/v1" in text
