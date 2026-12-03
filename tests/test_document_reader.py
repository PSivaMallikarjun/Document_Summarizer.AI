import io
import unittest
import zipfile

import pymupdf as fitz

from document_reader import extract_text


class ExtractTextTests(unittest.TestCase):
    def test_reads_utf8_text_with_bom(self):
        self.assertEqual(extract_text("notes.txt", "\ufeffHello".encode("utf-8")), "Hello")

    def test_reads_docx_paragraphs(self):
        document_xml = (
            '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            "<w:body><w:p><w:r><w:t>Document summary</w:t></w:r></w:p>"
            "<w:p><w:r><w:t>Second paragraph</w:t></w:r></w:p></w:body></w:document>"
        )
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as archive:
            archive.writestr("word/document.xml", document_xml)

        self.assertEqual(
            extract_text("report.docx", buffer.getvalue()),
            "Document summary\nSecond paragraph",
        )

    def test_reads_pdf_text(self):
        document = fitz.open()
        page = document.new_page()
        page.insert_text((72, 72), "A readable PDF document.")
        pdf_bytes = document.tobytes()
        document.close()

        self.assertIn("A readable PDF document.", extract_text("report.pdf", pdf_bytes))

    def test_rejects_unsupported_file_type(self):
        with self.assertRaisesRegex(ValueError, "Unsupported file type"):
            extract_text("report.rtf", b"content")

    def test_reports_damaged_docx(self):
        with self.assertRaisesRegex(ValueError, "DOCX file is invalid or damaged"):
            extract_text("broken.docx", b"not a zip file")


if __name__ == "__main__":
    unittest.main()
