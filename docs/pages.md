# PDF pages and editing

## PDF pages

~~~python
import papilio_pdf as pdf


def prepare(source, directory):
    pdf.select(source, directory / "selected.pdf", [2, 0])
    pdf.rotate(source, directory / "rotated.pdf", 90, pages=[0])
    return pdf.split(source, directory, every=10)
~~~

Page indices are zero-based. Split filenames start at 1. The output directory must
exist. Split checks output names first and publishes each completed file separately.
An error during a later write can leave earlier files in place. Use a private
temporary directory if the whole collection must stay invisible until success.

| Operation | Usage |
|---|---|
| Merge | `pdf.merge([a, b], target)` |
| Insert | `pdf.insert(source, target, other, at=1)` |
| Remove | `pdf.remove(source, target, pages=[0, 3])` |
| Crop in PDF points | `pdf.crop(source, target, (0, 0, 300, 400))` |
| Stamp or underlay | `pdf.watermark(source, target, stamp, over=False)` |
| Rasterize | `pdf.render(source, png, page=0, dpi=144)` |
| Deduplicate objects and compress content streams | `pdf.compress(source, target)` |
| Set document properties | `pdf.set_metadata(source, target, {"/Title": "Report"})` |
| Remove document properties and XMP | `pdf.clear_metadata(source, target)` |
| Add attachment | `pdf.attach(source, target, name, data)` |
| Add outline entries | `pdf.bookmarks(source, target, {"Intro": 0})` |
| Inspect or fill forms | `pdf.fields(source)`, `pdf.fill(source, target, values)` |
| Password protection | `pdf.encrypt(source, target, password)`, `pdf.decrypt(source, target, password)` |

Cropping changes the visible box. It leaves hidden content accessible. Removing
document properties is not redaction. Rewriting can invalidate existing signatures.
PDFium calls must be serialized by the caller when using threads.

## Extract without trusting embedded filenames

~~~python
from contextlib import closing
import papilio_pdf as pdf


def first_text(path, password=None):
    with closing(pdf.text(path, password=password)) as pages:
        return next(pages, "")
~~~

`pdf.images` and `pdf.links` yield a page index and bytes or a URI.
`pdf.attachments` yields a name and bytes. Treat these names and links as untrusted.
Image extraction can require the image extra. Rendering and embedded image extraction
are distinct operations. Scans require a separate OCR engine for text recognition.

## Editing and signing

Install pdf-edit for create, from_images, number_pages, tables, redact, optimize
and linearize. Page indices start at zero. Redaction removes page content in
the requested regions. Audit attachments, metadata and other pages separately.
For scanned documents install the render and ocr extras. Supply the directory containing
the language data yourself. No model is downloaded at runtime.

~~~python
import papilio_pdf as pdf
from papilio_documents import docx, xlsx

text = pdf.ocr("scan.pdf", page=0, language="eng", data_dir="/data/tessdata")
with docx.edit("template.docx", "letter.docx") as doc:
    doc.sections[0].header.paragraphs[0].text = "Review"
    doc.add_paragraph(text)
with xlsx.edit("template.xlsx", "report.xlsx") as book:
    book["Sheet"]["A1"] = text
~~~

Install sign to pass a configured pyHanko PdfSigner to pdf.sign or await
pdf.aio.sign. The caller selects the certificate, trust policy and timestamp
service. The async API awaits the signer. Local file I/O and PDF parsing
remain synchronous. Editing a signed file can invalidate its signatures.

Office edit contexts expose native python-docx, python-pptx and openpyxl
documents for tables, images, styles and supported charts. Output is published
on successful exit. Review documents containing features the native library
cannot round-trip. DOCX and PPTX replace only match within one run. CSV
supports dialect detection, iterative rows, column counts and creation.

With pyHanko 0.38.2 and cryptography 51.0.1, importing pyHanko's signer
emits a DSA deprecation warning even for RSA certificates. No signer is
loaded by the base package. Keep this warning visible when testing upgrades.
