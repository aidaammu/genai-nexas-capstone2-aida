"""Interactive terminal chat with the Veldra Incident Response Agent.

Usage:
    python chat.py --user E1071
"""

from __future__ import annotations

import argparse
import uuid

from agent.core import respond
from agent.trace import TRACES_DIR


def main() -> None:
    parser = argparse.ArgumentParser(description="Interactive Veldra Incident Response chat")
    parser.add_argument("--user", required=True, help="Employee ID (e.g., E1071)")
    parser.add_argument("--session", default=None, help="Optional session ID")
    args = parser.parse_args()

    session_id = args.session or f"chat-{uuid.uuid4().hex[:8]}"
    print(f"Veldra Agent ready (user={args.user}, session={session_id}). Type 'exit' to quit.\n")

    while True:
        try:
            text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not text:
            continue
        if text.lower() in {"exit", "quit"}:
            break
        try:
            reply = respond(session_id, args.user, text)
        except Exception as exc:
            print(f"\nError: {exc}\n")
            continue
        print(f"\nAgent: {reply}\n")

    trace_path = TRACES_DIR / f"{session_id}.json"
    if trace_path.exists():
        print(f"Trace saved to: {trace_path}")


if __name__ == "__main__":
    main()
