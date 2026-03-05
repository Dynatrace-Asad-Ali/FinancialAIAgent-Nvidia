# Financial AI Agent — NVIDIA Edition

A multi-agent AI application for stock financial analysis, powered by NVIDIA AI Endpoints and built on LangChain/LangGraph.

The app performs comprehensive stock research by orchestrating three specialized agents under a supervisor:

- **News Agent** — fetches real-time financial news via Tavily Search
- **Fundamental Agent** — evaluates financial health, valuation, and competitive positioning using Yahoo Finance
- **Technical Agent** — analyzes chart patterns and sector comparisons using Yahoo Finance

The architecture follows the [LangGraph Supervisor pattern](https://github.com/langchain-ai/langgraph/blob/main/docs/docs/tutorials/multi_agent/agent_supervisor.ipynb): a supervisor LLM routes each user query to the appropriate sub-agents, collects their results, and returns a consolidated response.

---

## Architecture

```
Streamlit UI (main.py)
    └── Supervisor Agent (langgraph_supervisor)
            ├── News Agent        — TavilySearch
            ├── Fundamental Agent — YahooFinanceNewsTool
            └── Technical Agent   — YahooFinanceNewsTool
```

All agents use `ChatNVIDIA` from `langchain-nvidia-ai-endpoints` as the underlying LLM.

---

## Prerequisites

- Python 3.10 or higher
- A [NVIDIA AI Endpoints API key](https://build.nvidia.com) (free tier available)
- A [Tavily API key](https://tavily.com) for news search

---

## Setup

### 1. Clone and create a virtual environment

```bash
python -m venv financial-agent
source financial-agent/bin/activate        # macOS/Linux
financial-agent\Scripts\activate           # Windows
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

```bash
cp .env.template .env
```

Edit `.env` and populate the required values:

```env
# Required
NVIDIA_API_KEY=your_nvidia_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here

# Optional — override defaults
NVIDIA_MODEL_ID=meta/llama-3.3-70b-instruct
NVIDIA_EMBEDDING_MODEL_ID=nvidia/llama-3.2-nv-embedqa-1b-v2
```

### 4. Run the app

```bash
streamlit run main.py
```

Streamlit will print a local URL (e.g. `http://localhost:8501`). Open it in your browser.

---

## Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `NVIDIA_API_KEY` | Yes | — | NVIDIA AI Endpoints API key |
| `TAVILY_API_KEY` | Yes | — | Tavily search API key |
| `NVIDIA_MODEL_ID` | No | `meta/llama-3.3-70b-instruct` | NVIDIA model to use for all agents |
| `NVIDIA_EMBEDDING_MODEL_ID` | No | `nvidia/llama-3.2-nv-embedqa-1b-v2` | NVIDIA embeddings model |
| `TIMEOUT_SECONDS` | No | `120` | Max seconds to wait for agent response |
| `RECURSION_LIMIT` | No | `100` | LangGraph recursion limit |
| `LANGCHAIN_API_KEY` | No | — | LangSmith tracing (optional) |
| `DYNATRACE_EXPORTER_OTLP_ENDPOINT` | No | — | Dynatrace OTLP endpoint for observability |
| `DYNATRACE_API_TOKEN` | No | — | Dynatrace API token |

---

## Observability

The app integrates with [Traceloop](https://www.traceloop.com/) to emit OpenTelemetry traces. To send traces to Dynatrace, set both Dynatrace variables in your `.env`:

```env
DYNATRACE_EXPORTER_OTLP_ENDPOINT=<tenant>.live.dynatrace.com/api/v2/otlp
DYNATRACE_API_TOKEN=<your_token>
```

---

## Example Queries

- `Analyze NVDA stock`
- `Give me the latest news on Apple`
- `Conduct fundamental analysis on TSLA`
- `What are the technical patterns for MSFT?`
- `Compare AMD and Intel financials`
