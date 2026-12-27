from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.errors import PyPdfError

from ..._internal._diagnostics import translate
from ..._internal._paths import output
from ...tools.exceptions import ConversionExc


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
