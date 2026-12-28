from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class PDFInfo:
    pages: int | None
    encrypted: bool
    title: str | None
    author: str | None


def pdf(path: str | Path) -> PDFInfo:
    from papilio_files.diagnostics import translate
    from papilio_files.tools.exceptions import MetadataExc
    from pypdf import PdfReader
    from pypdf.errors import PyPdfError

    with translate(MetadataExc, "pdf", PyPdfError, OSError), Path(path).open("rb") as src:
        reader = PdfReader(src)
        if reader.is_encrypted:
            return PDFInfo(None, True, None, None)
        meta = reader.metadata
        return PDFInfo(
            len(reader.pages), False, meta.title if meta else None, meta.author if meta else None
        )
