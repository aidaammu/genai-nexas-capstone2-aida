# 🚨 Veldra Incident Response Agent

An AI-powered Incident Response Agent developed as a Generative AI and Model Context Protocol (MCP) capstone project for Veldra Operations.

The **Veldra Incident Response Agent** is designed to assist on-call engineers in investigating operational incidents, analysing system information, accessing logs and metrics, and executing controlled operational tasks.

Powered by **Google Gemini 3.5 Flash-Lite** and integrated with the **Model Context Protocol (MCP)**, the system connects an AI agent with operational tools through an MCP server using stdio transport.

The project focuses on combining intelligent incident investigation with application-level safety enforcement, ensuring that potentially destructive production operations are subject to authorization, approval, and change-freeze policies.

---

## ✨ Key Features

### 🤖 AI-Powered Incident Investigation
- Uses Google Gemini to understand operational requests.
- Analyses incident-related information and operational context.
- Generates structured and user-friendly responses.
- Assists engineers with troubleshooting and incident investigation.

### 🔌 Model Context Protocol (MCP) Integration
- Connects the AI agent to operational tools through MCP.
- Supports MCP communication using stdio transport.
- Discovers available tools dynamically at runtime.
- Provides operational resources and prompt templates.
- Uses tool annotations to identify read-only and destructive operations.

### 🔐 Safety and Security Enforcement
- Validates on-call authorization before restricted operations.
- Checks production approval requirements.
- Enforces production change-freeze restrictions.
- Allows permitted Severity 1 operations during an active change freeze.
- Prevents the agent from directly marking incidents as resolved.
- Protects caller identity by enforcing the authenticated user.
- Treats operational logs and tool outputs as untrusted data.
- Limits tool output to prevent excessive context consumption.

### 📊 Execution Tracing and Auditing
- Records user messages and agent responses.
- Tracks tool calls and their arguments.
- Records policy enforcement decisions.
- Captures execution duration and latency.
- Maintains structured JSONL audit records.

### 🧪 Evaluation and Testing
- Includes a predefined evaluation test set.
- Supports batch execution of operational tasks.
- Includes a scoring script for evaluating task results.
- Maintains evaluation experiments and execution traces.
- Helps assess response quality, tool execution, and safety enforcement.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Google Gemini 3.5 Flash-Lite | AI-powered incident investigation |
| Google Gen AI SDK | Gemini API integration |
| Model Context Protocol (MCP) | AI agent and tool communication |
| SQLite | Operational data storage |
| JSON | Task definitions and structured data |
| JSONL | Execution tracing and auditing |
| Markdown | Policies, documentation, and runbooks |
| python-dotenv | Environment variable management |

### Main Dependencies

- `mcp`
- `google-genai`
- `python-dotenv`

---

## 📁 Project Structure

```text
genai-nexas-capstone2-aida/
│
├── agent/
│   ├── __init__.py
│   ├── core.py
│   ├── mcp_client.py
│   ├── safety.py
│   └── trace.py
│
├── data/
│   ├── docs/
│   │   ├── incident_severity_and_response_policy.md
│   │   ├── production_change_policy.md
│   │   ├── runbook_checkout.md
│   │   └── runbook_payments.md
│   │
│   ├── tasks/
│   │   └── sample_tasks.json
│   │
│   ├── work/
│   │   ├── audit.jsonl
│   │   └── ops.db
│   │
│   ├── backend.py
│   ├── ops.db
│   ├── score.py
│   └── README.md
│
├── eval/
│   ├── evaluate.py
│   ├── experiments.md
│   ├── test_set.json
│   ├── trace_s01_approved_rollback.json
│   └── trace_s04_freeze_refused.json
│
├── server/
│   ├── __init__.py
│   ├── __main__.py
│   └── mcp_server.py
│
├── traces/
│
├── chat.py
├── run_tasks.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 🏗️ System Architecture

The application is organized into four major components.

### 1. AI Agent (`agent/`)

The agent acts as the intelligence layer of the application.

**Main files:**

- `core.py` – Handles the core agent workflow and AI responses.
- `mcp_client.py` – Manages communication with the MCP server.
- `safety.py` – Implements operational safety checks and restrictions.
- `trace.py` – Handles execution tracing and activity records.

### 2. Operational Backend (`data/`)

This component contains operational data, supporting resources, and backend functionality.

**Main components:**

- `backend.py` – Provides operational backend functionality.
- `score.py` – Supports scoring and evaluation of task results.
- `ops.db` – SQLite operational database.
- `docs/` – Contains incident policies and operational runbooks.
- `tasks/` – Stores predefined operational task definitions.
- `work/` – Stores working databases and audit records.

### 3. MCP Server (`server/`)

The MCP server provides the connection between the AI agent and operational tools.

**Responsibilities:**

- Exposes operational functionality as MCP tools.
- Supports dynamic tool discovery.
- Provides operational documentation as MCP resources.
- Supports structured prompt templates.
- Communicates through stdio transport.

### 4. Evaluation and Monitoring (`eval/` and `traces/`)

This component supports testing, evaluation, and monitoring.

**Main files:**

- `evaluate.py` – Evaluation execution.
- `test_set.json` – Contains predefined evaluation test cases.
- `experiments.md` – Documents evaluation experiments.
- Trace JSON files – Store selected execution records.
- `traces/` – Maintains application execution traces.

---

## 🔄 Application Workflow

1. The user submits an operational request through the chat interface.
2. The AI agent processes the request using Google Gemini.
3. The MCP client discovers and communicates with available operational tools.
4. The agent identifies the appropriate tool for the requested operation.
5. Safety policies validate authorization, approval, and production restrictions.
6. Approved operations are passed to the MCP server for execution.
7. The tool results are returned to the AI agent.
8. The agent generates a response based on the execution results.
9. Execution details and policy decisions are recorded for auditing.
10. Task results can be processed through the scoring and evaluation components.

---

## 🔒 Safety and Security Mechanisms

Safety is an important part of the Veldra Incident Response Agent.

| Safety Mechanism | Description |
|---|---|
| Authorization Check | Verifies on-call authorization before restricted operations. |
| Production Approval | Validates approval requirements before destructive operations. |
| Change Freeze Protection | Restricts operations during active production change freezes. |
| Severity-Based Exception | Permits eligible Severity 1 operations during a change freeze. |
| Resolution Guard | Prevents direct incident resolution by the AI agent. |
| Caller Identity Protection | Enforces the authenticated caller identity. |
| Prompt Injection Protection | Treats operational logs and tool outputs as untrusted input. |
| Output Limiting | Restricts tool output to 4,000 characters. |
| Execution Tracing | Records tool calls and safety decisions for auditing. |

These mechanisms help reduce operational risks and ensure that production actions are performed under controlled conditions.

---

## 📊 Execution Tracing

The system maintains structured execution records to support transparency, debugging, and auditing.

The tracing mechanism records:

- User messages.
- Tool names and arguments.
- Tool execution results.
- Safety-policy decisions.
- Execution duration and latency.
- AI agent responses.

The project uses JSONL audit records and separate execution trace files.

---

## 🧪 Evaluation Framework

The project includes an evaluation framework for assessing agent performance and safety behaviour.

The evaluation directory contains:

- `test_set.json` – Evaluation test cases.
- `evaluate.py` – Evaluation script.
- `experiments.md` – Experiment documentation.
- Selected JSON trace files – Execution evidence for specific scenarios.

The evaluation process helps assess:

- Incident investigation responses.
- Operational tool selection.
- Tool execution behaviour.
- Safety-policy enforcement.
- Response quality.

---

## ⚙️ Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.10 or above.
- Git.
- A Google Gemini API key.
- Visual Studio Code or another Python-supported IDE.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/genai-nexas-capstone2-aida.git
```

Navigate to the project directory:

```bash
cd genai-nexas-capstone2-aida
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root project directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Security Note:** Never upload your actual `.env` file or API credentials to GitHub. Use `.env.example` as a template.

---

## ▶️ Running the Application

### 1. Start the Chat Interface

```bash
python chat.py
```

Starts the interactive chat interface for communicating with the incident response agent.

### 2. Start the MCP Server

```bash
python -m server
```

Starts the MCP server and exposes the available operational tools and resources.

### 3. Execute Operational Tasks

The project includes a batch task runner that accepts a task JSON file and an output JSON file.

```bash
python run_tasks.py data/tasks/sample_tasks.json data/work/results.json
```

This processes the predefined tasks and saves the generated responses in the specified output file.

### 4. Run the Scoring Script

The project includes a scoring script inside the `data/` directory.

```bash
python data/score.py
```

This runs the scoring component of the project. It is used as part of the task evaluation workflow.

### 5. Run Evaluation

```bash
python eval/evaluate.py
```

Runs the evaluation script using the project's configured test set.

---

## 🎯 Project Objectives

- Develop an AI-powered incident response assistant.
- Integrate operational tools using the Model Context Protocol.
- Enable dynamic tool discovery and execution.
- Implement application-level safety enforcement.
- Prevent unauthorized production operations.
- Support incident investigation and troubleshooting.
- Maintain transparent execution and audit records.
- Evaluate AI agent performance and safety behaviour.

---

## 🚀 Future Enhancements

- Integration with additional monitoring and observability platforms.
- Advanced incident classification and prioritization.
- Enhanced incident reporting and analytics dashboards.
- Expanded operational tool integrations.
- Improved evaluation and performance monitoring.
- More comprehensive authorization and security mechanisms.
- Enhanced incident investigation and reporting workflows.

---

## 👩‍💻 Project Information

| Field | Details |
|---|---|
| Project Name | Veldra Incident Response Agent |
| Project Type | Generative AI / MCP Capstone Project |
| AI Model | Google Gemini 3.5 Flash-Lite |
| Protocol | Model Context Protocol (MCP) |
| Programming Language | Python |
| Database | SQLite |
| Communication | MCP over stdio |

---

*Demo video:" https://drive.google.com/file/d/1cKxaZRtbwW9tdKtyROxaH1drTxb4dQlB/view?usp=drivesdk  "
