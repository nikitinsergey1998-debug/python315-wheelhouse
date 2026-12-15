#!/usr/bin/env python3
"""Repackage the verified libtorrent wheel under the distinct PyPI name libtorrent-cp315."""
from __future__ import annotations
import argparse, base64, csv, hashlib, io, sys, zipfile
from email.parser import BytesParser
from pathlib import Path, PurePosixPath

SOURCE_WHEEL = "libtorrent-2.1.3-cp315-cp315-win_amd64.whl"
SOURCE_SHA256 = "715db20488464477eb55e2429a11259e41f74e2e4ee6186751a3412e0b388abc"
MSVCP_SHA256 = "0f885b509a685d2bbfa652fed26b5fb31d88fbdab0a978c641d1c7b8aa460aa9"
OUTPUT_VERSION = "2.1.3.post1"
NEW_DIST = f"libtorrent_cp315-{OUTPUT_VERSION}.dist-info"
NEW_WHEEL = f"libtorrent_cp315-{OUTPUT_VERSION}-cp315-cp315-win_amd64.whl"
PYPI_DESCRIPTION = """# libtorrent-cp315

A community-packaged Windows x64 build of **libtorrent 2.1.3** for **CPython 3.15**. It provides the native `libtorrent` Python module while using the distinct PyPI distribution name `libtorrent-cp315`.

> This is a Windows x86-64 wheel for standard CPython 3.15 (GIL build). It is not a universal wheel and does not support Linux, macOS, Windows ARM64, other Python versions, or the free-threaded `cp315t` ABI.

## Installation

```powershell
py -3.15 -m pip install libtorrent-cp315==2.1.3.post1
```

## Quick check

```python
import libtorrent as lt

print(lt.version)  # 2.1.3.0
session = lt.session()
```

The distribution is named `libtorrent-cp315` for package installation, but the Python import remains `import libtorrent`.

## Build and verification

The wheel is repackaged from the project’s verified libtorrent 2.1.3 CPython 3.15 Windows x64 release asset. The native extension itself is not rebuilt during repackaging. The release workflow verifies the source wheel SHA-256, archive integrity, license-file metadata, wheel RECORD hashes, and PyPI metadata. A Windows CPython 3.15 x64 job installs the resulting wheel, imports `libtorrent`, checks the runtime version, creates a session, pauses and resumes it, and runs `pip check`.

The upstream libtorrent 2.1.3 default B2 test set passed 116/116 targets in the documented Windows build. Additional focused tests covered tracker handling, RTC, WebTorrent, UPnP, and local peer transfers. These results do not establish compatibility across every Windows version or arbitrary public-Internet NAT/firewall configuration.

## Project links

- [Wheel build, release asset, and source verification](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/libtorrent-2.1.3-cp315-win_amd64)
- [Python 3.15 Wheelhouse repository](https://github.com/nikitinsergey1998-debug/python315-wheelhouse)
- [Upstream libtorrent project](https://github.com/arvidn/libtorrent)
- [Detailed test results](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/blob/main/docs/TEST_RESULTS.md)
- [Third-party notices and licensing](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/blob/main/THIRD_PARTY_NOTICES.md)

## License

The wheel contains libtorrent and third-party components distributed under their respective licenses. License texts and notices are included in the wheel where applicable. See the linked third-party notices and the license files in the distribution for details.
"""
MPL_NOTE = b"""MPL-2.0 CORRESPONDING SOURCE CODE

The wheel includes executable components built with these MPL-2.0 dependencies.
Corresponding source code forms are available at the exact upstream revisions:

libdatachannel:
https://github.com/paullouisageneau/libdatachannel/tree/6c50b6d88fd691957f1d7df0d80875e9cd57606b

libjuice:
https://github.com/paullouisageneau/libjuice/tree/4fa015bb029c254443e01f1ead24360df40ceb2e

The MPL-2.0 license text is included in this wheel. Under MPL-2.0 sections
3.1-3.2, recipients may obtain corresponding source code from these public
repositories. If any MPL-covered files were modified for this build, the
corresponding modified source files must also be made available under MPL-2.0.
The build record documents pinned revisions but does not independently prove
that no such modifications were made.
"""

def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def record_hash(data: bytes) -> str:
    return "sha256=" + base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode()

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, type=Path)
    ap.add_argument("--output-dir", required=True, type=Path)
    args = ap.parse_args()
    if args.input.name != SOURCE_WHEEL:
        raise SystemExit(f"Unexpected input filename: {args.input.name}")
    raw = args.input.read_bytes()
    if digest(raw) != SOURCE_SHA256:
        raise SystemExit("Input SHA-256 differs from the verified GitHub Release wheel.")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / NEW_WHEEL
    if output.exists():
        output.unlink()

    with zipfile.ZipFile(io.BytesIO(raw)) as zin:
        if zin.testzip():
            raise SystemExit("Input wheel ZIP CRC check failed.")
        names = zin.namelist()
        roots = {n.split("/", 1)[0] for n in names if ".dist-info/" in n}
        if len(roots) != 1:
            raise SystemExit(f"Expected one dist-info root, found {sorted(roots)}")
        old_dist = roots.pop()
        old_prefix = old_dist + "/"
        metadata_path, record_path = old_dist + "/METADATA", old_dist + "/RECORD"
        if metadata_path not in names or record_path not in names:
            raise SystemExit("Missing METADATA or RECORD.")
        metadata_bytes = zin.read(metadata_path)
        metadata = BytesParser().parsebytes(metadata_bytes)
        if metadata.get("Name", "").lower().replace("_", "-") != "libtorrent" or metadata.get("Version") != "2.1.3":
            raise SystemExit(f"Unexpected distribution metadata: {metadata.get('Name')} {metadata.get('Version')}")
        payload = {n: zin.read(n) for n in names}
        if not any(n.lower().endswith(".pyd") and "libtorrent" in n.lower() for n in names):
            raise SystemExit("Native libtorrent extension not found.")
        dlls = [n for n in names if PurePosixPath(n).name.lower() == "msvcp140.dll"]
        if len(dlls) != 2 or any(digest(payload[n]) != MSVCP_SHA256 for n in dlls):
            raise SystemExit("Bundled msvcp140.dll files failed identity/hash verification.")

        lines = metadata_bytes.decode("utf-8").splitlines()
        try:
            separator = lines.index("")
        except ValueError:
            raise SystemExit("Malformed METADATA: header/body separator is missing.")
        header_lines = lines[:separator]
        changed, out_lines = 0, []
        content_type_seen = False
        for line in header_lines:
            if line.lower().startswith("name:"):
                out_lines.append("Name: libtorrent-cp315")
                changed += 1
            elif line.lower().startswith("version:"):
                out_lines.append(f"Version: {OUTPUT_VERSION}")
            elif line.lower().startswith("description-content-type:"):
                out_lines.append("Description-Content-Type: text/markdown; charset=UTF-8")
                content_type_seen = True
            else:
                out_lines.append(line)
        if changed != 1:
            raise SystemExit(f"Expected one Name header, found {changed}")
        if not content_type_seen:
            out_lines.append("Description-Content-Type: text/markdown; charset=UTF-8")
        # PEP 639 License-File paths are relative to the .dist-info/licenses/
        # directory. Strip a redundant leading "licenses/" component so that
        # the metadata path resolves to the actual archive member.
        normalized_lines = []
        license_headers = 0
        for line in out_lines:
            if line.lower().startswith("license-file:"):
                value = line.split(":", 1)[1].strip().replace("\\", "/")
                while value.startswith("licenses/"):
                    value = value[len("licenses/"):]
                if not value or value.startswith("/") or ".." in PurePosixPath(value).parts:
                    raise SystemExit(f"Unsafe License-File metadata path: {value!r}")
                normalized_lines.append(f"License-File: {value}")
                license_headers += 1
            else:
                normalized_lines.append(line)
        if license_headers == 0:
            try:
                separator = normalized_lines.index("")
            except ValueError:
                raise SystemExit("Malformed METADATA header.")
            normalized_lines.insert(separator, "License-File: MPL_SOURCE_REFERENCES.txt")
        out_lines = normalized_lines
        new_metadata = ("\n".join(out_lines) + "\n\n" + PYPI_DESCRIPTION.strip() + "\n").encode("utf-8")

        new_payload = {}
        for name, data in payload.items():
            if name == record_path:
                continue
            if name == metadata_path:
                target, data = NEW_DIST + "/METADATA", new_metadata
            elif name.startswith(old_prefix):
                target = NEW_DIST + "/" + name[len(old_prefix):]
            else:
                target = name
            if target in new_payload:
                raise SystemExit(f"Archive path collision: {target}")
            new_payload[target] = data
        # Carry every upstream PEP 639 license file into the canonical
        # .dist-info/licenses/ directory. Some source wheels store these files
        # under a different internal prefix, so resolve by exact basename and
        # require a unique match rather than silently dropping license texts.
        for line in out_lines:
            if not line.lower().startswith("license-file:"):
                continue
            rel = line.split(":", 1)[1].strip().replace("\\", "/")
            target_rel = rel
            target_member = NEW_DIST + "/licenses/" + target_rel
            if target_member in new_payload:
                continue
            basename = PurePosixPath(target_rel).name
            matches = [
                (name, data) for name, data in payload.items()
                if PurePosixPath(name).name == basename
                and name != record_path
                and not name.endswith("/METADATA")
            ]
            if len(matches) != 1:
                raise SystemExit(
                    f"Cannot resolve License-File {rel!r}: "
                    f"expected one source file named {basename!r}, found {len(matches)}"
                )
            new_payload[target_member] = matches[0][1]

        mpl_path = NEW_DIST + "/licenses/MPL_SOURCE_REFERENCES.txt"
        new_payload[mpl_path] = MPL_NOTE

        rec = io.StringIO(newline="")
        writer = csv.writer(rec, lineterminator="\n")
        for name in sorted(new_payload):
            data = new_payload[name]
            writer.writerow((name, record_hash(data), str(len(data))))
        writer.writerow((NEW_DIST + "/RECORD", "", ""))
        new_payload[NEW_DIST + "/RECORD"] = rec.getvalue().encode()

        with zipfile.ZipFile(output, "w") as zout:
            for name in sorted(new_payload):
                info = zipfile.ZipInfo(name)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                zout.writestr(info, new_payload[name])

    with zipfile.ZipFile(output) as z:
        if z.testzip():
            raise SystemExit("Output wheel ZIP CRC check failed.")
        meta = BytesParser().parsebytes(z.read(NEW_DIST + "/METADATA"))
        if meta.get("Name") != "libtorrent-cp315" or meta.get("Version") != OUTPUT_VERSION:
            raise SystemExit("Output Name/Version check failed.")
        if meta.get("Description-Content-Type", "").split(";", 1)[0].strip().lower() != "text/markdown":
            raise SystemExit("Output Description-Content-Type header must explicitly declare text/markdown.")
        if meta.get_content_type() != "text/markdown" or not meta.get_payload().strip():
            raise SystemExit("Output Markdown description is missing or has the wrong content type.")
        if not meta.get_payload().startswith("# libtorrent-cp315"):
            raise SystemExit("Output description does not contain the expected project heading.")
        if not any(n.lower().endswith(".pyd") for n in z.namelist()):
            raise SystemExit("Native extension missing from output.")
        if z.read(mpl_path) != MPL_NOTE:
            raise SystemExit("MPL source notice missing or changed.")
        # Validate every PEP 639 License-File reference against its exact
        # .dist-info/licenses/ archive member before Twine/PyPI sees the wheel.
        for license_file in meta.get_all("License-File", []):
            license_path = PurePosixPath(license_file)
            if license_path.is_absolute() or ".." in license_path.parts:
                raise SystemExit(f"Unsafe License-File path: {license_file!r}")
            member = NEW_DIST + "/licenses/" + license_path.as_posix()
            if member not in z.namelist():
                raise SystemExit(f"License-File metadata entry has no matching archive member: {license_file} -> {member}")
        rows = list(csv.reader(io.StringIO(z.read(NEW_DIST + "/RECORD").decode())))
        record = {row[0]: row[1:] for row in rows}
        if len(record) != len(z.namelist()) or set(record) != set(z.namelist()):
            raise SystemExit("RECORD does not exactly enumerate wheel members.")
        for name in z.namelist():
            if name == NEW_DIST + "/RECORD":
                if record[name] != ["", ""]:
                    raise SystemExit("Invalid RECORD self-entry.")
            else:
                data = z.read(name)
                if record[name] != [record_hash(data), str(len(data))]:
                    raise SystemExit(f"RECORD check failed: {name}")
        for name in dlls:
            if digest(z.read(name)) != MSVCP_SHA256:
                raise SystemExit(f"Runtime DLL changed: {name}")

    print(f"Created: {output}")
    print(f"Size: {output.stat().st_size}")
    print(f"SHA-256: {digest(output.read_bytes())}")
    print("PASS: ZIP CRC, metadata, native extension, MPL source notice, RECORD, MSVC DLL identity.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
