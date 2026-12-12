#!/usr/bin/env python3
"""Embed this wheelhouse's third-party license materials in a libtorrent wheel.

The input wheel is never modified. A new wheel is written to --output-dir, its
.dist-info/METADATA is updated with PEP 639 License-File headers, and RECORD is
regenerated using SHA-256 hashes and URL-safe base64.

Run from the repository root:
    python tools/embed_wheel_licenses.py path\to\libtorrent-2.1.3-cp315-cp315-win_amd64.whl

Requires only the Python standard library.
"""
from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import io
import re
import sys
import zipfile
from pathlib import Path
from typing import Dict


def sha256_record(data: bytes) -> str:
    digest = hashlib.sha256(data).digest()
    encoded = base64.urlsafe_b64encode(digest).rstrip(b"=").decode("ascii")
    return f"sha256={encoded}"


def update_metadata(data: bytes, license_paths: list[str]) -> bytes:
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"METADATA is not valid UTF-8: {exc}") from exc

    # Normalize metadata line endings before locating the RFC 822 header/body boundary.
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    header, separator, body = text.partition("\n\n")
    if not separator:
        raise SystemExit("METADATA does not contain the required header/body separator.")

    lines = header.splitlines()
    metadata_version_index = next(
        (i for i, line in enumerate(lines) if line.lower().startswith("metadata-version:")),
        None,
    )
    if metadata_version_index is None:
        raise SystemExit("METADATA has no Metadata-Version field.")

    version_match = re.match(r"Metadata-Version:\s*(\d+)\.(\d+)", lines[metadata_version_index], re.I)
    if not version_match:
        raise SystemExit("Could not parse Metadata-Version in METADATA.")
    current_version = (int(version_match.group(1)), int(version_match.group(2)))
    if current_version < (2, 4):
        lines[metadata_version_index] = "Metadata-Version: 2.4"

    existing = {
        line.split(":", 1)[1].strip().replace("\\", "/")
        for line in lines
        if line.lower().startswith("license-file:")
    }
    for path in license_paths:
        if path not in existing:
            lines.append(f"License-File: {path}")

    return ("\n".join(lines) + "\n\n" + body).encode("utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wheel", type=Path, help="Existing libtorrent .whl file")
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Repository root (defaults to the parent of tools/)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Output directory (defaults to REPO_ROOT/dist-licensed)",
    )
    args = parser.parse_args()

    wheel_path = args.wheel.expanduser().resolve()
    repo_root = args.repo_root.expanduser().resolve()
    output_dir = (args.output_dir or (repo_root / "dist-licensed")).expanduser().resolve()
    notices_path = repo_root / "THIRD_PARTY_NOTICES.md"
    licenses_dir = repo_root / "licenses"

    if not wheel_path.is_file() or wheel_path.suffix.lower() != ".whl":
        raise SystemExit(f"Wheel not found or not a .whl file: {wheel_path}")
    if not notices_path.is_file() or not licenses_dir.is_dir():
        raise SystemExit(f"Expected THIRD_PARTY_NOTICES.md and licenses/ under {repo_root}")

    # The complete upstream aggregate LICENSE is retained in the source repository.
    # The wheel carries its applicable component notices separately; this avoids
    # duplicating platform-specific source-tree notices that are not runtime components.
    license_files = sorted(
        p for p in licenses_dir.iterdir()
        if p.is_file() and p.name != "UPSTREAM-LICENSE-libtorrent.txt"
    )
    if not license_files:
        raise SystemExit(f"No license text files found in {licenses_dir}")

    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / wheel_path.name
    if output_path.exists():
        raise SystemExit(f"Output already exists; refusing to overwrite: {output_path}")

    with zipfile.ZipFile(wheel_path, "r") as source:
        bad_member = source.testzip()
        if bad_member:
            raise SystemExit(f"Input wheel ZIP CRC check failed for: {bad_member}")

        names = [name for name in source.namelist() if not name.endswith("/")]
        dist_info_dirs = {
            name.split("/", 1)[0]
            for name in names
            if name.endswith(".dist-info/METADATA")
        }
        if len(dist_info_dirs) != 1:
            raise SystemExit(f"Expected exactly one .dist-info directory, found: {sorted(dist_info_dirs)}")
        dist_info = next(iter(dist_info_dirs))

        metadata_path = f"{dist_info}/METADATA"
        record_path = f"{dist_info}/RECORD"
        if metadata_path not in names or record_path not in names:
            raise SystemExit("Wheel is missing METADATA or RECORD.")

        if any(name.endswith((".jws", ".p7s")) for name in names):
            raise SystemExit("Wheel contains a signature file; re-signing is required after repackaging.")

        metadata_raw = source.read(metadata_path)
        metadata_text = metadata_raw.decode("utf-8", "replace")
        if not re.search(r"(?im)^Name:\s*libtorrent\s*$", metadata_text):
            raise SystemExit("Input wheel METADATA does not identify the package as 'libtorrent'.")
        if not re.search(r"(?im)^Version:\s*2\.1\.3\s*$", metadata_text):
            raise SystemExit("Input wheel METADATA is not version 2.1.3.")

        prefix = f"{dist_info}/licenses/"
        payload: Dict[str, bytes] = {}
        payload[f"{prefix}THIRD_PARTY_NOTICES.md"] = notices_path.read_bytes()
        for path in license_files:
            # PEP 639 requires License-File paths to be reproduced relative
            # to the .dist-info/licenses/ directory, preserving source-tree
            # subdirectories such as licenses/<filename>.
            relative_path = path.relative_to(repo_root).as_posix()
            payload[f"{prefix}{relative_path}"] = path.read_bytes()

        duplicate_paths = sorted(set(names).intersection(payload))
        if duplicate_paths:
            raise SystemExit(
                "The wheel already contains some target license paths; refusing to overwrite: "
                + ", ".join(duplicate_paths)
            )

        license_metadata_paths = [
            name[len(prefix):] for name in sorted(payload)
        ]
        metadata_new = update_metadata(metadata_raw, license_metadata_paths)

        contents: Dict[str, bytes] = {}
        for name in names:
            if name in (metadata_path, record_path):
                continue
            contents[name] = source.read(name)
        contents.update(payload)
        contents[metadata_path] = metadata_new

        record_buffer = io.StringIO(newline="")
        writer = csv.writer(record_buffer, lineterminator="\n")
        for name in sorted(contents):
            data = contents[name]
            writer.writerow((name, sha256_record(data), str(len(data))))
        writer.writerow((record_path, "", ""))
        record_bytes = record_buffer.getvalue().encode("utf-8")

        info_by_name = {item.filename: item for item in source.infolist() if not item.is_dir()}
        with zipfile.ZipFile(output_path, "w") as output:
            for name in sorted(contents):
                if name in info_by_name:
                    output.writestr(info_by_name[name], contents[name])
                else:
                    output.writestr(
                        name,
                        contents[name],
                        compress_type=zipfile.ZIP_DEFLATED,
                        compresslevel=9,
                    )
            output.writestr(
                record_path,
                record_bytes,
                compress_type=zipfile.ZIP_DEFLATED,
                compresslevel=9,
            )

    with zipfile.ZipFile(output_path, "r") as check:
        bad_member = check.testzip()
        if bad_member:
            output_path.unlink(missing_ok=True)
            raise SystemExit(f"Output wheel ZIP CRC check failed for: {bad_member}")
        record_lines = check.read(record_path).decode("utf-8").splitlines()
        if not any(line.startswith(f"{prefix}THIRD_PARTY_NOTICES.md,") for line in record_lines):
            output_path.unlink(missing_ok=True)
            raise SystemExit("Generated RECORD does not include THIRD_PARTY_NOTICES.md.")

    digest = hashlib.sha256(output_path.read_bytes()).hexdigest().upper()
    print(f"Created: {output_path}")
    print(f"Size:    {output_path.stat().st_size:,} bytes")
    print(f"SHA256:  {digest}")
    print("The original wheel was left unchanged.")
    print("Upload this new wheel in place of the old draft asset and update its release checksum.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, zipfile.BadZipFile, csv.Error) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
