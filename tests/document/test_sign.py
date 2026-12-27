from datetime import datetime, timedelta, timezone

import pytest

from papilio_files.document import pdf


@pytest.fixture
def signer(tmp_path):
    pytest.importorskip("pyhanko")
    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa
    from pyhanko.sign.signers import PdfSignatureMetadata, PdfSigner, SimpleSigner

    now = datetime.now(timezone.utc)
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    name = x509.Name([x509.NameAttribute(x509.NameOID.COMMON_NAME, "Test")])
    cert = (
        x509.CertificateBuilder()
        .subject_name(name)
        .issuer_name(name)
        .public_key(key.public_key())
        .serial_number(1)
        .not_valid_before(now - timedelta(days=1))
        .not_valid_after(now + timedelta(days=1))
        .sign(key, hashes.SHA256())
    )
    private = tmp_path / "key.pem"
    public = tmp_path / "cert.pem"
    private.write_bytes(
        key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        )
    )
    public.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    native = SimpleSigner.load(str(private), str(public))
    assert native is not None
    return PdfSigner(PdfSignatureMetadata(field_name="Approval"), native)


def verify(path):
    from pyhanko.pdf_utils.reader import PdfFileReader

    with path.open("rb") as stream:
        (signature,) = PdfFileReader(stream).embedded_signatures
        assert signature.field_name == "Approval"
        signature.compute_integrity_info()
        assert signature.summarise_integrity_info()["coverage"].name == "ENTIRE_FILE"


def test_sign(tmp_path, signer):
    pytest.importorskip("pymupdf")
    src = tmp_path / "in.pdf"
    dst = tmp_path / "out.pdf"
    pdf.create(src, ["Test"])
    pdf.sign(src, dst, signer)
    verify(dst)


@pytest.mark.anyio
async def test_async_sign(tmp_path, signer):
    pytest.importorskip("pymupdf")
    from papilio_files.document.pdf.aio import sign

    src = tmp_path / "in.pdf"
    dst = tmp_path / "out.pdf"
    pdf.create(src, ["Test"])
    await sign(src, dst, signer)
    verify(dst)
