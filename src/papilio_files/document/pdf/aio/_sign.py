from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from papilio_files._internal._paths import output

if TYPE_CHECKING:
    from pyhanko.sign.signers import PdfSigner


async def sign(
    source: str | Path, target: str | Path, signer: PdfSigner, *, overwrite: bool = False
) -> None:
    from pyhanko.pdf_utils.incremental_writer import IncrementalPdfFileWriter

    with Path(source).open("rb") as src, output(target, overwrite) as temp, temp.open("w+b") as dst:
        writer = IncrementalPdfFileWriter(src)
        await signer.async_sign_pdf(writer, output=dst)
