import pytest

from papilio_files.document import docx, pptx, xlsx


def test_word(tmp_path):
    pytest.importorskip("docx")
    path = tmp_path / "doc.docx"
    docx.create(path, ["سلام", "World"], title="Header")
    assert list(docx.headings(path)) == [("Heading 1", "Header")]
    assert list(docx.paragraphs(path)) == ["Header", "سلام", "World"]


def test_sheet(tmp_path):
    pytest.importorskip("openpyxl")
    path = tmp_path / "data.xlsx"
    xlsx.create(path, [(1, "سلام"), (2, "ok")], sheet="Data")
    assert xlsx.sheets(path) == ["Data"]
    assert list(xlsx.rows(path, sheet="Data")) == [(1, "سلام"), (2, "ok")]
    xlsx.to_csv(path, tmp_path / "data.csv")
    assert (tmp_path / "data.csv").read_text() == "1,سلام\n2,ok\n"


def test_slides(tmp_path):
    pytest.importorskip("pptx")
    path = tmp_path / "deck.pptx"
    pptx.create(path, [("Welcome", "سلام")])
    assert list(pptx.slides(path)) == ["Welcome\nسلام"]
    assert list(pptx.notes(path)) == [""]
