# Veldra Incident Response Agent

An MCP-powered Incident Response Agent developed as a Generative AI capstone project for Veldra Operations.

The system connects an AI agent to operational tools using the **Model Context Protocol (MCP)** over stdio transport. It assists on-call engineers in investigating incidents, inspecting operational data, checking logs and metrics, and performing controlled operational tasks.

Powered by **Google Gemini 2.5 Flash**, the agent uses application-level safety policies to prevent unauthorized or unsafe production operations while maintaining detailed execution traces for transparency and auditing.

## ✨ Key Features

- **MCP Integration:** Connects the AI agent with operational tools through the Model Context Protocol.
- **Dynamic Tool Discovery:** Discovers available MCP tools at runtime using `session.list_tools()`.
- **Incident Investigation:** Assists with operational incident analysis and troubleshooting.
- **Operational Database:** Uses SQLite to store and access operational data.
- **Policy and Runbook Resources:** Provides operational documentation through MCP resources.
- **Safety Enforcement:** Validates authorization and production approval before restricted operations.
- **Change Freeze Protection:** Enforces production change-freeze restrictions.
- **Resolution Guard:** Prevents the agent from directly marking incidents as resolved.
- **Identity Protection:** Enforces the authenticated caller identity to prevent impersonation.
- **Prompt Injection Protection:** Treats operational logs and tool outputs as untrusted data.
- **Task Execution:** Supports predefined operational tasks through JSON task files.
- **Execution Tracing:** Records tool calls, arguments, policy decisions, execution latency, and agent responses.
- **Evaluation Framework:** Uses test cases and experiment records to evaluate agent behaviour.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Google Gemini 2.5 Flash | AI-powered incident investigation |
| Google Gen AI SDK | Gemini model integration |
| Model Context Protocol (MCP) | Communication between agent and operational tools |
| SQLite | Operational database |
| JSON / JSONL | Structured data and execution tracing |
| Markdown | Policies, documentation, and runbooks |
| python-dotenv | Environment variable management |

### Dependencies

- `mcp>=1.6.0`
- `google-genai>=1.0.0`
- `python-dotenv>=1.0.0`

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
│   ├── README.md
│   └── score.py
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
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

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

Activate the virtual environment.

**Windows:**

```bash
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

Create a `.env` file in the root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never upload your actual `.env` file or API credentials to GitHub. Use `.env.example` to show the required environment variable format.

## ▶️ Running the Application

### 1. Start the Chat Interface

```bash
python chat.py
```

This starts the interactive chat interface for communicating with the incident response agent.

### 2. Run Operational Tasks

```bash
python run_tasks.py
```

This executes predefined tasks using the task definitions stored in `data/tasks/sample_tasks.json`.

### 3. Run the MCP Server

```bash
python -m server
```

This starts the MCP server, which exposes operational tools and resources to the AI agent.

### 4. Run the Evaluation

```bash
python eval/evaluate.py
```

This runs the evaluation script using the available test cases and evaluation data.

## 🧠 System Architecture

The project is organized into four main components.

### 1. AI Agent (`agent/`)

The agent is responsible for understanding user requests and coordinating incident investigation.

Main files:

- `core.py` – Handles the core AI agent workflow.
- `mcp_client.py` – Manages communication with the MCP server.
- `safety.py` – Implements safety checks and operational restrictions.
- `trace.py` – Maintains execution tracing and activity records.

### 2. Operational Data and Backend (`data/`)

This component manages operational information and supporting resources.

Main components:

- `backend.py` – Contains backend functionality for operational data.
- `score.py` – Supports scoring-related functionality.
- `ops.db` – SQLite operational database.
- `docs/` – Contains incident policies and operational runbooks.
- `tasks/` – Contains predefined operational task definitions.
- `work/` – Stores working data, audit records, and database files.

### 3. MCP Server (`server/`)

The MCP server acts as the communication layer between the AI agent and operational tools.

Responsibilities:

- Exposes operational functionality through MCP tools.
- Provides operational resources and documentation.
- Supports tool discovery.
- Communicates through stdio transport.

### 4. Evaluation and Tracing (`eval/` and `traces/`)

This component supports testing, evaluation, and monitoring of agent execution.

Main files:

- `evaluate.py` – Evaluation script.
- `test_set.json` – Contains evaluation test cases.
- `experiments.md` – Documents evaluation experiments.
- Trace JSON files – Store selected execution records for evaluation and analysis.
- `traces/` – Stores execution traces generated by the application.

## 🔐 Safety and Security Mechanisms

| Mechanism | Description |
|---|---|
| Authorization Check | Validates on-call authorization before restricted operations. |
| Production Approval | Checks approval requirements before destructive actions. |
| Change Freeze Protection | Restricts operations during active production change freezes. |
| Resolution Guard | Prevents direct incident resolution by the AI agent. |
| Identity Protection | Enforces the authenticated caller identity. |
| Prompt Injection Protection | Treats logs and tool outputs as untrusted data. |
| Execution Tracing | Records tool calls and policy decisions for auditing. |

These mechanisms help maintain controlled execution and reduce the risk of unsafe operational changes.

## 📊 Execution Tracing and Auditing

The application maintains execution records to support transparency, debugging, and auditing.

Trace information can include:

- User requests
- Tool names and arguments
- Tool execution results
- Safety and policy decisions
- Execution duration and latency
- Agent responses

JSONL audit records are maintained in the working data directory, while application execution traces are organized separately.

## 🧪 Evaluation

The project includes an evaluation framework to assess the behaviour of the incident response agent.

The evaluation directory contains:

- Test cases in `test_set.json`
- Evaluation logic in `evaluate.py`
- Experiment documentation in `experiments.md`
- Selected execution trace records

This helps examine agent responses, tool execution behaviour, and safety-policy enforcement.

## 🎯 Project Objectives

- Develop an AI-powered incident response assistant.
- Integrate operational tools using the Model Context Protocol.
- Enable dynamic tool discovery and execution.
- Implement safety policies through application code.
- Prevent unauthorized or unsafe production operations.
- Assist engineers with incident investigation and troubleshooting.
- Maintain transparent execution records.
- Evaluate agent behaviour using structured test cases.

## 🚀 Future Enhancements

- Integration with additional monitoring and observability platforms.
- Advanced incident classification and prioritization.
- Enhanced reporting and analytics dashboards.
- Improved incident investigation workflows.
- Expanded security and authorization mechanisms.
- More comprehensive evaluation and testing.

## 👩‍💻 Project Information

**Project Name:** Veldra Incident Response Agent

**Project Type:** Generative AI / MCP Capstone Project

**AI Model:** Google Gemini 2.5 Flash

**Communication Protocol:** Model Context Protocol (MCP)

**Database:** SQLite

**Programming Language:** Python

---

*Developed as part of the Generative AI Capstone Project.*
