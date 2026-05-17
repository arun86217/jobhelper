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


def extract_keywords(text: str):
    """
    Extract normalized keywords from text.
    """

    text = text.lower()

    words = re.findall(r"\b[a-zA-Z][a-zA-Z0-9+#.-]{2,}\b", text)

    filtered_words = [
        word
        for word in words
        if word not in COMMON_STOPWORDS
    ]

    return Counter(filtered_words)


def calculate_match_score(
    resume_text: str,
    jd_text: str,
):
    """
    Lightweight ATS-like keyword matching.
    """

    resume_keywords = extract_keywords(resume_text)
    jd_keywords = extract_keywords(jd_text)

    jd_unique_keywords = set(jd_keywords.keys())

    matched_keywords = [
        keyword
        for keyword in jd_unique_keywords
        if keyword in resume_keywords
    ]

    missing_keywords = [
        keyword
        for keyword in jd_unique_keywords
        if keyword not in resume_keywords
    ]

    if len(jd_unique_keywords) == 0:
        score = 0
    else:
        score = int(
            (
                len(matched_keywords)
                / len(jd_unique_keywords)
            ) * 100
        )

    return {
        "score": score,
        "matched_keywords": sorted(matched_keywords),
        "missing_keywords": sorted(missing_keywords),
    }
