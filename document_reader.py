import io
import zipfile
from xml.etree import ElementTree

import pymupdf as fitz


_WORD_NAMESPACE = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def extract_text(filename: str, file_bytes: bytes) -> str:
    extension = filename.rsplit(".", 1)[-1].lower()

    if extension == "txt":
        return file_bytes.decode("utf-8-sig")
    if extension == "pdf":
        try:
            with fitz.open(stream=file_bytes, filetype="pdf") as document:
                if document.is_encrypted:
                    raise ValueError("This PDF is password-protected. Upload an unlocked copy.")
                return "\n".join(page.get_text() for page in document)
        except fitz.FileDataError as error:
            raise ValueError("This PDF could not be opened. Check that it is valid and unlocked.") from error
    if extension == "docx":
        try:
            with zipfile.ZipFile(io.BytesIO(file_bytes)) as archive:
                document_xml = archive.read("word/document.xml")
            root = ElementTree.fromstring(document_xml)
        except (zipfile.BadZipFile, KeyError, ElementTree.ParseError) as error:
            raise ValueError("This DOCX file is invalid or damaged.") from error

        paragraphs = []
        for paragraph in root.iter(f"{_WORD_NAMESPACE}p"):
            text = "".join(node.text or "" for node in paragraph.iter(f"{_WORD_NAMESPACE}t"))
            if text.strip():
                paragraphs.append(text)
        return "\n".join(paragraphs)

    raise ValueError("Unsupported file type. Upload a PDF, DOCX, or TXT file.")
