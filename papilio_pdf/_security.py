from pathlib import Path

from ._io import edit


def encrypt(
    source: str | Path,
    target: str | Path,
    password: str,
    *,
    owner_password: str | None = None,
    overwrite: bool = False,
) -> None:
    if not password:
        raise ValueError("Empty password")
    with edit(source, target, "encrypt", overwrite) as writer:
        writer.encrypt(password, owner_password, algorithm="AES-256")


def decrypt(
    source: str | Path, target: str | Path, password: str, *, overwrite: bool = False
) -> None:
    with edit(source, target, "decrypt", overwrite, password):
        pass
