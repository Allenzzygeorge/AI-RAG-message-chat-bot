# AI-Native Messaging Platform Constitution

## Vision

Build an AI-first messaging platform that combines the familiarity of WhatsApp with the intelligence of agentic RAG systems. Users communicate with humans, AI assistants, and groups through a unified chat interface. The product must feel like a messaging application first and an AI application second.

## Product Principles

1. Conversations own knowledge. Messages, files, extracted text, metadata, embeddings, and long-term memory belong to a conversation.
2. Memory is isolated. A bot only sees information inside conversations where it is a member.
3. Groups are shared spaces. Human and bot members can use information uploaded inside the group.
4. AI is a participant. Bots receive messages and files, respond in chats, use retrieval, and maintain memory without bypassing permissions.

## MVP Scope

- Private human chats
- Private bot chats
- Group chats with human and bot members
- Custom bot definitions
- File uploads for PDF, DOCX, TXT, JPG, JPEG, PNG, WEBP, MP3, WAV, M4A, and AAC
- OCR, transcription, metadata generation, tag generation, embeddings, hybrid search, and agentic RAG

## Backend Direction

- Python and FastAPI
- Service-oriented modular monolith
- PostgreSQL for relational data
- pgvector for embeddings
- MinIO for object storage
- Redis for cache and background queue support
- Configurable AI settings

## Retrieval Direction

The retrieval pipeline is:

1. Intent analysis
2. Retrieval planning
3. Metadata search
4. Keyword search
5. Vector search
6. Evidence aggregation
7. LLM reasoning

Vector search alone is not acceptable for this product.
