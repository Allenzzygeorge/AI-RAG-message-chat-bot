import uuid
from typing import Any

from app.repositories.conversations import ConversationRepository
from app.repositories.files import FileRepository
from app.schemas.retrieval import RetrievalPlanRead, RetrievalQuery


class RetrievalService:
    def __init__(
        self,
        files: FileRepository,
        conversations: ConversationRepository,
    ) -> None:
        self.files = files
        self.conversations = conversations

    async def plan_query(
        self,
        conversation_id: uuid.UUID,
        payload: RetrievalQuery,
    ) -> RetrievalPlanRead:
        conversation = await self.conversations.get(conversation_id)
        if conversation is None:
            msg = "Conversation not found."
            raise LookupError(msg)
        if payload.bot_id is not None:
            is_member = await self.conversations.member_exists(
                conversation_id=conversation_id,
                bot_id=payload.bot_id,
            )
            if not is_member:
                msg = "Bot is not a member of this conversation."
                raise PermissionError(msg)

        filters: dict[str, Any] = {"conversation_id": str(conversation_id)}
        candidate_file_count = await self.files.count_ready_files(conversation_id)
        return RetrievalPlanRead(
            conversation_id=conversation_id,
            bot_id=payload.bot_id,
            query=payload.query,
            intent="answer_from_conversation_memory",
            stages=[
                "intent_analysis",
                "retrieval_planning",
                "metadata_search",
                "keyword_search",
                "vector_search",
                "evidence_aggregation",
                "llm_reasoning",
            ],
            filters=filters,
            candidate_file_count=candidate_file_count,
            notes=[
                "This is the agentic RAG planning boundary.",
                "Search execution will only use files and chunks scoped to this conversation.",
            ],
        )
