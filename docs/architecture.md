# Architecture

Question + documents → TF-IDF retrieval → optional LLM → answer + sources

## Local setup
```sh
pip install -r requirements.txt
python -m unittest
uvicorn app:app
```

## Container
Build with `docker build -t ai-rag-assistant .`.

## Limitations
Set OPENAI_API_KEY for generation; otherwise retrieval only. No persistent vector database.

CI is configured; successful execution must be verified in GitHub Actions.
