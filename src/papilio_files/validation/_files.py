from pathlib import Path

from .. import metadata
from .._internal._diagnostics import translate
from ..tools.exceptions import FilePropertyExc, ValidationExc


def image(
    path: str | Path,
    *,
    min_width: int = 1,
    min_height: int = 1,
    max_width: int | None = None,
    max_height: int | None = None,
    max_frames: int | None = None,
    max_pixels: int | None = None,
    verify: bool = False,
) -> metadata.ImageInfo:
    result = metadata.image(path)
    for name, value, lower, upper in (
        ("width", result.width, min_width, max_width),
        ("height", result.height, min_height, max_height),
        ("frames", result.frames, 1, max_frames),
        ("pixels", result.width * result.height, 1, max_pixels),
    ):
        if value < lower:
            raise FilePropertyExc(name, value, lower)
        if upper is not None and value > upper:
            raise FilePropertyExc(name, value, upper)
    if verify:
        from PIL import Image

        with (
            translate(ValidationExc, "verify", OSError, SyntaxError, ValueError),
            Image.open(path) as src,
        ):
            src.verify()
        with (
            translate(ValidationExc, "decode", OSError, SyntaxError, ValueError, EOFError),
            Image.open(path) as src,
        ):
            for index in range(result.frames):
                src.seek(index)
                for name, value, limit in (
                    ("width", src.width, max_width),
                    ("height", src.height, max_height),
                    ("pixels", src.width * src.height, max_pixels),
                ):
                    if limit is not None and value > limit:
                        raise FilePropertyExc(name, value, limit)
                src.load()
    return result


def media(
    path: str | Path,
    *,
    max_duration: float | None = None,
    max_width: int | None = None,
    max_height: int | None = None,
    max_frames: int | None = None,
    codecs: tuple[str, ...] | None = None,
    verify: bool = False,
) -> metadata.MediaInfo:
    result = metadata.media(path)
    duration = result["format"]["duration"]
    if max_duration is not None and (duration is None or duration > max_duration):
        raise FilePropertyExc("duration", duration, max_duration)
    if not result["streams"]:
        raise ValidationExc(operation="empty_media")
    for track in result["streams"]:
        if codecs is not None and track["codec_name"] not in codecs:
            raise FilePropertyExc("codec", track["codec_name"], ",".join(codecs))
        if track["codec_type"] == "video":
            for key, value, limit in (
                ("width", track.get("width"), max_width),
                ("height", track.get("height"), max_height),
                ("frames", track["frames"], max_frames),
            ):
                if key == "frames" and value is None and verify:
                    continue
                if limit is not None and (value is None or value > limit):
                    raise FilePropertyExc(key, value, limit)
    if verify:
        verify_tracks(path, max_frames, max_width, max_height)
    return result


def verify_tracks(
    path: str | Path, max_frames: int | None, max_width: int | None, max_height: int | None
) -> None:
    from av import AudioFrame, VideoFrame
    from av.error import FFmpegError

    from .._internal._media import open_input

    with (
        translate(ValidationExc, "decode", FFmpegError, OSError, ValueError),
        open_input(path) as src,
    ):
        tracks = (*src.streams.video, *src.streams.audio)
        counts = dict.fromkeys((s.index for s in tracks), 0)
        for packet in src.demux(*tracks):
            if packet.is_corrupt:
                raise ValidationExc(operation="corrupt_packet")
            for frame in packet.decode():
                if not isinstance(frame, (AudioFrame, VideoFrame)) or frame.is_corrupt:
                    raise ValidationExc(operation="corrupt_frame")
                counts[packet.stream.index] += 1
                if isinstance(frame, VideoFrame):
                    for key, value, limit in (
                        ("frames", counts[packet.stream.index], max_frames),
                        ("width", frame.width, max_width),
                        ("height", frame.height, max_height),
                    ):
                        if limit is not None and value > limit:
                            raise FilePropertyExc(key, value, limit)
        if not all(counts.values()):
            raise ValidationExc(operation="empty_track")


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


def extension(path: str | Path, allowed: tuple[str, ...], *, verify: bool = False) -> None:
    from ..detection import matches

    suffix = Path(path).suffix.lower()
    if suffix not in allowed or (verify and not matches(path)):
        raise FilePropertyExc("extension", suffix, ",".join(allowed))
