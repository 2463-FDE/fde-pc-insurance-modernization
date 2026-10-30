"""Versioned legacy bridge endpoints. The v1 wire shape is pinned by contract tests."""

from __future__ import annotations

import hmac
import json

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from app.legacy.fnol_v1 import MSG_VERSION

router = APIRouter(prefix="/api/v1")


@router.post("/fnol")
async def submit_fnol(request: Request) -> JSONResponse:
    supplied_key = request.headers.get("X-Bridge-Key", "")
    expected_key = request.app.state.settings.bridge_key
    if not hmac.compare_digest(supplied_key.encode(), expected_key.encode()):
        return JSONResponse(
            {
                "status": "REJECTED",
                "errCd": "BADKEY",
                "errMsg": "Missing or invalid X-Bridge-Key header.",
                "msgVersion": MSG_VERSION,
            },
            status_code=401,
        )
    try:
        payload = json.loads(await request.body())
        if not isinstance(payload, dict):
            raise ValueError("Payload must be a JSON object.")
    except (json.JSONDecodeError, ValueError, UnicodeDecodeError):
        return JSONResponse(
            {
                "status": "REJECTED",
                "errCd": "BADJSON",
                "errMsg": "Request body must be a JSON object.",
                "msgVersion": MSG_VERSION,
            },
            status_code=400,
        )
    status_code, body = request.app.state.fnol_bridge.submit(payload)
    return JSONResponse(body, status_code=status_code)
