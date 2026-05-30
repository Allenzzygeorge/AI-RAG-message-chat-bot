# AI-Native Messaging Platform

FastAPI backend foundation for an AI-first messaging app where humans and bots share a chat surface, and every conversation owns its own memory, files, metadata, and retrieval index.

## Current Slice

- Modular FastAPI app
- Typed settings from `.env`
- User, bot, conversation, message, file, and retrieval-planning APIs
- Async SQLAlchemy models for users, bots, conversations, messages, files, and retrieval chunks
- Conversation membership model that keeps bot memory scoped to conversations
- File upload endpoint that stores binaries in MinIO and records processing metadata in Postgres
- Retrieval planning stub shaped for agentic RAG
- Local Postgres + pgvector, Redis, and MinIO via Docker Compose

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
Copy-Item .env.example .env
docker compose up -d
$env:AUTO_CREATE_TABLES="true"
uvicorn app.main:app --reload
```

Open `http://localhost:8000/docs` for the API.

## MVP Direction

The backend is organized around the constitution:

- Conversations own knowledge.
- Bots are first-class participants.
- Retrieval must be scoped by conversation membership.
- Files move through upload, storage, extraction, metadata, tags, embeddings, and retrieval.
- AI model names and provider settings live in configuration, not hardcoded services.

Next build steps are migrations, real file processors, embedding jobs, and a Flutter chat client.
