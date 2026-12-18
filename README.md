# E-commerce Product Assistant

A product question-answering assistant built while following a course. It is based on
[sunnysavita10/ecomm-prod-assistant](https://github.com/sunnysavita10/ecomm-prod-assistant). It scrapes product
reviews, stores them in a vector database and answers shopper questions with agentic RAG.

**Status: work in progress.** See [Limitations](#limitations).

## Components

| Part | File |
| --- | --- |
| Review scraper (Selenium) with a Streamlit front end | `prod_assistant/etl/data_scrapper.py`, `scrapper_ui.py` |
| Ingestion into an AstraDB vector store | `prod_assistant/etl/data_ingestion.py` |
| Retriever | `prod_assistant/retriever/retrieval.py` |
| LangGraph agentic RAG workflow | `prod_assistant/workflow/agentic_rag_workflow.py` |
| Workflows that call tools through an MCP client | `prod_assistant/workflow/agentic_workflow_with_mcp*.py` |
| RAGAS evaluation | `prod_assistant/evaluation/ragas_eval.py` |
| FastAPI chat endpoint | `prod_assistant/router/main.py` |
| Model and config loading | `prod_assistant/utils/`, `prod_assistant/config/config.yaml` |

## Configuration

Set these environment variables (for example in `.env`):

| Variable | Purpose |
| --- | --- |
| `ASTRA_DB_API_ENDPOINT`, `ASTRA_DB_APPLICATION_TOKEN`, `ASTRA_DB_KEYSPACE` | AstraDB vector store |
| `LLM_PROVIDER` | Which model provider to use |
| `GOOGLE_API_KEY`, `GROQ_API_KEY`, `OPENAI_API_KEY` | Provider keys |
| `CONFIG_PATH` | Optional path to `config.yaml` |

## Entry points

Requires Python 3.13.

```bash
streamlit run scrapper_ui.py                          # scrape and ingest reviews
uvicorn prod_assistant.router.main:app --port 8000    # chat API
```

The project's dependencies are not fully declared yet (see Limitations), so install the packages imported by
these modules (Streamlit, Selenium, LangChain, LangGraph, AstraDB, RAGAS, FastAPI, Uvicorn) before running them.

## Limitations

- The MCP workflows start `prod_assistant/mcp_servers/product_search_server.py`, which is not in this repository,
  so they do not run as committed.
- Dependencies are incomplete: `pyproject.toml` lists only FastAPI and `requirements.txt` lists only LangChain and
  python-dotenv.
- The deployment workflows in `.github/` are not in `.github/workflows/`, so GitHub Actions does not run them.
- No tests.
