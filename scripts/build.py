#!/usr/bin/env python3
"""Build a deterministic foobar2000 Mobile skin from the canonical source."""
import hashlib
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src" / "Xorsound-Dark"
DIST = ROOT / "dist"


def main():
    files = sorted(p for p in SOURCE.rglob("*") if p.is_file())
    texts = {}
    for path in files:
        if path.suffix == ".txt":
            data = path.read_bytes()
            if not data.startswith(b"\xff\xfe"):
                raise ValueError(f"{path.name}: expected UTF-16 LE with BOM")
            texts[path.name] = data.decode("utf-16")
    definition = texts["skindef.txt"]
    version = re.search(r"^version:\s*(\d+\.\d+\.\d+)$", definition, re.M).group(1)
    archive_root = "Xorsound-Dark-" + version.replace(".", "")
    for name, contents in texts.items():
        for asset in re.findall(r"[\w.-]+\.(?:png|txt)", contents):
            if not (SOURCE / asset).is_file():
                raise FileNotFoundError(f"{name}: {asset}")
    DIST.mkdir(exist_ok=True)
    artifact = DIST / f"Xorsound-Dark-v{version}.fbskin"
    with zipfile.ZipFile(artifact, "w", compression=zipfile.ZIP_STORED) as archive:
        for path in files:
            entry = zipfile.ZipInfo(f"{archive_root}/{path.relative_to(SOURCE).as_posix()}")
            archive.writestr(entry, path.read_bytes())
    with zipfile.ZipFile(artifact) as archive:
        if archive.testzip() is not None:
            raise ValueError("Invalid skin ZIP")
        assert len(archive.namelist()) == len(files)
        assert f"{archive_root}/skindef.txt" in archive.namelist()
    print(f"{artifact.relative_to(ROOT)} ({len(files)} files)")
    print("SHA-256:", hashlib.sha256(artifact.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
