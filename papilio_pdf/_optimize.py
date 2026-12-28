from pathlib import Path

from papilio_files.diagnostics import translate
from papilio_files.paths import output
from papilio_files.tools.exceptions import ConversionExc


def optimize(
    source: str | Path,
    target: str | Path,
    *,
    dpi: int = 150,
    quality: int = 80,
    overwrite: bool = False,
) -> None:
    import pymupdf

    if dpi <= 0 or not 1 <= quality <= 100:
        raise ValueError("Invalid image quality or resolution")
    with (
        translate(
            ConversionExc, "optimize", OSError, ValueError, RuntimeError, pymupdf.FileDataError
        ),
        pymupdf.open(str(source)) as doc,
        output(target, overwrite) as temp,
    ):
        doc.rewrite_images(dpi_threshold=dpi + 1, dpi_target=dpi, quality=quality)
        doc.save(str(temp), garbage=4, deflate=True, use_objstms=1)


def linearize(source: str | Path, target: str | Path, *, overwrite: bool = False) -> None:
    import pikepdf

    with (
        translate(ConversionExc, "linearize", OSError, pikepdf.PdfError),
        pikepdf.open(source) as doc,
        output(target, overwrite) as temp,
    ):
        doc.save(temp, linearize=True)
