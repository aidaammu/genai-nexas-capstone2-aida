import json
import time
from pathlib import Path
from typing import Any

TRACES_DIR = Path(__file__).resolve().parents[1] / "traces"


def log_trace(
    session_id: str,
    event_type: str,
    data: dict[str, Any],
) -> None:
    TRACES_DIR.mkdir(parents=True, exist_ok=True)
    trace_file = TRACES_DIR / f"{session_id}.jsonl"
    record = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "session_id": session_id,
        "type": event_type,
        **data,
    }
    with trace_file.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")