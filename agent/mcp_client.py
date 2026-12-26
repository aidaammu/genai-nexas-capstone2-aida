"""Stdio MCP client wrapper that launches `python -m server` and forwards env vars."""

from __future__ import annotations

import os
import sys
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, AsyncIterator

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from agent.safety import ToolInfo

REPO_ROOT = Path(__file__).resolve().parents[1]

# Environment variables forwarded explicitly to the MCP server subprocess.
# (The MCP stdio client strips most env vars unless passed explicitly.)
_FORWARD_ENV_KEYS = (
    "PATH",
    "PATHEXT",
    "SYSTEMROOT",
    "WINDIR",
    "TEMP",
    "TMP",
    "HOME",
    "USERPROFILE",
    "APPDATA",
    "LOCALAPPDATA",
    "VELDRA_DB",
    "VELDRA_AUDIT_LOG",
    "VELDRA_NOW",
    "PYTHONIOENCODING",
    "PYTHONPATH",
    "VIRTUAL_ENV",
)


def _server_env() -> dict[str, str]:
    env: dict[str, str] = {}
    for key in _FORWARD_ENV_KEYS:
        val = os.environ.get(key)
        if val is not None:
            env[key] = val
    env["PYTHONIOENCODING"] = "utf-8"
    return env


class VeldraMCPConnection:
    """Active MCP ClientSession with cached tool metadata and policy resources."""

    def __init__(self, session: ClientSession) -> None:
        self.session = session
        self.tools: dict[str, ToolInfo] = {}
        self.resources: dict[str, str] = {}

    async def initialize_catalog(self) -> None:
        """Discover tools (with schemas & annotations) and load policy/runbook resources."""
        tools_res = await self.session.list_tools()
        self.tools = {}
        for t in tools_res.tools:
            ann_dict: dict[str, Any] = {}
            if t.annotations is not None:
                ann_dict = t.annotations.model_dump(exclude_none=True)
            self.tools[t.name] = ToolInfo(
                name=t.name,
                description=t.description or "",
                input_schema=t.input_schema or {"type": "object", "properties": {}},
                annotations=ann_dict,
            )

        res_list = await self.session.list_resources()
        self.resources = {}
        for r in res_list.resources:
            uri = str(r.uri)
            try:
                content = await self.session.read_resource(uri)
                texts = [getattr(c, "text", "") for c in content.contents if getattr(c, "text", None)]
                if texts:
                    self.resources[uri] = "\n".join(texts)
            except Exception:
                # Non-fatal; resource simply won't be preloaded.
                continue

    async def call_tool(self, name: str, arguments: dict[str, Any]) -> tuple[str, bool]:
        """Execute an MCP tool and return (text_output, is_error)."""
        result = await self.session.call_tool(name, arguments=arguments)
        is_error = bool(getattr(result, "is_error", False))
        chunks: list[str] = []
        for item in getattr(result, "content", []) or []:
            text = getattr(item, "text", None)
            if text is not None:
                chunks.append(text)
            else:
                chunks.append(str(item))
        if not chunks and getattr(result, "structured_content", None) is not None:
            chunks.append(str(result.structured_content))
        return "\n".join(chunks), is_error


@asynccontextmanager
async def open_mcp_connection(
    python_executable: str | None = None,
    cwd: Path | None = None,
) -> AsyncIterator[VeldraMCPConnection]:
    """Spawn `python -m server` over stdio and yield an initialized VeldraMCPConnection."""
    params = StdioServerParameters(
        command=python_executable or sys.executable,
        args=["-m", "server"],
        env=_server_env(),
        cwd=str(cwd or REPO_ROOT),
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            conn = VeldraMCPConnection(session)
            await conn.initialize_catalog()
            yield conn
