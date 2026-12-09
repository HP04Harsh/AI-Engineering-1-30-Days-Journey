# AI Engineering: 30-Day Journey

A hands-on learning repository for building AI assistants and agents in Python. The daily projects progress from basic Groq-powered chat to conversational memory, personas, tool calling, retrieval-augmented generation (RAG), tool planning, and the Model Context Protocol (MCP).

> This repository currently contains projects through **Day 17**.

## Learning path

| Day | Project | What you will explore |
| --- | --- | --- |
| 01 | Groq Q&A assistant | Send prompts to a hosted language model and display its answers |
| 02 | Conversational assistant | Preserve conversation history across turns |
| 03 | Persona assistant | Use a system prompt to select an assistant persona |
| 04 | Tool-calling assistant | Let the model request Python tools, including weather and password utilities |
| 05 | Travel assistant | Ground a conversational assistant in a local tour-package file |
| 06 | RAG experiments | Compare document retrieval, embeddings, cosine similarity, and semantic caching |
| 07 | Tool-planning agent | Choose between utility tools and direct assistant responses |
| 08 | MCP utilities | Define a FastMCP server and an asynchronous client manager |
| 09 | MCP agent loop | Plan and execute tool calls through an MCP client |
| 10 | Task decomposition | Break requests into subtasks before execution |
| 11 | Semantic memory | Retrieve relevant past conversations using embeddings |
| 12 | Advanced RAG | Combine semantic and keyword search with LLM-based reranking |
| 13 | MCP tool agent | Plan and execute requests using MCP time and weather tools |
| 14 | Multi-agent coding workflow | Coordinate research, coding, and review agents |
| 15 | Guarded multi-agent system | Add task validation, tool permissions, retries, and review limits |
| 16 | LangGraph MCP agent | Run an interruptible agent workflow with human approval |
| 17 | CrewAI workflow | Pass a user-provided topic through sequential research, coding, and review tasks |

Day 06 includes two implementations:

- `day_06/simple_rag/` — retrieval with a semantic response cache.
- `day_06/rag_practice/` — a second RAG and semantic-cache implementation.

## Requirements

- Python 3.10 or newer (Day 16 requires Python 3.11 or newer for async LangGraph interrupts)
- A [Groq API key](https://console.groq.com/keys) for the Groq-powered projects (Days 01–07)
- Internet access for API calls, weather lookups, and the first-time FastEmbed model download

## Setup

From the repository root, create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install groq python-dotenv requests fastembed fastmcp chromadb langgraph crewai
```

Create a `.env` file **inside the day folder you plan to run** (for example, `day_01/.env`):

```dotenv
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile
```

Keep your real API key private. `.env` files are ignored by Git; do not commit credentials.

## Run a project

Run each script from its own project directory so its `.env`, local data files, and RAG knowledge folder are found correctly:

```powershell
Set-Location .\day_01
python .\assitant.py
```

For another day, change to that day's folder and run its script. For example:

```powershell
Set-Location ..\day_04
python .\assitant.py
```

Most chat loops accept `exit` or `quit` to end the session. Day 07 also accepts `bye`.

### Day 06: RAG

Choose one implementation and run it from its directory:

```powershell
Set-Location .\day_06\simple_rag
python .\assitant.py
```

Or:

```powershell
Set-Location ..\rag_practice
python .\assitant.py
```

The assistants index text files in their local `knowledge/` folder. FastEmbed downloads its embedding model the first time it is used. Runtime cache files such as `rag_cache.json` are local and are intentionally excluded from Git.

### Day 08: MCP server

Start the utility server from its directory:

```powershell
Set-Location .\day_08
python .\server.py
```

The server exposes `get_current_time`, `roll_dice`, and `generate_password`. `mcpclient.py` provides an asynchronous `MCPClientManager` for connecting to the server, discovering tools, and calling them; it is a module, not a standalone command-line client.

### Day 12: Advanced RAG

Run the RAG assistant from its project directory:

```powershell
Set-Location .\day_12
python .\main.py
```

The project reads `documents/python.txt` and creates a local Chroma database (`chroma.db`) for indexed chunks. The database is generated at runtime and is intentionally excluded from Git.

### Days 13–17: Agent workflows

Run each project from its own directory:

```powershell
Set-Location .\day_13
python .\assistant.py

Set-Location ..\day_14
python .\assistant.py

Set-Location ..\day_15
python .\main.py

Set-Location ..\day_16
python .\main.py

Set-Location ..\day_17
python .\main.py
```

Days 13–17 use Groq; Day 16 uses LangGraph and requires Python 3.11 or newer, and Day 17 uses CrewAI. Add `GROQ_API_KEY` and, where needed, `GROQ_MODEL` to the `.env` file in the project directory. Day 17 asks for a topic and passes it into the CrewAI task descriptions.

## Repository layout

```text
day_01/                 Basic Groq Q&A assistant
day_02/                 Conversational assistant
day_03/                 Persona-based assistant
day_04/                 Tool-calling assistant and utility functions
day_05/                 Travel assistant and tour-package data
day_06/
  rag_practice/         RAG and semantic cache practice
  simple_rag/           RAG with semantic response caching
day_07/                 Tool-planning agent and utilities
day_08/                 FastMCP utility server and client manager
day_09/                 MCP-powered planning and execution agent
day_09_revise/          Revised Day 09 agent
day_10/                 Agent with task decomposition
day_11/                 Agent with persistent semantic memory
day_12/                 Advanced RAG with hybrid search and reranking
day_13/                 MCP-powered planning and execution agent
day_14/                 Research, coding, and review agent workflow
day_15/                 Guarded multi-agent system with validation
day_16/                 LangGraph MCP agent with human approval
day_17/                 Sequential CrewAI research, coding, and review workflow
```

Day 11 creates a local SQLite database (`confidential.db`) for stored memories; it is not tracked by Git.

## Notes

- Each day is a small, independent learning project; there is no shared application entry point.
- Model availability can vary. Set `GROQ_MODEL` to a model available to your Groq account.
- The persona examples are for experimenting with prompts, not professional medical or legal advice.
- Some script filenames preserve the original spelling `assitant.py`.

## Contributing

This is a personal learning journey. Suggestions and constructive feedback are welcome through GitHub issues.
