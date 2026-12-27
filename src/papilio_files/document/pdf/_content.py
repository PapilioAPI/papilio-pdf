from collections.abc import Mapping
from pathlib import Path

from ._io import edit


def set_metadata(
    source: str | Path, target: str | Path, values: Mapping[str, str], *, overwrite: bool = False
) -> None:
    with edit(source, target, "set_metadata", overwrite) as writer:
        writer.add_metadata(dict(values))


def clear_metadata(source: str | Path, target: str | Path, *, overwrite: bool = False) -> None:
    with edit(source, target, "clear_metadata", overwrite) as writer:
        writer.metadata = None
        writer.xmp_metadata = None


def attach(
    source: str | Path, target: str | Path, name: str, data: bytes, *, overwrite: bool = False
) -> None:
    with edit(source, target, "attach", overwrite) as writer:
        writer.add_attachment(name, data)


def bookmarks(
    source: str | Path, target: str | Path, titles: Mapping[str, int], *, overwrite: bool = False
) -> None:
    with edit(source, target, "bookmarks", overwrite) as writer:
        for title, index in titles.items():
            writer.add_outline_item(title=title, page_number=writer.pages[index])


def fill(
    source: str | Path, target: str | Path, values: Mapping[str, str], *, overwrite: bool = False
) -> None:
    with edit(source, target, "fill", overwrite) as writer:
        writer.update_page_form_field_values(None, values, auto_regenerate=False)


def compress(source: str | Path, target: str | Path, *, overwrite: bool = False) -> None:
    with edit(source, target, "compress", overwrite) as writer:
        for page in writer.pages:
            page.compress_content_streams()
        writer.compress_identical_objects()
