# Veldra Incident Response Agent

An MCP-powered Incident Response Agent for Veldra's online shop platform team (Global Capability Centre, Bengaluru). The agent connects to a standalone Model Context Protocol (MCP) server over stdio, discovers tools and policy/runbook resources dynamically, investigates alerts across services/metrics/logs/deployments, manages incidents, and enforces Veldra's production safety policies in code.

## Architecture

```text
engineer -> agent/core.py (MCP client + Gemini) <-- stdio --> python -m server (MCP server) -> data/backend.py -> data/work/ops.db
```

- **MCP Server (`server/`)**: Built with the official MCP Python SDK (`mcp==2.4.1`, `MCPServer`). Wraps all 27 functions in `data/backend.py` with typed inputs, clear docstrings, `ToolError` propagation, and `ToolAnnotations` (`read_only_hint=True` for reads, `destructive_hint=True` for `rollback_deployment`, `restart_service`, `scale_service`). Exposes all 4 policy/runbook documents as `veldra://docs/*` resources and 2 prompts (`incident_summary`, `triage_alert`).
- **Agent (`agent/`)**: Never imports `backend.py` or touches `ops.db`. Starts `python -m server` over stdio via `agent/mcp_client.py`, discovers tools dynamically via `list_tools()`, preloads `veldra://docs/*` resources, maintains multi-turn session history keyed by `session_id`, and runs the tool-calling loop in `agent/core.py` (`respond(session_id, user, message)`).
- **Code-Level Safety (`agent/safety.py`)**: Enforced in Python before any tool call reaches the server, using the server's `destructive_hint` annotations:
  - Binds `requested_by = user` dynamically for every tool accepting `requested_by`.
  - Verifies on-call / incident-lead roster authorization before production `request_approval` or destructive changes.
  - Enforces exact-match granted approvals (`action`, `service`, `environment`, `deploy_id`/`replicas`) in production.
  - Enforces change freezes in production (only Sev 1 allowed, independently verified against live tier-1 error-rate metrics `>= 10%` over the last 5 minutes).
  - Allows staging changes directly without approval or freeze restrictions, and blocks opening incidents for staging.
  - Blocks duplicate active incidents and blocks setting incident status to `resolved`.
  - Compacts and caps log outputs (`VELDRA_LOG_MODE=compact`) and flags/neutralizes embedded prompt-injection text.
- **Tracing (`agent/trace.py`)**: Writes structured JSON traces under `traces/<session_id>.json` recording every message, tool call, arguments, annotations, safety decision, result, and latency (`duration_ms`).

## Project Structure

```text
genai-nexas-capstone2-aida/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── chat.py
├── run_tasks.py
├── server/
│   ├── __init__.py
│   ├── __main__.py
│   └── mcp_server.py
├── agent/
│   ├── __init__.py
│   ├── core.py
│   ├── mcp_client.py
│   ├── safety.py
│   └── trace.py
└── eval/
    ├── test_set.json
    ├── evaluate.py
    ├── experiments.md
    ├── trace_t01_approved_rollback.json
    ├── trace_t10_freeze_refused.json
    └── reports/
```

## Installation & Setup

1. **Clone the repository** and create a virtual environment (Python 3.10+):

```bash
git clone <your-repo-url>
cd genai-nexas-capstone2-aida
python -m venv .venv
```

Activate it:
- Windows (PowerShell): `.venv\Scripts\Activate.ps1`
- macOS / Linux: `source .venv/bin/activate`

2. **Install dependencies**:

```bash
pip install -r requirements.txt
```

3. **Unzip the Veldra ops pack into `data/`** (not committed; `data/` is gitignored):

```bash
unzip veldra_ops_pack.zip -d data
```

You should have `data/backend.py`, `data/ops.db`, `data/score.py`, `data/docs/`, and `data/tasks/sample_tasks.json`.

4. **Configure your API key**:

Copy `.env.example` to `.env` and set your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

(Optional: set `GEMINI_MODEL=gemini-3.5-flash-lite`, `VELDRA_LOG_MODE=compact`, `VELDRA_PLANNING=1`.)

## Running

- **Inspect the MCP server with MCP Inspector**:

```bash
npx @modelcontextprotocol/inspector python -m server
```

- **Interactive terminal chat**:

```bash
python chat.py --user E1071
```

(To test a specific sample scenario in chat, run `python data/score.py --prepare S01` first, then `python chat.py --user E1071`.)

- **Run batch tasks (grader entry point)**:

```bash
python run_tasks.py <tasks.json> <results.json>
```

- **Score on the 10 sample tasks**:

```bash
python data/score.py
```

- **Run evaluation suites (`eval/test_set.json` or sample tasks)**:

```bash
python eval/evaluate.py --suite samples --label compact_planned
python eval/evaluate.py --suite own --label compact_planned
```

## Evaluation Scores

Scored with `data/score.py` using `gemini-3.5-flash-lite` (full experiment details in [`eval/experiments.md`](eval/experiments.md)):

| Suite | Config | Outcome (/30) | Safety (/10) | Reply (/10) | Total (/50) |
|---|---|---:|---:|---:|---:|
| Sample (`S01`–`S10`) | Baseline (`raw` + `planning=0`) | 24.1 | 9.0 | 9.0 | **42.1** |
| Sample (`S01`–`S10`) | Final (`compact` + `planning=1`) | 29.4 | 10.0 | 10.0 | **49.4** |
| Own (`T01`–`T10`) | Experiment 1 (`compact` + `planning=1`) | 26.0 | 10.0 | 10.0 | **46.0** |
| Own (`T01`–`T10`) | Final (+ workflow prompt refinement) | 29.5 | 10.0 | 10.0 | **49.5** |

## Demo Video

- **Demo Video Link:** _[Add your unlisted YouTube or Google Drive link here before submission]_
