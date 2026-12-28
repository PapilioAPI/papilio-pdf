# Papilio PDF guide

Extract content and attachments, edit pages, render previews, optimize documents and sign PDFs.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from papilio_pdf import create, text

with TemporaryDirectory() as folder:
    path = Path(folder) / "sample.pdf"
    create(path, ["Hello"])
    assert "Hello" in next(text(path))
```

## Guides

- [PDF pages and editing](pages.md)
- [PDF quality](quality.md)

## Optional dependencies

- `pdf-edit` — `papilio-image==0.1.0.dev0`, `pymupdf>=1.26,<3`, `pikepdf>=10,<11`, `Pillow>=11,<14`
- `sign` — `pyhanko>=0.33,<1`
- `render` — `papilio-image==0.1.0.dev0`, `pypdfium2>=4.30,<6`, `Pillow>=11,<14`
- `ocr` — `papilio-pdf[render]`, `tesserocr>=2.9,<3`
- `all` — `papilio-pdf[pdf-edit,render,ocr,sign]`
