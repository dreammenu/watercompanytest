"""
South Weald Water v0.8
Persistent Public Leaderboard

Supports:
- Redis via REDIS_URL
- Upstash Redis REST API
- Signed score receipts
- One publication per completed run
- Public aliases and optional organisations
- Challenge-specific rankings
- Local demonstration mode

No email addresses or passwords are collected.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import secrets
import threading

from datetime import datetime, timedelta, timezone
from typing import Any

import httpx
from pydantic import BaseModel, Field, field_validator


# ============================================================
# PLAYER SUBMISSION
# ============================================================

class LeaderboardSubmission(BaseModel):

    display_name: str = Field(
        min_length=2,
        max_length=30
    )

    organisation: str = Field(
        default="",
        max_length=50
    )

    receipt: str = Field(min_length=20)

    public_consent: bool

    @field_validator("display_name", "organisation")
    @classmethod
    def clean_public_text(cls, value: str) -> str:

        value = " ".join(value.strip().split())

        if any(
            ord(char) < 32 or char in "<>"
            for char in value
        ):
            raise ValueError(
                "Public fields cannot contain "
                "markup or control characters"
            )

        if "@" in value:
            raise ValueError(
                "Email addresses are not permitted"
            )

        return value


# ============================================================
# LEADERBOARD STORAGE
# ============================================================

class LeaderboardStore:

    def __init__(self) -> None:

        self.redis_url = os.getenv(
            "REDIS_URL", ""
        )

        self.rest_url = (
            os.getenv("KV_REST_API_URL")
            or os.getenv("UPSTASH_REDIS_REST_URL")
            or ""
        ).rstrip("/")

        self.rest_token = (
            os.getenv("KV_REST_API_TOKEN")
            or os.getenv("UPSTASH_REDIS_REST_TOKEN")
            or ""
        )

        self.redis_client = None

        self._entries = {}
        self._nonces = set()
        self._lock = threading.Lock()

        if self.redis_url:

            import redis

            self.redis_client = redis.Redis.from_url(
                self.redis_url,
                decode_responses=True,
                socket_connect_timeout=5,
                socket_timeout=8
            )

    @property
    def persistent(self) -> bool:

        return bool(
            self.redis_client
            or (self.rest_url and self.rest_token)
        )

    @property
    def mode(self) -> str:

        if self.redis_client:
            return "public-persistent"

        if self.rest_url and self.rest_token:
            return "public-persistent"

        return "memory-demo"

    @staticmethod
    def _board_key(challenge_id: str) -> str:

        return (
            f"sww:v08:leaderboard:{challenge_id}"
        )

    @staticmethod
    def _run_key(run_id: str) -> str:

        return f"sww:v08:run:{run_id}"

    def _rest_command(self, *parts: Any) -> Any:

        response = httpx.post(
            self.rest_url,
            headers={
                "Authorization":
                    f"Bearer {self.rest_token}"
            },
            json=list(parts),
            timeout=8
        )

        response.raise_for_status()

        result = response.json()

        if result.get("error"):
            raise RuntimeError(
                "Redis REST command failed"
            )

        return result.get("result")

    def add(self, entry: dict[str, Any]) -> bool:

        challenge_id = entry["challenge_id"]
        run_id = entry["run_id"]

        board_key = self._board_key(challenge_id)
        run_key = self._run_key(run_id)

        member = json.dumps(
            entry,
            separators=(",", ":"),
            sort_keys=True
        )

        score = int(entry["score"])

        # Redis connection-string storage.
        # Atomically claim the run and publish the score.

        if self.redis_client:

            script = """
            if redis.call(
                'SET', KEYS[1], '1',
                'NX', 'EX', 172800
            ) then
                redis.call(
                    'ZADD', KEYS[2],
                    ARGV[1], ARGV[2]
                )
                return 1
            end
            return 0
            """

            result = self.redis_client.eval(
                script,
                2,
                run_key,
                board_key,
                score,
                member
            )

            return result == 1

        # REST API storage.
        # Preserve the existing Upstash-compatible path.

        if self.rest_url and self.rest_token:

            claimed = self._rest_command(
                "SET",
                run_key,
                "1",
                "NX",
                "EX",
                172800
            )

            if claimed != "OK":
                return False

            self._rest_command(
                "ZADD",
                board_key,
                score,
                member
            )

            return True

        # Local demonstration mode.

        with self._lock:

            if run_id in self._nonces:
                return False

            self._nonces.add(run_id)

            self._entries.setdefault(
                challenge_id, []
            ).append(entry)

            return True

    def list(
        self,
        challenge_id: str,
        limit: int = 50
    ) -> list[dict[str, Any]]:

        limit = max(1, min(int(limit), 100))

        board_key = self._board_key(challenge_id)

        if self.redis_client:

            raw = self.redis_client.zrevrange(
                board_key,
                0,
                limit - 1,
                withscores=True
            )

            rows = []

            for member, score in raw:

                try:
                    item = json.loads(member)
                    item["score"] = int(score)
                    rows.append(item)

                except (
                    ValueError,
                    TypeError,
                    json.JSONDecodeError
                ):
                    continue

        elif self.rest_url and self.rest_token:

            raw = self._rest_command(
                "ZREVRANGE",
                board_key,
                0,
                limit - 1,
                "WITHSCORES"
            ) or []

            rows = []

            for index in range(0, len(raw), 2):

                try:
                    item = json.loads(raw[index])
                    item["score"] = int(
                        float(raw[index + 1])
                    )
                    rows.append(item)

                except (
                    ValueError,
                    TypeError,
                    IndexError,
                    json.JSONDecodeError
                ):
                    continue

        else:

            with self._lock:

                rows = sorted(
                    self._entries.get(
                        challenge_id, []
                    ),
                    key=lambda item: (
                        -item["score"],
                        item["completed_at"],
                        item["display_name"].lower()
                    )
                )[:limit]

        return [
            {
                **item,
                "rank": index + 1
            }
            for index, item in enumerate(rows)
        ]


STORE = LeaderboardStore()


# ============================================================
# SCORE RECEIPT SIGNING
# ============================================================

def _secret() -> bytes:

    configured = os.getenv(
        "LEADERBOARD_SIGNING_SECRET", ""
    )

    if not configured:

        if STORE.persistent:
            raise RuntimeError(
                "LEADERBOARD_SIGNING_SECRET "
                "must be configured for "
                "persistent leaderboard storage"
            )

        configured = (
            "south-weald-water-local-demo-"
            "key-not-for-production"
        )

    return configured.encode("utf-8")


def production_ready() -> bool:

    return (
        STORE.persistent
        and bool(
            os.getenv("LEADERBOARD_SIGNING_SECRET")
        )
    )


def leaderboard_status() -> dict[str, Any]:

    return {
        "mode": STORE.mode,
        "production_ready": production_ready(),
        "privacy": (
            "Public alias and optional organisation "
            "only. No email address is requested."
        ),
        "retention": (
            "Persistent entries remain until "
            "removed by the board administrator."
        )
    }


# ============================================================
# CREATE SIGNED RECEIPT
# ============================================================

def create_receipt(
    challenge_id: str,
    challenge_name: str,
    score: int,
    breakdown: dict[str, Any]
) -> str:

    now = datetime.now(timezone.utc)

    payload = {
        "challenge_id": challenge_id,
        "challenge_name": challenge_name,
        "score": int(score),
        "breakdown": breakdown,
        "run_id": secrets.token_urlsafe(12),
        "issued_at": now.isoformat(),
        "expires_at": (
            now + timedelta(hours=24)
        ).isoformat()
    }

    encoded = base64.urlsafe_b64encode(
        json.dumps(
            payload,
            separators=(",", ":"),
            sort_keys=True
        ).encode()
    ).decode().rstrip("=")

    signature = hmac.new(
        _secret(),
        encoded.encode(),
        hashlib.sha256
    ).hexdigest()

    return f"{encoded}.{signature}"


# ============================================================
# VERIFY SIGNED RECEIPT
# ============================================================

def verify_receipt(
    receipt: str
) -> dict[str, Any]:

    try:

        encoded, provided = receipt.rsplit(
            ".", 1
        )

        expected = hmac.new(
            _secret(),
            encoded.encode(),
            hashlib.sha256
        ).hexdigest()

        if not hmac.compare_digest(
            expected, provided
        ):
            raise ValueError(
                "Invalid score receipt"
            )

        padded = (
            encoded
            + "=" * (-len(encoded) % 4)
        )

        payload = json.loads(
            base64.urlsafe_b64decode(
                padded
            ).decode()
        )

        expiry = datetime.fromisoformat(
            payload["expires_at"]
        )

        if datetime.now(timezone.utc) > expiry:
            raise ValueError(
                "Score receipt has expired"
            )

        if not 0 <= int(payload["score"]) <= 1000:
            raise ValueError(
                "Score outside valid range"
            )

        return payload

    except (
        KeyError,
        ValueError,
        TypeError,
        json.JSONDecodeError
    ) as error:

        raise ValueError(
            "Invalid or expired score receipt"
        ) from error


# ============================================================
# PUBLISH VERIFIED SCORE
# ============================================================

def publish_submission(
    submission: LeaderboardSubmission
) -> dict[str, Any]:

    if not submission.public_consent:
        raise ValueError(
            "Public leaderboard consent required"
        )

    payload = verify_receipt(
        submission.receipt
    )

    entry = {
        "display_name": submission.display_name,
        "organisation": submission.organisation,
        "challenge_id": payload["challenge_id"],
        "challenge_name": payload["challenge_name"],
        "score": payload["score"],
        "breakdown": payload["breakdown"],
        "run_id": payload["run_id"],
        "completed_at": payload["issued_at"]
    }

    if not STORE.add(entry):
        raise ValueError(
            "This completed run has already "
            "been published"
        )

    rows = STORE.list(
        entry["challenge_id"],
        100
    )

    published = next(
        (
            item for item in rows
            if item["run_id"] == entry["run_id"]
        ),
        {**entry, "rank": None}
    )

    return {
        "entry": published,
        "status": leaderboard_status(),
        "player_count": len(rows)
    }
