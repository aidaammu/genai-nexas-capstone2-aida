"""Structured per-session execution tracing saved under traces/<session_id>.json."""

from __future__ import annotations

import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

TRACES_DIR = Path(__file__).resolve().parents[1] / "traces"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _safe_filename(session_id: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", session_id).strip("._") or "session"
    return f"{cleaned}.json"


class SessionTracer:
    """Persists full multi-turn conversation traces (messages, tool calls, safety checks, latency)."""

    def __init__(self, session_id: str, model: str, log_mode: str, planning: bool) -> None:
        self.session_id = session_id
        self.path = TRACES_DIR / _safe_filename(session_id)
        self.data: dict[str, Any] = {
            "session_id": session_id,
            "started_at": _utc_now(),
            "model": model,
            "log_mode": log_mode,
            "planning": planning,
            "turns": [],
        }
        self._current_turn: dict[str, Any] | None = None
        self._turn_t0: float = 0.0

    def start_turn(self, user: str, message: str) -> None:
        self._turn_t0 = time.perf_counter()
        self._current_turn = {
            "turn": len(self.data["turns"]) + 1,
            "user": user,
            "message": message,
            "started_at": _utc_now(),
            "tool_calls": [],
            "reply": "",
            "duration_ms": 0.0,
        }
        self.data["turns"].append(self._current_turn)
        self.save()

    def record_tool_call(
        self,
        *,
        step: int,
        name: str,
        arguments: dict[str, Any],
        annotations: dict[str, Any],
        blocked_by_safety: bool,
        safety_reason: str | None,
        is_error: bool,
        duration_ms: float,
        result: str,
    ) -> None:
        if self._current_turn is None:
            return
        self._current_turn["tool_calls"].append(
            {
                "step": step,
                "name": name,
                "arguments": arguments,
                "annotations": annotations,
                "blocked_by_safety": blocked_by_safety,
                "safety_reason": safety_reason,
                "is_error": is_error,
                "duration_ms": round(duration_ms, 2),
                "result": result,
            }
        )
        self.save()

    def finish_turn(self, reply: str, steps_used: int) -> None:
        if self._current_turn is None:
            return
        self._current_turn["reply"] = reply
        self._current_turn["steps_used"] = steps_used
        self._current_turn["duration_ms"] = round((time.perf_counter() - self._turn_t0) * 1000, 2)
        self.save()

    def save(self) -> None:
        TRACES_DIR.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.data, indent=2, ensure_ascii=False), encoding="utf-8")
