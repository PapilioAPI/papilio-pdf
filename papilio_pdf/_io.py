from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path

from papilio_files.diagnostics import translate
from papilio_files.paths import output
from papilio_files.tools.exceptions import ConversionExc
from pypdf import PdfReader, PdfWriter
from pypdf.errors import PyPdfError


@contextmanager
def read(
    source: str | Path, operation: str, password: str | None = None
) -> Generator[PdfReader, None, None]:
    with (
        translate(ConversionExc, operation, PyPdfError, OSError, IndexError),
        Path(source).open("rb") as file,
    ):
        yield PdfReader(file, password=password)


@contextmanager
def edit(
    source: str | Path,
    target: str | Path,
    operation: str,
    overwrite: bool,
    password: str | None = None,
) -> Generator[PdfWriter, None, None]:
    with read(source, operation, password) as reader, output(target, overwrite) as temp:
        writer = PdfWriter(clone_from=reader)
        yield writer
        writer.write(temp)
