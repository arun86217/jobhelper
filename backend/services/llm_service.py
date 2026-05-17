# filename: backend/services/llm_service.py

from openai import AsyncOpenAI

from prompts.system_prompts import (
    RESUME_ANALYZER_SYSTEM_PROMPT,
    RESUME_REWRITE_SYSTEM_PROMPT,
    INTERVIEW_PREP_SYSTEM_PROMPT,
)

from utils.logger import app_logger

from utils.retry_handler import (
    retry_llm_call,
)


def get_client(config):

    return AsyncOpenAI(
        api_key=config.api_key,
        base_url=config.base_url,
        timeout=300,
    )


def safe_content(chunk):

    try:

        if (
            chunk
            and chunk.choices
            and chunk.choices[0].delta
            and chunk.choices[0].delta.content
        ):
            return chunk.choices[0].delta.content

    except Exception:
        return ""

    return ""


async def create_stream(
    client,
    model,
    messages,
    temperature,
):

    return await retry_llm_call(
        client.chat.completions.create,
        model=model,
        stream=True,
        temperature=temperature,
        messages=messages,
    )


async def stream_resume_analysis(request):

    app_logger.info(
        "LLM-powered resume analysis started"
    )

    analysis_header = """
# ATS & Hiring Analysis

Generating intelligent recruiter-style evaluation...

---

"""

    yield analysis_header

    client = get_client(
        request.llm_config
    )

    try:

        stream = await create_stream(
            client=client,
            model=request.llm_config.model,
            temperature=0.4,
            messages=[
                {
                    "role": "system",
                    "content": (
                        RESUME_ANALYZER_SYSTEM_PROMPT
                    ),
                },
                {
                    "role": "user",
                    "content": f"""
                    Analyze this candidate deeply.

                    Resume:
                    {request.resume}

                    Job Description:
                    {request.job_description}

                    Evaluate realistically like:
                    - recruiter
                    - hiring manager
                    - technical interviewer
                    - ATS evaluator

                    Give:
                    - match score
                    - hiring recommendation
                    - technical evaluation
                    - recruiter evaluation
                    - missing skills
                    - interview probability
                    - practical recommendations
                    """,
                },
            ],
        )

        async for chunk in stream:

            content = safe_content(
                chunk
            )

            if content:
                yield content

    except Exception as error:

        app_logger.exception(error)

        yield f"""

## Error

Failed to generate analysis.

Reason:
{str(error)}

"""


async def stream_resume_rewrite(request):

    app_logger.info(
        "Resume rewrite started"
    )

    rewrite_header = """
# ATS Optimized Resume

Generating recruiter-quality optimized resume...

---

"""

    yield rewrite_header

    client = get_client(
        request.llm_config
    )

    try:

        stream = await create_stream(
            client=client,
            model=request.llm_config.model,
            temperature=0.5,
            messages=[
                {
                    "role": "system",
                    "content": (
                        RESUME_REWRITE_SYSTEM_PROMPT
                    ),
                },
                {
                    "role": "user",
                    "content": f"""
                    Rewrite this resume professionally.

                    Resume:
                    {request.resume}

                    Job Description:
                    {request.job_description}

                    Optimize for:
                    - ATS systems
                    - recruiter readability
                    - technical depth
                    - keyword alignment
                    - production engineering roles
                    """,
                },
            ],
        )

        async for chunk in stream:

            content = safe_content(
                chunk
            )

            if content:
                yield content

    except Exception as error:

        app_logger.exception(error)

        yield f"""

## Error

Failed to rewrite resume.

Reason:
{str(error)}

"""


async def stream_interview_questions(request):

    app_logger.info(
        "Interview preparation started"
    )

    interview_header = f"""
# Interview Preparation Guide

## Difficulty Level
{request.difficulty}

Generating realistic interview preparation...

---

"""

    yield interview_header

    client = get_client(
        request.llm_config
    )

    try:

        stream = await create_stream(
            client=client,
            model=request.llm_config.model,
            temperature=0.6,
            messages=[
                {
                    "role": "system",
                    "content": (
                        INTERVIEW_PREP_SYSTEM_PROMPT
                    ),
                },
                {
                    "role": "user",
                    "content": f"""
                    Prepare the candidate for interviews.

                    Candidate Resume:
                    {request.resume}

                    Job Description:
                    {request.job_description}

                    Difficulty:
                    {request.difficulty}

                    Generate:
                    - realistic questions
                    - professional answers
                    - technical explanations
                    - system design discussions
                    - STAR behavioral answers
                    - production engineering answers
                    - recruiter expectations
                    - optimization discussions
                    - debugging discussions
                    - scalability discussions
                    """,
                },
            ],
        )

        async for chunk in stream:

            content = safe_content(
                chunk
            )

            if content:
                yield content

    except Exception as error:

        app_logger.exception(error)

        yield f"""

## Error

Failed to generate interview guide.

Reason:
{str(error)}

"""