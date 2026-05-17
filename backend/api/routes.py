from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from schemas.request_models import (
    ResumeMatchRequest,
    InterviewPrepRequest,
)

from services.llm_service import (
    stream_resume_analysis,
    stream_resume_rewrite,
    stream_interview_questions,
)

router = APIRouter()


@router.post("/resume/match")
async def resume_match(request: ResumeMatchRequest):
    return StreamingResponse(
        stream_resume_analysis(request),
        media_type="text/plain"
    )


@router.post("/resume/rewrite")
async def rewrite_resume(request: ResumeMatchRequest):
    return StreamingResponse(
        stream_resume_rewrite(request),
        media_type="text/plain"
    )


@router.post("/interview/prep")
async def interview_prep(request: InterviewPrepRequest):
    return StreamingResponse(
        stream_interview_questions(request),
        media_type="text/plain"
    )
