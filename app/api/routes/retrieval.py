from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.dependencies import get_retrieval_service
from app.api.errors import raise_service_error
from app.schemas.retrieval import RetrievalPlanRead, RetrievalQuery
from app.services.retrieval import RetrievalService

router = APIRouter()


@router.post("/{conversation_id}/retrieval/plan", response_model=RetrievalPlanRead)
async def plan_retrieval(
    conversation_id: UUID,
    payload: RetrievalQuery,
    service: RetrievalService = Depends(get_retrieval_service),
) -> RetrievalPlanRead:
    try:
        return await service.plan_query(conversation_id, payload)
    except Exception as error:
        raise_service_error(error)
