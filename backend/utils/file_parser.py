from io import BytesIO

import PyPDF2
from docx import Document


def parse_pdf(file_bytes):

    pdf_reader = PyPDF2.PdfReader(
        BytesIO(file_bytes)
    )

    extracted_text = ""

    for page in pdf_reader.pages:
        extracted_text += (
            page.extract_text() or ""
        )

    return extracted_text


def parse_docx(file_bytes):

    document = Document(
        BytesIO(file_bytes)
    )

    extracted_text = "\n".join(
        [
            paragraph.text
            for paragraph in document.paragraphs
        ]
    )

    return extracted_text


def parse_txt(file_bytes):

    return file_bytes.decode(
        "utf-8",
        errors="ignore"
    )


def parse_uploaded_file(
    file_name,
    file_bytes,
):

    file_name = file_name.lower()

    if file_name.endswith(".pdf"):
        return parse_pdf(file_bytes)

    if file_name.endswith(".docx"):
        return parse_docx(file_bytes)

    if file_name.endswith(".txt"):
        return parse_txt(file_bytes)

    raise ValueError(
        "Unsupported file format"
    )
