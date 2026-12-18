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

Copy `.env.example` to `.env` and fill it in. It holds these settings:

| Variable | Purpose |
| --- | --- |
| `ASTRA_DB_API_ENDPOINT`, `ASTRA_DB_APPLICATION_TOKEN`, `ASTRA_DB_KEYSPACE` | AstraDB vector store |
| `LLM_PROVIDER` | Which model provider to use |
| `GOOGLE_API_KEY`, `GROQ_API_KEY`, `OPENAI_API_KEY` | Provider keys |
| `CONFIG_PATH` | Optional path to `config.yaml` |

## Entry points

Requires Python 3.13. Install the locked dependencies with `uv sync` (or `pip install -r requirements.txt`).

```bash
streamlit run scrapper_ui.py                          # scrape and ingest reviews
uvicorn prod_assistant.router.main:app --port 8000    # chat API
```

## Limitations

- The MCP workflows start `prod_assistant/mcp_servers/product_search_server.py`, which is not in this repository,
  so they do not run as committed.
- The chat API in `prod_assistant/router/main.py` serves `static/` and `templates/chat.html`, which are not in this
  repository, so it stops at startup until they are added.
- The code targets LangChain 0.3 (`langchain.retrievers` was removed in 1.x), so `pyproject.toml` pins `langchain<1`.
- The deployment workflows in `.github/` are not in `.github/workflows/`, so GitHub Actions does not run them.
- `notebook/test.ipynb` is an exploration notebook. It loads the paper "Attention Is All You Need" from a local path
  that no longer exists; the PDF and the notebook's outputs were removed because they cannot be redistributed here.
  Download the paper from [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) and change `file_path` to run it.
- No tests.
