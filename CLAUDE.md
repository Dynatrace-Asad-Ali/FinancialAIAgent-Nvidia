# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

### Setup
```bash
python -m venv financial-agent
source financial-agent/bin/activate
pip install -r requirements.txt
cp .env.template .env  # then populate with API keys
```

### Run the Financial AI Agent (Streamlit UI)
```bash
streamlit run main.py
```

### Run tests
```bash
python -m pytest tests/ -v
# Single test file:
python -m pytest tests/test_agents.py -v
# Single test:
python -m pytest tests/test_agents.py::TestNewsAgent::test_initialization -v
```

### Lint and format
```bash
flake8 .
black .
mypy .
```

## Required Environment Variables

The app requires a `.env` file with:
- `NVIDIA_API_KEY` - NVIDIA AI Endpoints API key (required)
- `NVIDIA_MODEL_ID` - NVIDIA model to use (default: `meta/llama-3.3-70b-instruct`)
- `NVIDIA_EMBEDDING_MODEL_ID` - for embeddings (default: `nvidia/llama-3.2-nv-embedqa-1b-v2`)
- `TAVILY_API_KEY` - for news search
- `DYNATRACE_EXPORTER_OTLP_ENDPOINT`, `DYNATRACE_API_TOKEN` - optional observability (traceloop)
- `LANGCHAIN_API_KEY` - optional LangSmith tracing

## Architecture

This is a **supervisor multi-agent system** for stock financial analysis with a Streamlit UI (`main.py`) as the entry point.

### Agent hierarchy (LangGraph)

```
Supervisor Agent (langgraph_supervisor.create_supervisor)
    |-- NewsAgent         - TavilySearch for real financial news
    |-- FundamentalAgent  - YahooFinanceNewsTool for financial data
    |-- TechnicalAgent    - YahooFinanceNewsTool for chart/sector context
```

All agents extend `BaseAgent` (`agents/base_agent.py`), which:
- Initializes `ChatNVIDIA` as the LLM
- Implements `get_tools()` and `get_prompt()` as abstract methods
- Provides a lazy `.agent` property that calls `initialize()` → `create_react_agent()` on first access

The supervisor is created via `supervisor_agent()` in `agents/supervisor_agent.py`, which wraps `create_supervisor` and must be `.compile()`d before use. It routes to the three sub-agents and does not answer questions itself.

### Key module responsibilities

- `config/settings.py` - `load_config()` returns `(APIConfig, AppConfig, EmbeddingsConfig)` from env vars; `validate_config()` checks only AWS credentials
- `core/exceptions.py` - Custom exception hierarchy: `FinancialAgentError` > `AgentInitializationError`, `ToolExecutionError`, etc.
- `core/session_manager.py` - Streamlit session state management (event loop, thread ID, history)
- `core/logging_config.py` - Centralized logging setup
- `ui/components.py` - Reusable Streamlit components
- `utils/utils.py` - `astream_graph()` async helper for streaming LangGraph agent responses

### Entry points

**`main.py` (Streamlit)** - `FinancialAgentApp` class handles config validation, agent initialization, streaming chat UI. Uses `st.session_state.event_loop.run_until_complete()` to run async graph calls synchronously within Streamlit.

### Observability

Traceloop is initialized at startup in `main.py` when `DYNATRACE_API_TOKEN` is set, sending OpenTelemetry traces to Dynatrace via `DYNATRACE_EXPORTER_OTLP_ENDPOINT`.

### Known issues

- `tools/news_tool.py`, `tools/technical_tool.py`, `tools/techinal_analysis_tool.py` exist but are not wired into any agent
