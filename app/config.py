from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True, slots=True)
class Settings:
    database_path: Path = PROJECT_ROOT / ".local" / "loss-desk.db"
    session_secret: str = "local-synthetic-session-secret"  # noqa: S105
    environment_name: str = "synthetic-local"
    seed_on_start: bool = True

    @classmethod
    def from_env(cls) -> Settings:
        database_path = Path(
            os.getenv("LOSS_DESK_DB", str(PROJECT_ROOT / ".local" / "loss-desk.db"))
        )
        return cls(
            database_path=database_path,
            session_secret=os.getenv("LOSS_DESK_SESSION_SECRET", "local-synthetic-session-secret"),
            environment_name=os.getenv("LOSS_DESK_ENV", "synthetic-local"),
            seed_on_start=os.getenv("LOSS_DESK_SEED", "1") != "0",
        )


TEMPLATES_DIR = PROJECT_ROOT / "app" / "templates"
STATIC_DIR = PROJECT_ROOT / "app" / "static"
TRAINING_DIR = PROJECT_ROOT / "training"
