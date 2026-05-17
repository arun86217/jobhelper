from openai import OpenAI

from prompts.system_prompts import (
    RESUME_ANALYZER_SYSTEM_PROMPT,
    RESUME_REWRITE_SYSTEM_PROMPT,
    INTERVIEW_PREP_SYSTEM_PROMPT,
)

from services.resume_match_service import (
    calculate_match_score,
)


def get_client(config):
    return OpenAI(
        api_key=config.api_key,
        base_url=config.base_url,
    )


def safe_content(chunk):
    """
    Safely extract streamed content.
    """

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


async def stream_resume_analysis(request):

    ats_result = calculate_match_score(
        request.resume,
        request.job_description,
    )

    pre_analysis = f"""
