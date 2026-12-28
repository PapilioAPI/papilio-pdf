from pathlib import Path

from papilio_files.diagnostics import translate
from papilio_files.tools.exceptions import FilePropertyExc, ValidationExc

from . import metadata


def pdf(
    path: str | Path,
    *,
    max_pages: int | None = None,
    max_width: float | None = None,
    max_height: float | None = None,
    verify: bool = False,
) -> metadata.PDFInfo:
    result = metadata.pdf(path)
    if max_pages is not None and (result.pages is None or result.pages > max_pages):
        raise FilePropertyExc("pages", result.pages, max_pages)
    if verify or max_width is not None or max_height is not None:
        from pypdf import PdfReader
        from pypdf.errors import PyPdfError

        with (
            translate(ValidationExc, "pdf", PyPdfError, OSError, ValueError),
            Path(path).open("rb") as file,
        ):
            reader = PdfReader(file, strict=verify)
            for page in reader.pages:
                for key, value, limit in (
                    ("width", page.mediabox.width, max_width),
                    ("height", page.mediabox.height, max_height),
                ):
                    size = float(value) * float(page.user_unit)
                    if limit is not None and size > limit:
                        raise FilePropertyExc(key, size, limit)
                if verify:
                    page.get_contents()
    return result
