from __future__ import annotations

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


def test_handoff_is_file_only_and_domain_light():
    text = (ROOT / "docs/handoff.md").read_text()
    assert "does not need a running Loss Desk service" in text
    assert "must not write into this repository" in text
    assert "engineering-evidence/v1" in text
