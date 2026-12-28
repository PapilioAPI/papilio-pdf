from __future__ import annotations

from collections.abc import Generator
from contextlib import closing, contextmanager
from pathlib import Path
from typing import TYPE_CHECKING

from papilio_files.diagnostics import translate
from papilio_files.paths import output
from papilio_files.tools.exceptions import ConversionExc

if TYPE_CHECKING:
    from PIL.Image import Image


@contextmanager
def picture(
    source: str | Path, page: int, dpi: int, password: str | None
) -> Generator[Image, None, None]:
    import pypdfium2 as pdfium

    if dpi <= 0:
        raise ValueError("DPI must be positive")
    with (
        translate(ConversionExc, "render", OSError, pdfium.PdfiumError, IndexError),
        closing(pdfium.PdfDocument(source, password=password)) as doc,
        closing(doc[page]) as src,
        closing(src.render(scale=dpi / 72)) as bitmap,  # pyright: ignore[reportArgumentType] -- PDFium accepts fractional scale.
        bitmap.to_pil() as image,
    ):
        yield image


def render(
    source: str | Path,
    target: str | Path,
    *,
    page: int = 0,
    dpi: int = 144,
    password: str | None = None,
    overwrite: bool = False,
) -> None:
    with picture(source, page, dpi, password) as image, output(target, overwrite) as temp:
        image.save(temp)


def ocr(
    source: str | Path,
    *,
    language: str,
    data_dir: str | Path,
    page: int = 0,
    dpi: int = 300,
    password: str | None = None,
) -> str:
    """Render one page in memory and recognize it with a caller-provided language pack."""
    from tesserocr import PyTessBaseAPI

    with (
        translate(ConversionExc, "ocr", OSError, RuntimeError),
        picture(source, page, dpi, password) as image,
        PyTessBaseAPI(path=str(data_dir), lang=language) as engine,
    ):
        engine.SetImage(image)
        return engine.GetUTF8Text()
