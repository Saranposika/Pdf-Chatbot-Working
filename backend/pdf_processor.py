import os
from typing import List
from PyPDF2 import PdfReader

class PDFProcessor:
    """Read and extract text from a PDF file."""

    def read_pdf(self, pdf_path: str) -> str:
        if not os.path.exists(pdf_path):
            raise FileNotFoundError('PDF file not found.')

        try:
            reader = PdfReader(pdf_path)
            pages: List[str] = []

            for page_number, page in enumerate(reader.pages):
                raw_text = page.extract_text()
                if raw_text:
                    clean_text = raw_text.strip()
                    if clean_text:
                        pages.append(clean_text)
                else:
                    pages.append('')

            return '\n\n'.join(pages).strip()
        except Exception as exc:
            raise RuntimeError(f'PDF extraction failed: {exc}')
