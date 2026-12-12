# Python 3.15 Wheelhouse

A curated collection of native Windows x64 wheels built and tested for CPython 3.15.

This repository documents package builds, binary artifacts, bundled dependencies, compatibility details, and verification results. The goal is to make selected Python packages available on CPython 3.15 when suitable upstream wheels are not yet available.

> **Status:** Active development. Package availability and test coverage vary by release. Check the package-specific release notes before installation.

## Scope

- Native Windows x64 wheels targeting CPython 3.15.
- Original upstream implementations, including native C and C++ extensions where applicable.
- Build configuration and toolchain records.
- Documentation of bundled runtime dependencies.
- SHA-256 checksums for published wheel artifacts.
- Installation instructions and package-specific verification results.

These are community-built binary distributions. They are not official upstream releases unless explicitly stated.

## Available packages

| Package | Upstream version | Python ABI | Platform | Build status |
|---|---:|---|---|---|
| [libtorrent](https://github.com/arvidn/libtorrent) | 2.1.3 | `cp315` | `win_amd64` | License-annotated wheel candidate prepared; draft asset replacement pending |

Current verified libtorrent wheel: `libtorrent-2.1.3-cp315-cp315-win_amd64.whl` (9,122,142 bytes). SHA-256: `715DB20488464477EB55E2429A11259E41F74E2E4EE6186751A3412E0B388ABC`.

The libtorrent wheel is built from the original libtorrent 2.1.3 C++ source and its Python bindings. It is not a replacement implementation. The license-annotated candidate adds 12 PEP 639 `License-File` entries and preserves the native extension and DLL payload. The existing GitHub draft asset is still the earlier unannotated wheel and must be replaced before publication.

## Installing a wheel

Download the wheel matching your interpreter and platform from the relevant [GitHub Releases](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases), then install it with pip:

```powershell
python -m pip install .\package-version-cp315-cp315-win_amd64.whl
```

A `cp315-win_amd64` wheel requires 64-bit CPython 3.15 on Windows. Check your interpreter before installation:

```powershell
python -c "import sys, struct; print(sys.version); print(struct.calcsize('P') * 8)"
```

## Build and verification policy

Each package release should document, where applicable:

- Upstream project version and source revision.
- Python version, ABI, architecture, compiler, and build configuration.
- Bundled non-system DLL dependencies.
- Installation and import tests.
- Relevant API smoke tests and known limitations.
- Wheel filename, file size, and SHA-256 checksum.

A successful import or smoke test does not establish that every upstream API, feature, or runtime environment has been exhaustively tested. The scope and results of each test are stated in the corresponding release notes.

## Current libtorrent 2.1.3 build record

The following details apply to the locally built wheel prepared for the first package release:

| Item | Value |
|---|---|
| Upstream project | libtorrent |
| Upstream version | 2.1.3 |
| Python implementation | CPython |
| Python version / ABI | 3.15 / `cp315` |
| Target platform | Windows x86-64 |
| Compiler toolset | Microsoft Visual C++ 2022 (MSVC 14.44) |
| Boost | 1.92.0 |
| OpenSSL used for linking | 4.1.1 |
| Wheel filename | `libtorrent-2.1.3-cp315-cp315-win_amd64.whl` |
| Wheel size | 9,122,142 bytes (license-annotated candidate) |

The repaired wheel bundles the detected OpenSSL runtime libraries and Microsoft C++ runtime DLL. Windows system libraries and the Python runtime are not bundled.

### Verification performed

The installed wheel was tested in a separate CPython 3.15 virtual environment:

- Native extension import and version check (`2.1.3.0`).
- Import with the OpenSSL installation directory removed from `PATH`.
- Session creation, pause, and resume.
- Magnet URI parsing and generation.
- DHT enable/disable through session settings, allowing for asynchronous startup.
- Session state serialization and restoration.
- `pip check` reported no broken requirements.

These checks were run on the original binary before license repackaging; the native extension and DLL payloads were preserved unchanged. The repackaged wheel passed ZIP CRC, PEP 639 metadata/path, and full `RECORD` hash/size validation, but has not yet been imported on Windows after repackaging. These checks are not a complete upstream test-suite run. WebTorrent/WebRTC connectivity and full transfer interoperability have not yet been verified.

## Repository layout

The repository will grow as additional packages are added. The intended structure is:

```text
python315-wheelhouse/
├── README.md
├── THIRD_PARTY_NOTICES.md
├── docs/
│   └── BUILDING.md
├── licenses/
│   └── component license texts and upstream notices
├── tools/
│   └── embed_wheel_licenses.py
└── releases/
    └── package-specific build notes and checksums
```

Binary wheels are distributed through GitHub Releases rather than committed directly to the source tree. The current libtorrent release is still a draft; publish it only after the companion license materials and Microsoft runtime redistribution check are complete.

## Third-party components and licensing

Each package and bundled dependency remains subject to its respective upstream license and applicable notice requirements. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for the pinned dependency revisions, license texts, source-code links, OpenSSL notice, and Microsoft Visual C++ Runtime redistribution reference.

Project names and trademarks are used only to identify the corresponding software. This repository is independently maintained and is not affiliated with or endorsed by the upstream projects.

## Disclaimer

The artifacts are provided "as is", without warranty of any kind. Review the relevant package release notes, license terms, and upstream documentation before using a wheel in production.

## Contributing

Compatibility reports, reproducibility improvements, build documentation, and well-supported package proposals are welcome. When reporting an issue, include the exact Python version, architecture, wheel filename, and relevant error output.
