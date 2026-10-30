from __future__ import annotations

from typing import Any

from fastapi import Request

from app.auth import csrf_token, current_actor
from app.domain import ROLE_PERMISSIONS


def page_context(request: Request, **values: Any) -> dict[str, Any]:
    actor = current_actor(request)
    permissions = ROLE_PERMISSIONS[actor.role] if actor else frozenset()
    return {
        "request": request,
        "current_actor": actor,
        "actors": request.app.state.repositories.list_actors(),
        "permissions": {permission.value for permission in permissions},
        "csrf_token": (
            csrf_token(request.app.state.settings.session_secret, actor.id) if actor else ""
        ),
        "environment_name": request.app.state.settings.environment_name,
        "notice": request.query_params.get("notice", ""),
        "error": request.query_params.get("error", ""),
        **values,
    }
