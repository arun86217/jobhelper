from pydantic import BaseModel


class LLMConfig(BaseModel):
    provider: str
    api_key: str
    base_url: str
    model: str


class ResumeMatchRequest(BaseModel):
    resume: str
    job_description: str
    llm_config: LLMConfig


class InterviewPrepRequest(BaseModel):
    resume: str
    job_description: str
    llm_config: LLMConfig
