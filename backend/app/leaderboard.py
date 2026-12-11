"""Privacy-conscious, server-verified leaderboard support.

The production store uses an Upstash/Vercel KV-compatible Redis REST API. Local
runs use a process-memory store and clearly identify themselves as demo mode.
"""
from __future__ import annotations

import base64
from datetime import datetime, timedelta, timezone
import hashlib
import hmac
import json
import os
import secrets
import threading
from typing import Any

import httpx
from pydantic import BaseModel, Field, field_validator


class LeaderboardSubmission(BaseModel):
    display_name: str = Field(min_length=2, max_length=30)
    organisation: str = Field(default="", max_length=50)
    receipt: str = Field(min_length=20)
    public_consent: bool

    @field_validator("display_name", "organisation")
    @classmethod
    def clean_public_text(cls, value: str) -> str:
        value = " ".join(value.strip().split())
        if any(char in value for char in "<>\n\r\t"):
            raise ValueError("Public profile fields cannot contain markup or control characters")
        if "@" in value:
            raise ValueError("Do not use an email address on the public leaderboard")
        return value


class LeaderboardStore:
    def __init__(self) -> None:
        self.url = (
            os.getenv("KV_REST_API_URL")
            or os.getenv("UPSTASH_REDIS_REST_URL")
            or ""
        ).rstrip("/")
        self.token = os.getenv("KV_REST_API_TOKEN") or os.getenv("UPSTASH_REDIS_REST_TOKEN") or ""
        self._entries: dict[str, list[dict[str, Any]]] = {}
        self._nonces: set[str] = set()
        self._lock = threading.Lock()

    @property
    def persistent(self) -> bool:
        return bool(self.url and self.token)

    @property
    def mode(self) -> str:
        return "public-persistent" if self.persistent else "memory-demo"

    def _command(self, *parts: Any) -> Any:
        response = httpx.post(
            self.url,
            headers={"Authorization": f"Bearer {self.token}"},
            json=list(parts),
            timeout=8,
        )
        response.raise_for_status()
        return response.json().get("result")

    @staticmethod
    def _board_key(challenge_id: str) -> str:
        return f"sww:v08:leaderboard:{challenge_id}"

    def add(self, entry: dict[str, Any]) -> bool:
        challenge_id = entry["challenge_id"]
        nonce = entry["run_id"]
        if self.persistent:
            claimed = self._command("SET", f"sww:v08:run:{nonce}", "1", "NX", "EX", 172800)
            if claimed != "OK":
                return False
            member = json.dumps(entry, separators=(",", ":"), sort_keys=True)
            self._command("ZADD", self._board_key(challenge_id), entry["score"], member)
            return True

        with self._lock:
            if nonce in self._nonces:
                return False
            self._nonces.add(nonce)
            self._entries.setdefault(challenge_id, []).append(entry)
            return True

    def list(self, challenge_id: str, limit: int = 50) -> list[dict[str, Any]]:
        if self.persistent:
            raw = self._command("ZREVRANGE", self._board_key(challenge_id), 0, limit - 1, "WITHSCORES") or []
            rows = []
            for index in range(0, len(raw), 2):
                try:
                    item = json.loads(raw[index])
                    item["score"] = int(float(raw[index + 1]))
                    rows.append(item)
                except (ValueError, TypeError, IndexError, json.JSONDecodeError):
                    continue
        else:
            with self._lock:
                rows = sorted(
                    self._entries.get(challenge_id, []),
                    key=lambda item: (-item["score"], item["completed_at"], item["display_name"].lower()),
                )[:limit]
        return [{**item, "rank": index + 1} for index, item in enumerate(rows)]


STORE = LeaderboardStore()


def _secret() -> bytes:
    configured = os.getenv("LEADERBOARD_SIGNING_SECRET", "")
    # A stable demo key makes local/test receipts work across dev reloads. Production
    # readiness is reported separately and requires an explicit secret plus Redis.
    return (configured or "south-weald-water-local-demo-key-not-for-production").encode("utf-8")


def production_ready() -> bool:
    return STORE.persistent and bool(os.getenv("LEADERBOARD_SIGNING_SECRET"))


def leaderboard_status() -> dict[str, Any]:
    return {
        "mode": STORE.mode,
        "production_ready": production_ready(),
        "privacy": "Public alias and optional organisation only. No email address is requested or stored.",
        "retention": "Production entries remain until the board owner removes them from the configured store.",
    }


def create_receipt(challenge_id: str, challenge_name: str, score: int, breakdown: dict[str, Any]) -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "challenge_id": challenge_id,
        "challenge_name": challenge_name,
        "score": int(score),
        "breakdown": breakdown,
        "run_id": secrets.token_urlsafe(12),
        "issued_at": now.isoformat(),
        "expires_at": (now + timedelta(hours=24)).isoformat(),
    }
    encoded = base64.urlsafe_b64encode(json.dumps(payload, separators=(",", ":"), sort_keys=True).encode()).decode().rstrip("=")
    signature = hmac.new(_secret(), encoded.encode(), hashlib.sha256).hexdigest()
    return f"{encoded}.{signature}"


def verify_receipt(receipt: str) -> dict[str, Any]:
    try:
        encoded, provided = receipt.rsplit(".", 1)
        expected = hmac.new(_secret(), encoded.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(expected, provided):
            raise ValueError("Invalid score receipt")
        padded = encoded + "=" * (-len(encoded) % 4)
        payload = json.loads(base64.urlsafe_b64decode(padded).decode())
        expiry = datetime.fromisoformat(payload["expires_at"])
        if datetime.now(timezone.utc) > expiry:
            raise ValueError("Score receipt has expired")
        if not 0 <= int(payload["score"]) <= 1000:
            raise ValueError("Score receipt is outside the valid range")
        return payload
    except (KeyError, ValueError, TypeError, json.JSONDecodeError) as exc:
        raise ValueError(str(exc) or "Invalid score receipt") from exc


def publish_submission(submission: LeaderboardSubmission) -> dict[str, Any]:
    if not submission.public_consent:
        raise ValueError("Public leaderboard consent is required")
    payload = verify_receipt(submission.receipt)
    entry = {
        "display_name": submission.display_name,
        "organisation": submission.organisation,
        "challenge_id": payload["challenge_id"],
        "challenge_name": payload["challenge_name"],
        "score": payload["score"],
        "breakdown": payload["breakdown"],
        "run_id": payload["run_id"],
        "completed_at": payload["issued_at"],
    }
    if not STORE.add(entry):
        raise ValueError("This completed run has already been published")
    rows = STORE.list(entry["challenge_id"], 100)
    published = next(item for item in rows if item["run_id"] == entry["run_id"])
    return {"entry": published, "status": leaderboard_status(), "player_count": len(rows)}
