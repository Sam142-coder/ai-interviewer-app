from io import BytesIO

import pytest

from services.pdf_service import extract_resume_text


class UploadedFile:
    def __init__(self, content: bytes):
        self.content = content

    def getvalue(self) -> bytes:
        return self.content


def test_non_pdf_bytes_rejected():
    with pytest.raises(ValueError, match="not a valid PDF"):
        extract_resume_text(UploadedFile(b"not a pdf"))


def test_missing_upload_rejected():
    with pytest.raises(ValueError, match="Please upload"):
        extract_resume_text(None)


def test_empty_pdf_error():
    with pytest.raises(ValueError):
        extract_resume_text(UploadedFile(b"%PDF-not-a-real-file"))
