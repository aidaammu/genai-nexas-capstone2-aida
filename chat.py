import argparse
import uuid
from agent.core import respond


def main():
    parser = argparse.ArgumentParser(description="Interactive Veldra Incident Response chat")
    parser.add_argument("--user", required=True, help="Employee ID (e.g., emp_101)")
    parser.add_argument("--session", default=None, help="Optional session ID")
    args = parser.parse_args()

    session_id = args.session or f"chat-{uuid.uuid4().hex[:8]}"
    print(f"Veldra Agent ready (user={args.user}, session={session_id}). Type 'exit' to quit.\n")

    while True:
        try:
            text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not text or text.lower() in {"exit", "quit"}:
            break
        reply = respond(session_id, args.user, text)
        print(f"\nAgent: {reply}\n")


if __name__ == "__main__":
    main()