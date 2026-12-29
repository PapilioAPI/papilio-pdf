<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio PDF">
  </picture>
  <h1>Papilio PDF</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-pdf/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-pdf/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-pdf?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-pdf/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-pdf/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-pdf/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-pdf/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-pdf/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-pdf/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-pdf/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-pdf/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Extract content and attachments, edit pages, render previews, optimize documents and sign PDFs.

Read and combine PDFs with the base install. Editing, rendering, signing and OCR have separate extras.

## Installation

```sh
python -m pip install "papilio-pdf[pdf-edit]"
```

## Quickstart

Create a PDF in a temporary directory, read back its first page and check the extracted text. No external PDF viewer is required.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from papilio_pdf import create, text

with TemporaryDirectory() as folder:
    path = Path(folder) / "sample.pdf"
    create(path, ["Hello"])
    assert "Hello" in next(text(path))
```

## Optional features

`pdf-edit`, `sign`, `render`, `ocr`, `all`

```sh
python -m pip install "papilio-pdf[sign]"
```

## Guides

- [PDF pages and editing](https://github.com/PapilioAPI/papilio-pdf/blob/main/docs/pages.md)
- [PDF quality](https://github.com/PapilioAPI/papilio-pdf/blob/main/docs/quality.md)

## Related packages

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-docs`](https://github.com/PapilioAPI/papilio-docs) · [`papilio-image`](https://github.com/PapilioAPI/papilio-image) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-pdf/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-pdf/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-pdf/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-pdf/blob/main/SECURITY.md)
