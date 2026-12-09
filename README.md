

\# Production LLMOps Engine



\## Project Overview

This project demonstrates semantic caching using Python, Redis, FastAPI, and Streamlit.



The goal is to reduce repeated requests by reusing cached responses when questions are similar.



\## Technologies

\- Python 3.11

\- FastAPI

\- Redis

\- Sentence Transformers

\- Streamlit

\- Pytest

\- Docker



\## Architecture

1\. User sends a question through the API.

2\. The semantic cache checks Redis for a similar question.

3\. If a match is found, the cached response is returned.

4\. If no match is found, a response is created and cached.

5\. The Streamlit dashboard displays the result.



\## Run Locally



Install dependencies:



```bash

uv sync

```



Start Redis:



```bash

docker start llmops-redis

```



Start the API:



```bash

uv run uvicorn app.main:app --reload

```



Start the dashboard in another terminal:



```bash

uv run streamlit run app/dashboard.py

```



\## Run Tests



```bash

uv run python -m pytest tests/test\_cache.py -v

```



\## Cache Configuration

\- Embedding model: all-MiniLM-L6-v2

\- Similarity method: Cosine similarity

\- Similarity threshold: 0.95

\- Cache storage: Redis



\## Current Limitations

\- The API currently uses a placeholder response instead of a live LLM.

\- Cache similarity is checked in Python rather than Redis vector search.

\- Production tracing and cloud deployment are not yet configured.



