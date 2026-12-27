from collections.abc import Generator
from pathlib import Path

from ._io import read


def text(source: str | Path, *, password: str | None = None) -> Generator[str, None, None]:
    with read(source, "text", password) as reader:
        for page in reader.pages:
            yield page.extract_text()


def images(
    source: str | Path, *, password: str | None = None
) -> Generator[tuple[int, bytes], None, None]:
    with read(source, "images", password) as reader:
        for index, page in enumerate(reader.pages):
            for image in page.images:
                if image.data is not None:
                    yield index, image.data


def attachments(
    source: str | Path, *, password: str | None = None
) -> Generator[tuple[str, bytes], None, None]:
    with read(source, "attachments", password) as reader:
        for name, entries in reader.attachments.items():
            for data in entries:
                yield name, data


def fields(source: str | Path, *, password: str | None = None) -> dict[str, str | None]:
    with read(source, "fields", password) as reader:
        return {
            key: None if field.value is None else str(field.value)
            for key, field in (reader.get_fields() or {}).items()
        }


def links(
    source: str | Path, *, password: str | None = None
) -> Generator[tuple[int, str], None, None]:
    with read(source, "links", password) as reader:
        for index, page in enumerate(reader.pages):
            for annotation in page.annotations or []:
                action = annotation.get_object().get("/A")
                if action and "/URI" in action:
                    yield index, str(action["/URI"])
