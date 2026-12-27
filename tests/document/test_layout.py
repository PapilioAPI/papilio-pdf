import pytest

from papilio_files import metadata
from papilio_files.document import pdf

pytest.importorskip("pymupdf")


def test_redaction(tmp_path):
    source = tmp_path / "a.pdf"
    pdf.create(source, ["private", "public"])
    assert "private" in next(pdf.text(source))
    dest = tmp_path / "redacted.pdf"
    pdf.redact(source, dest, {0: [(0, 0, 300, 150)]})
    first, second = pdf.text(dest)
    assert "private" not in first
    assert "public" in second


def test_pdf_images(tmp_path):
    from PIL import Image

    image = tmp_path / "image.png"
    Image.new("RGB", (500, 500), "blue").save(image)
    source = tmp_path / "source.pdf"
    pdf.from_images([image], source, dpi=300)
    dest = tmp_path / "small.pdf"
    pdf.optimize(source, dest, dpi=120, quality=60)
    assert metadata.pdf(dest).pages == 1


def test_linearized(tmp_path):
    import pikepdf

    src = tmp_path / "a.pdf"
    pdf.create(src, ["test"])
    dest = tmp_path / "b.pdf"
    pdf.linearize(src, dest)
    with pikepdf.open(dest) as doc:
        assert doc.is_linearized
