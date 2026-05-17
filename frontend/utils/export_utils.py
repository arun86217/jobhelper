# filename: frontend/utils/export_utils.py

import io
import re

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
)

from reportlab.lib.styles import (
    getSampleStyleSheet,
)

from reportlab.lib.pagesizes import letter


def clean_markdown(text):

    if not text:
        return ""

    cleaned = text

    # remove markdown headers
    cleaned = re.sub(
        r"^\s*#{1,6}\s*",
        "",
        cleaned,
        flags=re.MULTILINE,
    )

    # remove markdown bullets
    cleaned = re.sub(
        r"^\s*[-*+]\s+",
        "• ",
        cleaned,
        flags=re.MULTILINE,
    )

    # remove numbered markdown weird spacing
    cleaned = re.sub(
        r"^\s*\d+\.\s+",
        "",
        cleaned,
        flags=re.MULTILINE,
    )

    # remove triple backticks
    cleaned = re.sub(
        r"```.*?```",
        "",
        cleaned,
        flags=re.DOTALL,
    )

    # remove inline backticks
    cleaned = cleaned.replace(
        "`",
        "",
    )

    # normalize spacing
    cleaned = re.sub(
        r"\n{3,}",
        "\n\n",
        cleaned,
    )

    return cleaned.strip()


def generate_txt(text):

    cleaned = clean_markdown(text)

    return cleaned.encode("utf-8")


def generate_pdf(text):

    cleaned = clean_markdown(text)

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
    )

    styles = getSampleStyleSheet()

    normal_style = styles["BodyText"]

    story = []

    paragraphs = cleaned.split("\n")

    for line in paragraphs:

        stripped = line.strip()

        if not stripped:

            story.append(
                Spacer(1, 10)
            )

            continue

        paragraph = Paragraph(
            stripped,
            normal_style,
        )

        story.append(paragraph)

        story.append(
            Spacer(1, 8)
        )

    document.build(story)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf