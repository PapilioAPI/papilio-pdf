import pytest
from papilio_files.tools.exceptions import ConversionExc, FilePropertyExc

from papilio_pdf import metadata, validation

pypdf = pytest.importorskip("pypdf")
pdf = pytest.importorskip("papilio_pdf")


@pytest.fixture
def src(tmp_path):
    path = tmp_path / "source.pdf"
    writer = pypdf.PdfWriter()
    for width in (72, 144, 216):
        writer.add_blank_page(width, 72)
    writer.write(path)
    return path


@pytest.fixture
def dest(tmp_path):
    return tmp_path / "output.pdf"


@pytest.mark.parametrize("operation", ["select", "split", "merge", "rotate"])
def test_invalid_pdf(src, dest, operation):
    src.write_bytes(b"%PDF-1.7\n")
    with pytest.raises(ConversionExc) as error:
        if operation == "select":
            pdf.select(src, dest, [0])
        elif operation == "split":
            pdf.split(src, dest.parent)
        elif operation == "merge":
            pdf.merge([src], dest)
        else:
            pdf.rotate(src, dest, 90)
    assert error.value.operation == operation
    assert not dest.exists()


def test_split_conflict(src, tmp_path):
    (tmp_path / "2.pdf").write_bytes(b"old")
    with pytest.raises(ConversionExc):
        pdf.split(src, tmp_path)
    assert not (tmp_path / "1.pdf").exists()


def test_split_groups(src, tmp_path):
    files = pdf.split(src, tmp_path, every=2)
    assert [metadata.pdf(f).pages for f in files] == [2, 1]


def test_reorder(src, dest):
    pdf.select(src, dest, [2, 0])
    assert [p.mediabox.width for p in pypdf.PdfReader(dest).pages] == [216, 72]


def test_rotate(src, dest):
    pdf.rotate(src, dest, 90, pages=[1])
    assert [p.rotation for p in pypdf.PdfReader(dest).pages] == [0, 90, 0]


def test_crop(src, dest):
    pdf.crop(src, dest, (0, 0, 20, 20))
    assert pypdf.PdfReader(dest).pages[1].cropbox.width == 20


def test_remove(src, dest):
    pdf.remove(src, dest, [0, 1])
    assert metadata.pdf(dest).pages == 1


def test_insert(src, dest):
    pdf.insert(src, dest, src, at=1)
    assert metadata.pdf(dest).pages == 6


def test_protection(src, dest, tmp_path):
    pdf.encrypt(src, dest, "password")
    assert metadata.pdf(dest).encrypted
    unlocked = tmp_path / "plain.pdf"
    with pytest.raises(ConversionExc):
        pdf.decrypt(dest, unlocked, "invalid")
    assert not unlocked.exists()
    pdf.decrypt(dest, unlocked, "password")
    assert metadata.pdf(unlocked).pages == 3


def test_properties(src, dest):
    pdf.set_metadata(src, dest, {"/Title": "book"})
    assert metadata.pdf(dest).title == "book"
    pdf.clear_metadata(dest, src, overwrite=True)
    assert metadata.pdf(src).title is None


def test_attachments(src, dest):
    pdf.attach(src, dest, "file.bin", b"data")
    assert list(pdf.attachments(dest)) == [("file.bin", b"data")]


def test_render(src, tmp_path):
    pytest.importorskip("pypdfium2")
    path = tmp_path / "page.png"
    pdf.render(src, path, page=1, dpi=72)
    from papilio_image.metadata import image as inspect_image
    assert inspect_image(path).width == 144


def test_page_limit(src):
    with pytest.raises(FilePropertyExc):
        validation.pdf(src, max_pages=2)


def test_bookmarks(src, dest):
    pdf.bookmarks(src, dest, {"chapter": 1})
    assert pypdf.PdfReader(dest).outline[0].title == "chapter"


def test_watermark(src, dest):
    pdf.watermark(src, dest, src)
    assert len(list(pdf.text(dest))) == 3


def test_compress(src, dest):
    pdf.compress(src, dest)
    assert metadata.pdf(dest).pages == 3
