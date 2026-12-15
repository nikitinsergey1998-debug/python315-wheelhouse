#!/usr/bin/env python3
"""Repackage verified LZ4 4.4.5 CPython 3.15 Windows wheels for PyPI.

The published distribution name is lz4-cp315; the import package remains lz4.
"""
from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import io
import sys
import zipfile
from email.parser import BytesParser
from pathlib import Path, PurePosixPath

VERSION = "4.4.5"
DIST = "lz4_cp315"
DIST_INFO = f"{DIST}-{VERSION}.dist-info"
DESCRIPTION = """# lz4-cp315

Community-built Windows wheels of **python-lz4 4.4.5** for **CPython 3.15**.

This distribution uses the PyPI name `lz4-cp315` to distinguish these CPython 3.15 builds from the upstream `lz4` project. The Python import package remains **`lz4`**.

## Supported interpreters and platforms

Six Windows wheels are provided:

- CPython 3.15 standard GIL ABI (`cp315`): Windows x86, x64, and ARM64.
- CPython 3.15 free-threaded ABI (`cp315t`): Windows x86, x64, and ARM64.

Use only the wheel matching your Python ABI and Windows architecture. The `cp315` and `cp315t` builds are not interchangeable. No Linux or macOS wheels are included.

## Installation

For a standard CPython 3.15 installation:

```powershell
py -3.15 -m pip install lz4-cp315==4.4.5
```

For a free-threaded CPython 3.15 installation, use that interpreter's pip:

```powershell
py -3.15t -m pip install lz4-cp315==4.4.5
```

If the upstream `lz4` distribution is already installed in the same environment, uninstall it before installing `lz4-cp315`. Both distributions provide the same `lz4` import package and should not be installed side by side.

## Quick verification

```python
import lz4
import lz4.frame

payload = b"CPython 3.15 LZ4 verification" * 1000
compressed = lz4.frame.compress(payload)
assert lz4.frame.decompress(compressed) == payload
print("LZ4", lz4.__version__, "compression round-trip: OK")
```

## Build and verification

The wheels were built from the upstream python-lz4 4.4.5 source distribution using the repository's GitHub Actions workflow and cibuildwheel. The standard CPython 3.15 x64 wheel was installed and tested on Windows 11 x64. The smoke test covered imports and frame compression/decompression; the build workflow also runs frame and block round-trip checks in its wheel test environments.

The PyPI repackaging process changes distribution metadata and wheel RECORD entries only. It does not rebuild or modify the native extension binaries. The source wheel SHA-256 values are pinned and checked before repackaging; ZIP integrity, metadata, license references, and RECORD hashes are validated. CI performs clean installation and runtime smoke tests before publication.

These checks are not an exhaustive audit of every API, ABI, architecture, or Windows configuration.

## Provenance and licensing

- Upstream project: [python-lz4](https://github.com/python-lz4/python-lz4)
- Upstream version: 4.4.5
- Build and release assets: [Python 3.15 Wheelhouse — LZ4 release](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/lz4-4.4.5-cp315-windows)
- Build record: [LZ4 CPython 3.15 Windows wheels](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/blob/main/releases/lz4-4.4.5-cp315-windows.md)
- Repository: [python315-wheelhouse](https://github.com/nikitinsergey1998-debug/python315-wheelhouse)

The python-lz4 bindings are distributed under BSD 3-Clause. The bundled LZ4 library is distributed under BSD 2-Clause. The corresponding notices are retained in the wheel; see the upstream project and repository license records for details.

This is an independent community compatibility distribution, not an official upstream PyPI release or an endorsement by the upstream maintainers. The files are provided "as is", without warranty.
"""

EXPECTED = {
    "lz4-4.4.5-cp315-cp315-win32.whl": "a54369afb8214f006394303493665b952ec7837a21169679752eeff0a6eec686",
    "lz4-4.4.5-cp315-cp315-win_amd64.whl": "ac8b0f6aab3d97270afb44426715b2f7e76484518e4e9574bdf14af1c62804f6",
    "lz4-4.4.5-cp315-cp315-win_arm64.whl": "3300ae45ac81b0e4d86bc39a29df0b3d6d1953049c4d1f960e8a40874479b039",
    "lz4-4.4.5-cp315-cp315t-win32.whl": "860ff5dd11a048f7bfddcf8d84c0c0070367afcfe4b3ce48f2fa4868c260f83f",
    "lz4-4.4.5-cp315-cp315t-win_amd64.whl": "08cd754ea3f599a4613a2e668946fe375543c336f5e8c7f3552c1781a6636d6d",
    "lz4-4.4.5-cp315-cp315t-win_arm64.whl": "b25f34c43e7afc9f51c0deed1dbd897bca180e1b7d988829fe9606244fda28dd",
}

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def record_hash(data: bytes) -> str:
    return "sha256=" + base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode("ascii")

def output_name(source_name: str) -> str:
    suffix = source_name.removeprefix("lz4-4.4.5-")
    return f"{DIST}-{VERSION}-{suffix}"

def repackage(source: Path, destination: Path) -> None:
    raw = source.read_bytes()
    expected_hash = EXPECTED.get(source.name)
    if expected_hash is None:
        raise SystemExit(f"Unexpected source wheel: {source.name}")
    if sha256(raw) != expected_hash:
        raise SystemExit(f"SHA-256 mismatch for {source.name}")

    with zipfile.ZipFile(io.BytesIO(raw)) as zin:
        bad = zin.testzip()
        if bad:
            raise SystemExit(f"Source wheel CRC failure: {bad}")
        names = zin.namelist()
        roots = {n.split("/", 1)[0] for n in names if ".dist-info/" in n}
        if len(roots) != 1:
            raise SystemExit(f"Expected one dist-info root, found {sorted(roots)}")
        old_dist = roots.pop()
        if not old_dist.startswith("lz4-4.4.5") or not old_dist.endswith(".dist-info"):
            raise SystemExit(f"Unexpected dist-info directory: {old_dist}")
        old_prefix = old_dist + "/"
        metadata_path = old_prefix + "METADATA"
        record_path = old_prefix + "RECORD"
        wheel_path = old_prefix + "WHEEL"
        if metadata_path not in names or record_path not in names or wheel_path not in names:
            raise SystemExit("Source wheel is missing METADATA, WHEEL, or RECORD")

        metadata_bytes = zin.read(metadata_path)
        metadata = BytesParser().parsebytes(metadata_bytes)
        if metadata.get("Name", "").lower().replace("_", "-") != "lz4" or metadata.get("Version") != VERSION:
            raise SystemExit(f"Unexpected source metadata: {metadata.get('Name')} {metadata.get('Version')}")
        if not any(n.startswith("lz4/") and n.endswith((".pyd", ".py")) for n in names):
            raise SystemExit("No lz4 package payload found")
        wheel_text = zin.read(wheel_path).decode("utf-8")
        expected_tag = source.name.removeprefix("lz4-4.4.5-").removesuffix(".whl")
        if not any(line == "Tag: " + expected_tag for line in wheel_text.splitlines()):
            raise SystemExit(f"WHEEL tag does not match source filename: {expected_tag}")

        lines = metadata_bytes.decode("utf-8").splitlines()
        try:
            separator = lines.index("")
        except ValueError:
            raise SystemExit("Malformed METADATA: missing header/body separator")
        header, body = lines[:separator], []
        name_count = version_count = 0
        content_type_count = 0
        for line in header:
            lower = line.lower()
            if lower.startswith("name:"):
                body.append("Name: lz4-cp315")
                name_count += 1
            elif lower.startswith("version:"):
                body.append(f"Version: {VERSION}")
                version_count += 1
            elif lower.startswith("description-content-type:"):
                body.append("Description-Content-Type: text/markdown; charset=UTF-8")
                content_type_count += 1
            else:
                body.append(line)
        if name_count != 1 or version_count != 1:
            raise SystemExit("Expected exactly one Name and Version header")
        if content_type_count == 0:
            body.append("Description-Content-Type: text/markdown; charset=UTF-8")
        elif content_type_count != 1:
            raise SystemExit("Multiple Description-Content-Type headers found")
        new_metadata = ("\n".join(body) + "\n\n" + DESCRIPTION.strip() + "\n").encode("utf-8")

        original = {n: zin.read(n) for n in names if n != record_path}
        rewritten = {}
        for name, data in original.items():
            if name == metadata_path:
                target = DIST_INFO + "/METADATA"
                data = new_metadata
            elif name.startswith(old_prefix):
                target = DIST_INFO + "/" + name[len(old_prefix):]
            else:
                target = name
            if target in rewritten:
                raise SystemExit(f"Archive member collision: {target}")
            rewritten[target] = data

        # Validate that every PEP 639 license reference still resolves after renaming.
        new_meta = BytesParser().parsebytes(new_metadata)
        for license_file in new_meta.get_all("License-File", []):
            rel = PurePosixPath(license_file.replace("\\", "/"))
            if rel.is_absolute() or ".." in rel.parts:
                raise SystemExit(f"Unsafe License-File path: {license_file}")
            member = DIST_INFO + "/licenses/" + rel.as_posix()
            if member not in rewritten:
                raise SystemExit(f"License-File reference has no archive member: {member}")

        record = io.StringIO(newline="")
        writer = csv.writer(record, lineterminator="\n")
        for name in sorted(rewritten):
            data = rewritten[name]
            writer.writerow((name, record_hash(data), str(len(data))))
        writer.writerow((DIST_INFO + "/RECORD", "", ""))
        rewritten[DIST_INFO + "/RECORD"] = record.getvalue().encode("utf-8")

        destination.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(destination, "w") as zout:
            for name in sorted(rewritten):
                info = zipfile.ZipInfo(name)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                zout.writestr(info, rewritten[name])

    # Read back and verify the final wheel's metadata and every RECORD entry.
    with zipfile.ZipFile(destination) as zout:
        if zout.testzip():
            raise SystemExit("Output wheel ZIP CRC check failed")
        meta = BytesParser().parsebytes(zout.read(DIST_INFO + "/METADATA"))
        if meta.get("Name") != "lz4-cp315" or meta.get("Version") != VERSION:
            raise SystemExit("Output distribution metadata check failed")
        if meta.get("Description-Content-Type", "").split(";", 1)[0].strip().lower() != "text/markdown":
            raise SystemExit("Markdown Description-Content-Type missing")
        if not meta.get_payload().startswith("# lz4-cp315"):
            raise SystemExit("Description body missing")
        rows = list(csv.reader(io.StringIO(zout.read(DIST_INFO + "/RECORD").decode("utf-8"))))
        record_map = {row[0]: row[1:] for row in rows}
        if set(record_map) != set(zout.namelist()):
            raise SystemExit("RECORD does not enumerate the complete wheel")
        for name in zout.namelist():
            if name == DIST_INFO + "/RECORD":
                if record_map[name] != ["", ""]:
                    raise SystemExit("Invalid RECORD self-entry")
            else:
                data = zout.read(name)
                if record_map[name] != [record_hash(data), str(len(data))]:
                    raise SystemExit(f"RECORD hash/size mismatch: {name}")

    print(f"PASS {source.name} -> {destination.name} ({destination.stat().st_size} bytes, sha256={sha256(destination.read_bytes())})")

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    sources = sorted(args.input_dir.glob("*.whl"))
    if {p.name for p in sources} != set(EXPECTED):
        missing = sorted(set(EXPECTED) - {p.name for p in sources})
        extra = sorted({p.name for p in sources} - set(EXPECTED))
        raise SystemExit(f"Expected exactly six pinned wheels; missing={missing}, extra={extra}")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for source in sources:
        target = args.output_dir / output_name(source.name)
        repackage(source, target)
    outputs = list(args.output_dir.glob("*.whl"))
    if len(outputs) != 6:
        raise SystemExit(f"Expected six output wheels, found {len(outputs)}")
    print("All six LZ4 wheels passed repackaging and integrity checks.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
