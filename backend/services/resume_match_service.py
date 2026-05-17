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
    """
    Lightweight ATS-like keyword matching.
    """

    resume_keywords = extract_keywords(resume_text)
    jd_keywords = extract_keywords(jd_text)

    jd_unique_keywords = set(jd_keywords.keys())

    matched_keywords = [
        keyword for keyword in jd_unique_keywords if keyword in resume_keywords
    ]

    missing_keywords = [
        keyword for keyword in jd_unique_keywords if keyword not in resume_keywords
    ]

    if len(jd_unique_keywords) == 0:
        score = 0
    else:
        score = int((len(matched_keywords) / len(jd_unique_keywords)) * 100)

    return {
        "score": score,
        "matched_keywords": sorted(matched_keywords),
        "missing_keywords": sorted(missing_keywords),
    }
