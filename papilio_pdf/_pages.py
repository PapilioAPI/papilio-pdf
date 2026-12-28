from collections.abc import Iterable
from pathlib import Path

from papilio_files.diagnostics import translate
from papilio_files.paths import output
from papilio_files.tools.exceptions import ConversionExc
from pypdf import PdfWriter
from pypdf.errors import PyPdfError
from pypdf.generic import RectangleObject

from ._io import edit, read


def merge(sources: Iterable[str | Path], target: str | Path, *, overwrite: bool = False) -> None:
    with translate(ConversionExc, "merge", OSError, PyPdfError), output(target, overwrite) as temp:
        writer = PdfWriter()
        for source in sources:
            writer.append(str(source))
        if not len(writer.pages):
            raise ValueError("Expected at least one PDF page")
        writer.write(temp)


def select(
    source: str | Path, target: str | Path, pages: Iterable[int], *, overwrite: bool = False
) -> None:
    with read(source, "select") as reader, output(target, overwrite) as temp:
        writer = PdfWriter()
        for index in pages:
            writer.add_page(reader.pages[index])
        writer.write(temp)


def remove(
    source: str | Path, target: str | Path, pages: Iterable[int], *, overwrite: bool = False
) -> None:
    with edit(source, target, "remove", overwrite) as writer:
        indices = sorted(set(pages), reverse=True)
        if indices and (indices[-1] < 0 or indices[0] >= len(writer.pages)):
            raise IndexError("Page outside document")
        for index in indices:
            writer.remove_page(index)


def insert(
    source: str | Path, target: str | Path, other: str | Path, *, at: int, overwrite: bool = False
) -> None:
    with edit(source, target, "insert", overwrite) as writer, read(other, "insert") as extra:
        if not 0 <= at <= len(writer.pages):
            raise IndexError("Invalid insertion point")
        for index, page in enumerate(extra.pages, at):
            writer.insert_page(page, index)


def rotate(
    source: str | Path,
    target: str | Path,
    degrees: int,
    *,
    pages: Iterable[int] | None = None,
    overwrite: bool = False,
) -> None:
    if degrees % 90:
        raise ValueError("Expected a multiple of 90")
    with edit(source, target, "rotate", overwrite) as writer:
        for i in range(len(writer.pages)) if pages is None else pages:
            writer.pages[i].rotate(degrees)


def crop(
    source: str | Path,
    target: str | Path,
    box: tuple[float, float, float, float],
    *,
    pages: Iterable[int] | None = None,
    overwrite: bool = False,
) -> None:
    """Set the visible crop box. Content outside the box remains in the PDF."""
    if box[0] >= box[2] or box[1] >= box[3]:
        raise ValueError("Invalid crop box")
    with edit(source, target, "crop", overwrite) as writer:
        for i in range(len(writer.pages)) if pages is None else pages:
            writer.pages[i].cropbox = RectangleObject(box)


def watermark(
    source: str | Path,
    target: str | Path,
    stamp: str | Path,
    *,
    over: bool = True,
    pages: Iterable[int] | None = None,
    overwrite: bool = False,
) -> None:
    with (
        read(stamp, "watermark") as overlay,
        edit(source, target, "watermark", overwrite) as writer,
    ):
        mark = overlay.pages[0]
        for i in range(len(writer.pages)) if pages is None else pages:
            writer.pages[i].merge_page(mark, over=over)


def split(
    source: str | Path, directory: str | Path, *, every: int = 1, overwrite: bool = False
) -> list[Path]:
    if every < 1:
        raise ValueError("Expected a positive page count")
    with read(source, "split") as reader:
        starts = range(0, len(reader.pages), every)
        paths = [Path(directory) / f"{index}.pdf" for index in range(1, len(starts) + 1)]
        if not overwrite and any(path.exists() or path.is_symlink() for path in paths):
            raise FileExistsError("Output already exists")
        if Path(source).resolve() in (path.resolve() for path in paths):
            raise ValueError("Output would replace source")
        for path, start in zip(paths, starts, strict=True):
            with output(path, overwrite) as temp:
                writer = PdfWriter()
                for index in range(start, min(start + every, len(reader.pages))):
                    writer.add_page(reader.pages[index])
                writer.write(temp)
    return paths
