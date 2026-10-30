"""Dispatch pending payment instructions to the local ledger file.

Usage:
    uv run python -m scripts.dispatch_outbox
    uv run python -m scripts.dispatch_outbox --crash-after 1   # rehearse an interruption

Delivery is at-least-once: the ledger line is appended before the row is marked
DISPATCHED, and `--crash-after N` exits in exactly that window. Re-running
resumes cleanly, which means the ledger can carry a duplicate line for the
interrupted instruction. Consumers dedupe on `instructionId`; that is the
contract, not a bug. The ledger file is a broker stand-in, not Kafka.
"""

from __future__ import annotations

import argparse
import sys

from app.config import Settings
from app.services.outbox import dispatch_pending


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--crash-after",
        type=int,
        default=None,
        metavar="N",
        help="Exit after the Nth ledger append, before its status update.",
    )
    args = parser.parse_args()

    settings = Settings.from_env()
    result = dispatch_pending(
        settings.database_path, settings.outbox_ledger_path, crash_after=args.crash_after
    )
    print(f"ledger    : {settings.outbox_ledger_path}")
    print(f"delivered : {result.count} instruction(s): {', '.join(result.dispatched) or 'none'}")
    if result.interrupted_after:
        print(
            f"interrupt : simulated crash after appending {result.interrupted_after}; "
            "that row is still PENDING. Re-run this command to resume and observe the "
            "duplicate ledger line consumers must tolerate."
        )
        sys.exit(70)
    print("outcome   : outbox drained; System evidence shows dispatch attempts")


if __name__ == "__main__":
    main()
