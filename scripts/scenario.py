from __future__ import annotations

import argparse
import json

from app.config import TRAINING_DIR


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Read deterministic synthetic stakeholder replies."
    )
    parser.add_argument("request_id")
    parser.add_argument("--elapsed-minutes", type=int, default=0)
    args = parser.parse_args()

    payload = json.loads((TRAINING_DIR / "stakeholder_threads.json").read_text())
    thread = next(
        (item for item in payload["threads"] if item["request_id"] == args.request_id), None
    )
    if thread is None:
        raise SystemExit(f"Unknown request: {args.request_id}")

    available = [
        item
        for item in thread["messages"]
        if item["available_after_minutes"] <= args.elapsed_minutes
    ]
    print(f"{thread['request_id']} | {thread['channel']} | synthetic")
    for item in available:
        print(f"[{item['available_after_minutes']:>3} min] {item['from_role']}: {item['text']}")
    hidden = len(thread["messages"]) - len(available)
    if hidden:
        print(f"{hidden} simulated reply/replies are not available yet.")


if __name__ == "__main__":
    main()
