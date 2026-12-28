from collections.abc import Generator, Iterable, Mapping
from pathlib import Path

from papilio_files.diagnostics import translate
from papilio_files.paths import output
from papilio_files.tools.exceptions import ConversionExc


def create(
    target: str | Path,
    pages: Iterable[str],
    *,
    font: str | Path | None = None,
    size: float = 12,
    overwrite: bool = False,
) -> None:
    import pymupdf

    with (
        translate(ConversionExc, "create", OSError, RuntimeError, ValueError),
        pymupdf.open() as doc,
        output(target, overwrite) as temp,
    ):
        for content in pages:
            page = doc.new_page()
            if font:
                page.insert_font(fontname="custom", fontfile=str(font))
            remaining = page.insert_textbox(
                (36, 36, page.rect.width - 36, page.rect.height - 36),
                content,
                fontname="custom" if font else "helv",
                fontsize=size,
            )
            if remaining < 0:
                raise ValueError("Text does not fit on page")
        doc.save(str(temp))


def from_images(
    sources: Iterable[str | Path], target: str | Path, *, dpi: int = 96, overwrite: bool = False
) -> None:
    import pymupdf

    if dpi <= 0:
        raise ValueError("Invalid DPI")
    with (
        translate(ConversionExc, "from_images", OSError, RuntimeError, ValueError),
        pymupdf.open() as doc,
        output(target, overwrite) as temp,
    ):
        for path in sources:
            from papilio_image.metadata import image

            info = image(path)
            page = doc.new_page(width=info.width * 72 / dpi, height=info.height * 72 / dpi)
            page.insert_image(page.rect, filename=str(path))
        doc.save(str(temp))


def number_pages(
    source: str | Path, target: str | Path, *, start: int = 1, overwrite: bool = False
) -> None:
    import pymupdf

    with (
        translate(ConversionExc, "page_numbers", OSError, RuntimeError, ValueError),
        pymupdf.open(str(source)) as doc,
        output(target, overwrite) as temp,
    ):
        for index, page in enumerate(doc.pages(), start):
            page.insert_text((page.rect.width / 2, page.rect.height - 18), str(index), fontsize=10)
        doc.save(str(temp))


def tables(source: str | Path) -> Generator[tuple[int, list[list[str | None]]], None, None]:
    import pymupdf

    with (
        translate(ConversionExc, "tables", OSError, RuntimeError, ValueError),
        pymupdf.open(str(source)) as doc,
    ):
        for index, page in enumerate(doc.pages()):
            for table in page.find_tables().tables:
                yield index, table.extract()


def redact(
    source: str | Path,
    target: str | Path,
    regions: Mapping[int, Iterable[tuple[float, float, float, float]]],
    *,
    overwrite: bool = False,
) -> None:
    """Remove page content in specified rectangles. This is not a document sanitizer."""
    import pymupdf

    with (
        translate(ConversionExc, "redact", OSError, RuntimeError, ValueError, IndexError),
        pymupdf.open(str(source)) as doc,
        output(target, overwrite) as temp,
    ):
        for index, boxes in regions.items():
            page = doc[index]
            for box in boxes:
                rect = pymupdf.Rect(box)
                if rect.is_empty or not page.rect.contains(rect):
                    raise ValueError("Invalid redaction rectangle")
                page.add_redact_annot(rect, fill=(0, 0, 0))
            if not page.apply_redactions(images=2, graphics=2, text=0):
                raise ValueError("No redactions applied")
        doc.save(str(temp), garbage=4, clean=True, deflate=True)
