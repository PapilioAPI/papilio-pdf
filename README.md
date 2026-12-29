<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio PDF">
  </picture>
  <h1>Papilio PDF</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Extract content and attachments, edit pages, render previews, optimize documents and sign PDFs.

Read and combine PDFs with the base install. Editing, rendering, signing and OCR have separate extras.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" "papilio-image @ git+https://github.com/PapilioAPI/papilio-image.git@main" ".[pdf-edit]"
```

For the example below • `pdf-edit`

Git installs the related packages from their main branches. Pin each reference to a commit for reproducible builds.

## Example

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

Example installation

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" ".[sign]"
```

## Related packages

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-docs`](https://github.com/PapilioAPI/papilio-docs) · [`papilio-image`](https://github.com/PapilioAPI/papilio-image) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-pdf/issues)
