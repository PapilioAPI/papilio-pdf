# Papilio PDF architecture

Extract content and attachments, edit pages, render previews, optimize documents and sign PDFs.

## Usage boundary

Read and combine PDFs with the base install. Editing, rendering, signing and OCR have separate extras.

## Package boundary

The repository builds `papilio_pdf` from the directory of the same name at the repository root. Start at [the public API](papilio_pdf/__init__.py).

The package groups its public code under `aio`, `metadata.py`, `validation.py`.

## Family dependencies

```mermaid
graph LR
    papilio-pdf --> papilio-files
    papilio-pdf -. optional .-> papilio-image
```

## Import migration

This project owns the `document/pdf` functionality extracted from `papilio-files`. Import it through `papilio_pdf`. [See usage](docs/README.md).
