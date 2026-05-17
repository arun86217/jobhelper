from io import BytesIO

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
)

from reportlab.lib.styles import (
    getSampleStyleSheet,
)


def generate_pdf(text_content):

    buffer = BytesIO()

    document = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    for line in text_content.split("\n"):

        if line.strip():

            paragraph = Paragraph(
                line.replace(" ", "&nbsp;"),
                styles["BodyText"],
            )

            story.append(paragraph)

            story.append(
                Spacer(1, 8)
            )

    document.build(story)

    pdf_bytes = buffer.getvalue()

    buffer.close()

    return pdf_bytes


def generate_txt(text_content):

    return text_content.encode("utf-8")
