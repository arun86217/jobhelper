# filename: backend/schemas/request_models.py

from pydantic import BaseModel


class LLMConfig(BaseModel):

    provider: str
    base_url: str
    api_key: str
    model: str


class ResumeMatchRequest(BaseModel):

    resume: str
    job_description: str
    llm_config: LLMConfig


class InterviewPrepRequest(BaseModel):

    resume: str
    job_description: str

    difficulty: str = "Mid-Level"

    llm_config: LLMConfig
