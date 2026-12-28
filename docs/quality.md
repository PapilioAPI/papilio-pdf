# PDF quality

## PDF

~~~python
import papilio_pdf as pdf

pdf.optimize("scan.pdf", "smaller.pdf", dpi=150, quality=80)
pdf.linearize("smaller.pdf", "web.pdf")
~~~

DPI controls downsampling of embedded images. Linearization prepares partial
access for clients that support byte ranges. Apply changes before signing.

## Optional engine licenses

The package source is MIT. Optional engines have independent licenses.
Review PyMuPDF (AGPL or commercial), Mutagen and Pedalboard (GPL), libvips
(LGPL), PyAV's linked FFmpeg libraries and selected codecs before distribution
or deployment. Installing all extras includes these engines.
