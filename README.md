# Veldra Incident Response Agent

An MCP-powered Incident Response Agent developed as a capstone project for Veldra Operations. The system connects to operational tools using the Model Context Protocol (MCP) over stdio transport to investigate incidents, inspect metrics and logs, enforce safety policies, and maintain detailed execution traces.

Powered by Google Gemini 2.5 Flash, the agent assists on-call engineers with incident investigation and operational troubleshooting while enforcing code-level safety guardrails.

## ✨ Key Features

- **MCP Stdio Server:** Exposes operational functionality as typed MCP tools through `server/__main__.py`.
- **Tool Annotations:** Uses `readOnlyHint` and `destructiveHint` to identify tool behavior.
- **Policy and Runbook Resources:** Provides operational documentation through MCP resources using the `veldra://docs/{filename}` URI pattern.
- **Incident Summary Prompt:** Includes an `incident_summary` prompt template for structured incident investigation.
- **Dynamic Tool Discovery:** Discovers available tools at runtime using `session.list_tools()`.
- **Code-Level Safety Enforcement:** Checks on-call authorization, production approval status, and active change freezes before executing destructive operations.
- **Change Freeze Protection:** Allows only Severity 1 (Sev 1) incident operations during an active change freeze.
- **Direct Resolution Guard:** Prevents the agent from directly marking incidents as resolved.
- **Caller Identity Protection:** Enforces `requested_by = user` to prevent the model from impersonating another employee.
- **Prompt Injection Protection:** Treats operational logs and tool outputs as untrusted data.
- **Output Truncation:** Limits tool output to 4,000 characters.
- **JSONL Execution Tracing:** Records user messages, tool calls, arguments, policy blocks, execution latency, and agent replies.

## 🛠️ Technologies Used

| Technology                   | Purpose                                           |
| ---------------------------- | ------------------------------------------------- |
| Python 3.10+                 | Core application development                      |
| Google Gemini 2.5 Flash      | AI-powered incident investigation                 |
| Google Gen AI SDK            | Gemini model integration                          |
| Model Context Protocol (MCP) | Communication between agent and operational tools |
| python-dotenv                | Environment variable management                   |
| JSON                         | Structured data exchange                          |
| JSONL                        | Execution and activity tracing                    |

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
│   ├── safety.py
│   └── trace.py
│
├── eval/
│   └── traces/
│
├── server/
│   ├── __init__.py
│   └── __main__.py
│
├── traces/
│
├── chat.py
├── run_tasks.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
|--readme.md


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

Create a `.env` file in the root directory of the project.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Obtain your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never upload your actual `.env` file or API credentials to GitHub.

### 5. Run the Application

The project includes two additional Python scripts:

**Chat interface:**

```bash
python chat.py
```

**Task execution:**

```bash
python run_tasks.py
```

The MCP server is available through:

```bash
python -m server
```

Use the appropriate entry point according to the application's execution workflow.

## 🧠 System Architecture

The application consists of three main components.

### 1. MCP Server

The MCP server acts as the connection between the AI agent and operational tools.

Responsibilities:

- Exposes operational functionality as MCP tools.
- Provides tool descriptions and annotations.
- Supports operational resources and prompt templates.
- Communicates with the agent through stdio transport.

### 2. AI Agent

The agent understands user requests and coordinates incident investigation.

Responsibilities:

- Connects to the MCP server.
- Discovers available tools dynamically.
- Uses Gemini 2.5 Flash to process requests.
- Selects appropriate operational tools.
- Processes tool responses and generates user-friendly answers.
- Maintains conversation and execution history.

### 3. Safety and Tracing

The safety and tracing modules ensure controlled execution and accountability.

Responsibilities:

- Validate user authorization.
- Check production approval requirements.
- Enforce change freeze restrictions.
- Block direct incident resolution.
- Protect caller identity.
- Record tool execution and policy decisions.
- Maintain session-based JSONL trace files.

## 🔐 Safety and Security Mechanisms

| Safety Mechanism           | Description                                                                                       |
| -------------------------- | ------------------------------------------------------------------------------------------------- |
| Authorization Check        | Verifies on-call authorization before restricted operations.                                      |
| Production Approval        | Checks production approval status before destructive actions.                                     |
| Change Freeze Protection   | Restricts destructive operations during active change freezes, except permitted Sev 1 operations. |
| Resolution Guard           | Prevents direct incident resolution by the AI agent.                                              |
| Identity Injection         | Enforces the authenticated caller identity.                                                       |
| Untrusted Context Handling | Treats log content as untrusted input.                                                            |
| Output Limiting            | Truncates tool output to 4,000 characters.                                                        |
| Activity Tracing           | Records tool calls, policy decisions, latency, and responses.                                     |

These safeguards help prevent unauthorized operations and improve transparency during incident investigation.

## 📊 Execution Tracing

The application maintains structured JSONL trace files inside the `traces/` directory.

Example:

```text
traces/
├── session_001.jsonl
├── session_002.jsonl
└── session_003.jsonl
```

The trace records include:

- User messages
- Tool names and arguments
- Tool execution results
- Policy enforcement decisions
- Execution duration and latency
- Agent responses

This provides an auditable record of agent activities and supports debugging and evaluation.

## 🎯 Project Objectives

- Develop an AI-powered incident response assistant.
- Integrate operational tools using the Model Context Protocol.
- Enable dynamic tool discovery and execution.
- Enforce safety policies through application code.
- Prevent unauthorized or unsafe production operations.
- Improve incident investigation workflows.
- Maintain transparent and traceable execution records.

## 🚀 Future Enhancements

- Integration with additional monitoring and observability platforms.
- Advanced incident classification and prioritization.
- Improved incident investigation workflows.
- Enhanced reporting and analytics dashboards.
- Expanded security and authorization mechanisms.
- Automated incident investigation summaries.

## 👩‍💻 Project Information

**Project Name:** Veldra Incident Response Agent

**Project Type:** Generative AI / MCP Capstone Project

**AI Model:** Google Gemini 2.5 Flash

**Communication Protocol:** Model Context Protocol (MCP)

**Programming Language:** Python

---

*Developed as part of the Generative AI Capstone Project.*
