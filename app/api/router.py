from fastapi import APIRouter

from app.api.routes import bots, conversations, files, health, messages, retrieval, users

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(bots.router, prefix="/bots", tags=["bots"])
api_router.include_router(conversations.router, prefix="/conversations", tags=["conversations"])
api_router.include_router(messages.router, prefix="/conversations", tags=["messages"])
api_router.include_router(files.router, prefix="/conversations", tags=["files"])
api_router.include_router(retrieval.router, prefix="/conversations", tags=["retrieval"])
