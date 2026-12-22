from io import BytesIO

from pypdf import PdfReader

MAX_PDF_BYTES = 5 * 1024 * 1024


def extract_resume_text(uploaded_file) -> str:
    if uploaded_file is None:
        raise ValueError("Please upload a PDF resume.")

    file_bytes = uploaded_file.getvalue()

    if len(file_bytes) > MAX_PDF_BYTES:
        raise ValueError("PDF exceeds the 5 MB upload limit.")

    if not file_bytes.startswith(b"%PDF"):
        raise ValueError("The uploaded file is not a valid PDF.")

    try:
        reader = PdfReader(BytesIO(file_bytes))
        if reader.is_encrypted:
            raise ValueError("Password-protected PDFs are not supported.")

        text = "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError("Could not read this PDF. Please try another file.") from exc

    if not text:
        raise ValueError(
            "No selectable text was found. The PDF may be scanned; "
            "the initial version supports text-based PDFs only."
        )

    return text
