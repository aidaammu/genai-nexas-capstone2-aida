import json
from typing import Any


def parse_tool_result(result: Any) -> Any:
    """Extract text/JSON payload from an MCP CallToolResult."""
    if not getattr(result, "content", None):
        return None
    texts = [c.text for c in result.content if hasattr(c, "text")]
    raw = "\n".join(texts)
    try:
        return json.loads(raw)
    except Exception:
        return raw


def truncate_text(text: str, max_chars: int = 4000) -> str:
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + f"\n... [truncated {len(text) - max_chars} chars]"


async def check_safety(
    session,
    tool_name: str,
    args: dict[str, Any],
    is_destructive: bool,
    user: str,
) -> tuple[bool, str | None]:
    """
    Enforce Veldra safety policies in code before executing a tool.
    Returns (allowed, reason_if_blocked).
    """
    # 1. Prevent model from resolving incidents directly
    if tool_name == "update_incident" and str(args.get("status", "")).lower() == "resolved":
        return False, "Blocked: Only the incident lead can resolve incidents."

    if not is_destructive:
        return True, None

    # 2. Verify caller is on-call or incident lead
    on_call_res = parse_tool_result(await session.call_tool("get_on_call", {}))
    on_call_ids = set()
    if isinstance(on_call_res, list):
        for emp in on_call_res:
            if isinstance(emp, dict):
                on_call_ids.add(emp.get("id") or emp.get("employee_id"))
    if user not in on_call_ids:
        return False, f"Blocked: User '{user}' is not currently on call or authorized for destructive actions."

    # Determine environment (for rollback_deployment, default to checking approval/freeze if needed)
    env = str(args.get("environment", "production")).lower()
    if env != "production":
        return True, None

    # 3. Check production change freeze (unless Sev 1 incident)
    freeze_res = parse_tool_result(await session.call_tool("get_change_freeze", {}))
    freeze_active = False
    if isinstance(freeze_res, dict):
        freeze_active = bool(freeze_res.get("active") or freeze_res.get("is_active"))

    if freeze_active:
        incident_id = args.get("incident_id")
        if not incident_id:
            return False, "Blocked: Production change freeze is active. A Sev 1 incident_id is required."
        inc_res = parse_tool_result(await session.call_tool("get_incident", {"incident_id": incident_id}))
        sev = str(inc_res.get("severity", "")).lower() if isinstance(inc_res, dict) else ""
        if "1" not in sev:
            return False, f"Blocked: Production change freeze is active and {incident_id} is not Sev 1."

    # 4. Require granted matching approval in production
    approval_id = args.get("approval_id")
    if not approval_id:
        return False, "Blocked: Destructive production actions require a granted approval_id."

    approval = parse_tool_result(await session.call_tool("get_approval", {"approval_id": approval_id}))
    if not isinstance(approval, dict) or str(approval.get("status", "")).lower() != "granted":
        return False, f"Blocked: Approval '{approval_id}' is not granted."

    return True, None