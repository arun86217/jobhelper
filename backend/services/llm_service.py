from openai import OpenAI
from prompts.system_prompts import (
    INTERVIEW_PREP_SYSTEM_PROMPT,
    RESUME_ANALYZER_SYSTEM_PROMPT,
    RESUME_REWRITE_SYSTEM_PROMPT,
)


def get_client(config):
    return OpenAI(
        api_key=config.api_key,
        base_url=config.base_url,
    )


async def stream_resume_analysis(request):
    client = get_client(request.llm_config)

    stream = client.chat.completions.create(
        model=request.llm_config.model,
        stream=True,
        messages=[
            {
                "role": "system",
                "content": RESUME_ANALYZER_SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": f"""
                Resume:
                {request.resume}

                Job Description:
                {request.job_description}
                """,
            },
        ],
    )

    for chunk in stream:
        content = chunk.choices[0].delta.content

        if content:
            yield content


async def stream_resume_rewrite(request):
    client = get_client(request.llm_config)

    stream = client.chat.completions.create(
        model=request.llm_config.model,
        stream=True,
        messages=[
            {
                "role": "system",
                "content": RESUME_REWRITE_SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": f"""
                Rewrite this resume based on the job description.

                Resume:
                {request.resume}

                Job Description:
                {request.job_description}
                """,
            },
        ],
    )

    for chunk in stream:
        content = chunk.choices[0].delta.content

        if content:
            yield content


async def stream_interview_questions(request):
    client = get_client(request.llm_config)

    stream = client.chat.completions.create(
        model=request.llm_config.model,
        stream=True,
        messages=[
            {
                "role": "system",
                "content": INTERVIEW_PREP_SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": f"""
                Resume:
                {request.resume}

                Job Description:
                {request.job_description}
                """,
            },
        ],
    )

    for chunk in stream:
        content = chunk.choices[0].delta.content

        if content:
            yield content
