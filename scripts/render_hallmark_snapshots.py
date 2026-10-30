from __future__ import annotations

import argparse
import os
from pathlib import Path

from fastapi.testclient import TestClient


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render composed local pages for static Hallmark validation."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(".ua/tmp/hallmark-snapshots"),
        help="Directory for generated HTML snapshots.",
    )
    parser.add_argument(
        "--database",
        type=Path,
        default=Path(".ua/tmp/hallmark.db"),
        help="Disposable SQLite path used while rendering.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    args.database.parent.mkdir(parents=True, exist_ok=True)
    args.database.unlink(missing_ok=True)
    os.environ["LOSS_DESK_DB"] = str(args.database.resolve())

    from app.main import create_app

    css = "\n".join(
        [
            Path("app/static/css/tokens.css").read_text(),
            Path("app/static/css/app.css").read_text(),
        ]
    )
    app = create_app()
    pages = [
        ("welcome", "/welcome", None),
        ("dashboard", "/", "service_rep"),
        ("policies", "/policies", "service_rep"),
        ("policy", "/policies/JVM-HO-20481", "service_rep"),
        ("claims", "/claims", "adjuster"),
        ("claim", "/claims/JVM-CL-260014", "adjuster"),
        ("claim-legacy", "/claims/JVM-CL-250902", "adjuster"),
        ("claim-new", "/claims/new?policy_number=JVM-HO-20481", "service_rep"),
        ("change-desk", "/change-desk", "technical_lead"),
        ("system", "/system", "technical_lead"),
    ]

    with TestClient(app) as client:
        actors = {actor.role.value: actor.id for actor in app.state.repositories.list_actors()}
        for name, path, role in pages:
            if role:
                client.cookies.set("loss_desk_actor", actors[role])
            else:
                client.cookies.delete("loss_desk_actor")
            response = client.get(path)
            response.raise_for_status()
            html = response.text.replace("</head>", f"<style>{css}</style></head>")
            (args.output / f"{name}.html").write_text(html)

    print(f"Rendered {len(pages)} composed pages to {args.output}")


if __name__ == "__main__":
    main()
