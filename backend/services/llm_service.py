from openai import AsyncOpenAI

from prompts.system_prompts import (
    RESUME_ANALYZER_SYSTEM_PROMPT,
    RESUME_REWRITE_SYSTEM_PROMPT,
    INTERVIEW_PREP_SYSTEM_PROMPT,
)

from services.resume_match_service import (
    calculate_match_score,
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
        "Resume analysis started"
    )

    ats_result = calculate_match_score(
        request.resume,
        request.job_description,
    )

    pre_analysis = f"""
# ATS Match Score

## Match Percentage
{ats_result["score"]}%

## Recommendation
{ats_result["recommendation"]}

## Matched Keywords
{", ".join(ats_result["matched_keywords"][:50])}

## Missing Keywords
{", ".join(ats_result["missing_keywords"][:50])}

---

# AI Analysis

"""

    yield pre_analysis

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
                    "content": RESUME_ANALYZER_SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": f"""
                    ATS Results:
                    {ats_result}

                    Resume:
                    {request.resume}

                    Job Description:
                    {request.job_description}
                    """,
                },
            ],
        )

        async for chunk in stream:

            content = safe_content(chunk)

            if content:
                yield content

    except Exception as error:

        app_logger.exception(error)

        yield f"""

## Error

Failed to generate ATS analysis.

Reason:
{str(error)}

"""


async def stream_resume_rewrite(request):

    app_logger.info(
        "Resume rewrite started"
    )

    rewrite_header = """
# ATS Optimized Resume

## Rewrite Goals
- Professional resume formatting
- ATS optimization
- JD keyword alignment
- Improved readability
- Strong action-oriented phrasing
- Quantified achievements where possible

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
                    "content": RESUME_REWRITE_SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": f"""
                    Rewrite this resume professionally.

                    Requirements:
                    - Optimize for ATS systems
                    - Tailor strongly to the job description
                    - Preserve factual accuracy
                    - Improve keyword alignment naturally
                    - Improve formatting and readability
                    - Quantify achievements where possible

                    Required Output Sections:
                    1. Professional Summary
                    2. Skills
                    3. Experience
                    4. Projects
                    5. Education
                    6. Certifications (if relevant)

                    Resume:
                    {request.resume}

                    Job Description:
                    {request.job_description}
                    """,
                },
            ],
        )

        async for chunk in stream:

            content = safe_content(chunk)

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

## Selected Difficulty
{request.difficulty}

## Included Sections

- HR Questions
- Technical Questions
- Behavioral Questions
- Resume-Based Questions
- Project Deep Dive Questions
- Follow-Up Questions
- Professional Answers
- Technical Explanations
- STAR Format Behavioral Answers
- Recruiter Expectations
- Common Mistakes
- Interview Tips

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
                    "content": INTERVIEW_PREP_SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": f"""
                    Generate a complete interview preparation guide.

                    Candidate Resume:
                    {request.resume}

                    Job Description:
                    {request.job_description}

                    Difficulty Level:
                    {request.difficulty}

                    IMPORTANT:

                    Every question MUST include:
                    - Question
                    - Why this is asked
                    - Strong professional answer
                    - Technical explanation
                    - Best practices
                    - Mistakes to avoid

                    Answers must:
                    - sound technically strong
                    - sound production ready
                    - align with candidate experience
                    - align with job description
                    - sound realistic in interviews

                    Behavioral answers:
                    - MUST use STAR format

                    Technical answers:
                    - MUST explain architecture
                    - MUST discuss optimization
                    - MUST discuss scalability
                    - MUST discuss debugging
                    - MUST discuss tradeoffs
                    """,
                },
            ],
        )

        async for chunk in stream:

            content = safe_content(chunk)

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