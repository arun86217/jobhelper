import re
from collections import Counter

COMMON_STOPWORDS = {
    "the",
    "and",
    "for",
    "with",
    "that",
    "this",
    "from",
    "your",
    "have",
    "will",
    "into",
    "about",
    "their",
    "they",
    "them",
    "using",
    "used",
    "able",
    "such",
    "than",
    "then",
    "also",
    "must",
    "should",
}


def extract_keywords(text):

    if not text:
        return []

    words = re.findall(
        r"\b[a-zA-Z][a-zA-Z0-9\+\#\.]{1,}\b",
        text.lower()
    )

    stop_words = {
        "the",
        "and",
        "with",
        "for",
        "that",
        "this",
        "have",
        "from",
        "your",
        "will",
        "into",
        "their",
        "about",
        "they",
        "them",
        "were",
        "been",
        "being",
        "also",
        "such",
        "than",
        "then",
        "there",
    }

    filtered = [
        word
        for word in words
        if word not in stop_words
    ]

    return list(set(filtered))

def calculate_match_score(
    resume,
    job_description,
):

    # FIX:
    # previously used undefined variables:
    # resume_text / job_description_text

    resume_keywords = set(
        extract_keywords(resume)
    )

    jd_keywords = set(
        extract_keywords(job_description)
    )

    matched_keywords = sorted(
        list(
            resume_keywords.intersection(
                jd_keywords
            )
        )
    )

    missing_keywords = sorted(
        list(
            jd_keywords.difference(
                resume_keywords
            )
        )
    )

    if len(jd_keywords) == 0:

        score = 0

    else:

        score = int(
            (
                len(matched_keywords)
                / len(jd_keywords)
            ) * 100
        )

    if score >= 80:

        recommendation = (
            "Strong Match - Apply"
        )

    elif score >= 65:

        recommendation = (
            "Moderate Match - Can Apply"
        )

    elif score >= 50:

        recommendation = (
            "Weak Match - Apply Carefully"
        )

    else:

        recommendation = (
            "Low Match - Probably Irrelevant"
        )

    strengths = []

    weaknesses = []

    if score >= 80:

        strengths.append(
            "Resume strongly aligns with the job description."
        )

        strengths.append(
            "High keyword overlap detected."
        )

    elif score >= 60:

        strengths.append(
            "Resume partially aligns with the job description."
        )

        weaknesses.append(
            "Some important skills are missing."
        )

    else:

        weaknesses.append(
            "Resume has low alignment with the job description."
        )

        weaknesses.append(
            "Several important keywords are missing."
        )

    return {
        "score": score,
        "recommendation": recommendation,
        "matched_keywords": matched_keywords,
        "missing_keywords": missing_keywords,
        "strengths": strengths,
        "weaknesses": weaknesses,
    }