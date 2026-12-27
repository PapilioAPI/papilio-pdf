import pytest

from papilio_files.document import csv, docx, pptx, xlsx
from papilio_files.tools.exceptions import FilePropertyExc


def test_csv(tmp_path):
    path = tmp_path / "data.csv"
    csv.create(path, [["a", "b"], ["c", "d"]], delimiter=";")
    assert csv.dialect(path).delimiter == ";"
    assert list(csv.rows(path, delimiter=";", columns=2))[1] == ["c", "d"]
    with pytest.raises(FilePropertyExc):
        list(csv.rows(path, delimiter=";", columns=1))


def test_docx(tmp_path):
    pytest.importorskip("docx")
    path = tmp_path / "in.docx"
    docx.create(path, ["Hello {name}"])
    target = tmp_path / "out.docx"
    docx.replace(path, target, {"{name}": "Sam"})
    assert list(docx.paragraphs(target)) == ["Hello Sam"]


def test_pptx(tmp_path):
    pytest.importorskip("pptx")
    path = tmp_path / "in.pptx"
    pptx.create(path, [("Test", "Hello {name}")])
    target = tmp_path / "out.pptx"
    pptx.replace(path, target, {"{name}": "Sam"})
    assert "Hello Sam" in next(pptx.slides(target))


def test_xlsx(tmp_path):
    pytest.importorskip("openpyxl")
    path = tmp_path / "in.xlsx"
    xlsx.create(path, [[1]])
    target = tmp_path / "out.xlsx"
    with xlsx.edit(path, target) as book:
        book["Sheet"]["A1"] = 42
    assert next(xlsx.rows(target))[0] == 42


def test_edit_failure(tmp_path):
    pytest.importorskip("docx")
    path = tmp_path / "in.docx"
    target = tmp_path / "out.docx"
    docx.create(path, ["a"])
    with pytest.raises(RuntimeError), docx.edit(path, target):
        raise RuntimeError("cancelled")
    assert not target.exists()
