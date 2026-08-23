import io
import re
from typing import Tuple, Optional
from pypdf import PdfReader
import docx

class DocumentParser:
    """
    Extracts plain text and structure from PDF, DOCX, and TXT files.
    Handles decoding and clean formatting.
    """

    @staticmethod
    def clean_text(text: str) -> str:
        """Clean and normalize extracted text."""
        if not text:
            return ""
        # Normalize non-breaking spaces and special unicode characters
        text = text.replace('\xa0', ' ').replace('\u200b', '')
        # Replace multiple spaces with a single space
        text = re.sub(r'[ \t]+', ' ', text)
        # Normalize excessive newlines (max 2 consecutive newlines)
        text = re.sub(r'\n{3,}', '\n\n', text)
        return text.strip()

    @classmethod
    def parse_pdf(cls, file_bytes: bytes) -> str:
        """Extract text from PDF byte stream."""
        try:
            reader = PdfReader(io.BytesIO(file_bytes))
            text_parts = []
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text_parts.append(extracted)
            full_text = "\n".join(text_parts)
            return cls.clean_text(full_text)
        except Exception as e:
            raise ValueError(f"Failed to extract text from PDF: {str(e)}")

    @classmethod
    def parse_docx(cls, file_bytes: bytes) -> str:
        """Extract text from DOCX byte stream."""
        try:
            doc = docx.Document(io.BytesIO(file_bytes))
            text_parts = []
            for para in doc.paragraphs:
                if para.text.strip():
                    text_parts.append(para.text)
            for table in doc.tables:
                for row in table.rows:
                    row_text = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                    if row_text:
                        text_parts.append(" | ".join(row_text))
            full_text = "\n".join(text_parts)
            return cls.clean_text(full_text)
        except Exception as e:
            raise ValueError(f"Failed to extract text from DOCX: {str(e)}")

    @classmethod
    def parse_txt(cls, file_bytes: bytes) -> str:
        """Extract text from plain text byte stream with encoding fallbacks."""
        encodings = ['utf-8', 'latin-1', 'cp1252', 'ascii']
        for enc in encodings:
            try:
                text = file_bytes.decode(enc)
                return cls.clean_text(text)
            except UnicodeDecodeError:
                continue
        return cls.clean_text(file_bytes.decode('utf-8', errors='ignore'))

    @classmethod
    def extract_text_from_file(cls, filename: str, content: bytes) -> str:
        """Route to appropriate parser based on file extension."""
        ext = filename.lower().split('.')[-1]
        if ext == 'pdf':
            return cls.parse_pdf(content)
        elif ext in ['docx', 'doc']:
            return cls.parse_docx(content)
        elif ext in ['txt', 'md', 'rtf']:
            return cls.parse_txt(content)
        else:
            # Fallback to plain text decode
            try:
                return cls.parse_txt(content)
            except Exception:
                raise ValueError(f"Unsupported file format: .{ext}. Please upload a PDF, DOCX, or TXT file.")
