# Python 3.15 Wheelhouse

A curated collection of Python wheels for CPython 3.15, including native Windows x64 extensions and platform-independent packages.

This repository documents package builds, binary artifacts, bundled dependencies, compatibility details, and verification results. The goal is to make selected Python packages available on CPython 3.15 when suitable upstream wheels are not yet available.

> **Status:** The libtorrent 2.1.3 / CPython 3.15 wheel is published as a stable GitHub Release. Its artifact checksum is verified; package and upstream test results are documented below and in [`docs/TEST_RESULTS.md`](docs/TEST_RESULTS.md).

## Scope

- CPython 3.15-compatible wheels, including native Windows x64 builds and pure-Python distributions.
- Original upstream implementations, including native C and C++ extensions where applicable.
- Build configuration and toolchain records.
- Documentation of bundled runtime dependencies.
- SHA-256 checksums for published wheel artifacts.
- Installation instructions and package-specific verification results.

Locally built wheels are community-maintained distributions. Any upstream binary mirrored without modification is identified as such. This repository is not an official release of the upstream projects.

## Package inventory

The table lists the eleven package distributions currently tracked by this wheelhouse. The nine additional wheel files have been verified locally; their binary assets are **not yet attached to a published GitHub Release**. Their download status is therefore marked explicitly below.

| Package | Version | Wheel tag | Artifact and verification status |
|---|---:|---|---|
| [libtorrent](https://github.com/arvidn/libtorrent) | 2.1.3 | `cp315-cp315-win_amd64` | Published stable release; native wheel verified; 116 default B2 test targets passed |
| [lz4](https://github.com/python-lz4/python-lz4) | 4.4.5 | `cp315-cp315-win_amd64`, `cp315t-cp315t-win_amd64` (plus win32 and ARM64 assets) | Published stable release; CPython 3.15 x64 frame round-trip passed |
| [chess](https://pypi.org/project/chess/) | 1.11.2 | `py3-none-any` | Locally installed; legal chess moves and board-state smoke test passed; release asset pending |
| [diskcache](https://pypi.org/project/diskcache/) | 5.6.3 | `py3-none-any` | Locally installed; cache write/read/close smoke test passed; release asset pending |
| [feedgen](https://pypi.org/project/feedgen/) | 1.0.0 | `py2.py3-none-any` | Locally installed; Atom XML generation and parsing passed; release asset pending |
| [holehe](https://pypi.org/project/holehe/) | 1.61 | `py3-none-any` | Package import passed; no live account-enumeration requests performed; release asset pending |
| [inflate64](https://pypi.org/project/inflate64/) | 1.0.4 | `cp315-cp315-win_amd64` | Native compression/decompression round-trip passed; release asset pending |
| [llama-cpp-python](https://pypi.org/project/llama-cpp-python/) | 0.3.38 | `py3-none-win_amd64` | Upstream Vulkan-enabled Windows wheel mirrored; backend initialized and detected RTX 3050; no model inference test; release asset pending |
| [outlines-core](https://pypi.org/project/outlines-core/) | 0.2.14 | `cp315-cp315-win_amd64` | Native extension loaded; JSON Schema-to-regex smoke test passed; release asset pending |
| [pybcj](https://pypi.org/project/pybcj/) | 1.0.8 | `cp315-cp315-win_amd64` | Native BCJ encode/decode round-trip passed; release asset pending |
| [sgmllib3k](https://pypi.org/project/sgmllib3k/) | 1.0.0 | `py3-none-any` | SGML parser smoke test passed; release asset pending |

Wheel tags are shown as published in each wheel filename. `any` denotes a platform-independent wheel; `win_amd64` denotes Windows x86-64. The nine additional files have also passed archive CRC and RECORD checks, dependency resolution, clean-environment installation, and import checks. See the [complete catalog, SHA-256 values, licensing notes, and test scope](docs/WHEELHOUSE_CPYTHON315_WIN_AMD64.md).

Current verified libtorrent wheel: `libtorrent-2.1.3-cp315-cp315-win_amd64.whl` (9,122,142 bytes). SHA-256: `715DB20488464477EB55E2429A11259E41F74E2E4EE6186751A3412E0B388ABC`.

The libtorrent wheel is built from the original libtorrent 2.1.3 C++ source and its Python bindings. It is not a replacement implementation. The published license-annotated wheel contains 12 PEP 639 `License-File` entries; its native extension and bundled runtime payload were preserved byte-for-byte during license repackaging. The GitHub Release asset name, size, and SHA-256 match the locally verified wheel. GitHub currently reports this as a stable (non-pre-release) release.

## LZ4 4.4.5 / CPython 3.15

The LZ4 Windows wheel workflow is available at [`.github/workflows/lz4-cp315-windows-wheels.yml`](.github/workflows/lz4-cp315-windows-wheels.yml). It builds CPython 3.15 standard-GIL (`cp315`) and free-threaded (`cp315t`) wheels for Windows x64 and x86, with a separate Windows ARM64 build job.

The `lz4-4.4.5` build artifacts were generated by GitHub Actions. The standard x64 wheel, `lz4-4.4.5-cp315-cp315-win_amd64.whl`, was then installed on a Windows 11 x64 machine with CPython 3.15. Importing `lz4.frame` and a compression/decompression round trip both passed.

See [the LZ4 build and verification record](releases/lz4-4.4.5-cp315-windows.md) for the tested command and verification scope. This is a community-built wheel, not an official upstream binary release.

## Additional CPython 3.15 wheel release

Nine additional wheel files passed archive CRC and RECORD checks, CPython 3.15 tag validation, dependency resolution, temporary-environment installation, nine imports, and nine basic functional smoke tests. `pip check` reported no broken requirements. The llama.cpp Vulkan backend also initialized and detected the test host's RTX 3050. These assets are documented in [the additional wheelhouse catalog](docs/WHEELHOUSE_CPYTHON315_WIN_AMD64.md), including SHA-256 values, test scope, and licensing notes. The binary assets themselves have not yet been uploaded to their separate GitHub Release.
Checksum file: [SHA256SUMS for the additional CPython 3.15 Windows x64 wheels](releases/SHA256SUMS-python315-win_amd64.txt).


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
| Wheel size | 9,122,142 bytes (published license-annotated wheel) |

The repaired wheel bundles the detected OpenSSL runtime libraries and Microsoft C++ runtime DLL. Windows system libraries and the Python runtime are not bundled.

### Verification performed

The published license-annotated wheel was installed in an isolated CPython 3.15 virtual environment and passed these package-level checks:

- Offline installation from the local wheel.
- Native extension import; runtime version reported as `2.1.3.0`.
- Session creation, pause, and resume.
- Magnet URI parsing.
- DHT startup and real `get_peers` request/reply activity (peer-count success was not asserted).
- `pip check` reported no broken requirements.
- ZIP CRC, all 12 PEP 639 license paths, and all 26 `RECORD` entries (hashes and sizes) validated.

The upstream libtorrent test tree was also built and run on Windows x64 with WebTorrent, DHT, encryption, extensions, and OpenSSL enabled. The default B2 test set reported **116/116 test targets passed**, with **0 test errors** and **B2 exit code 0**. This is the default test set selected by B2; opt-in/explicit utility targets are not included in that count. Detailed results and scope limitations are in [`docs/TEST_RESULTS.md`](docs/TEST_RESULTS.md).

Additional integration checks using the installed wheel:

- A local TCP peer-to-peer transfer completed for a 2 MiB payload; the received file's SHA-256 matched the source.
- The external WebSocket tracker `wss://tracker.openwebtorrent.com` returned successful announce replies for v1 and v2 announces; it returned zero peers during that check.
- A two-session local-network WebTorrent/RTC transfer completed for a 2 MiB payload with a matching SHA-256. Peer connection alerts identified the connection as RTC. This confirms a local-network RTC path, not public-Internet NAT traversal.
- Upstream `test_rtc`, `test_webtorrent_transfer`, and `test_tracker` passed. The upstream WebTorrent transfer test uses a local signaling stand-in; it does not itself validate external WebSocket tracker signaling.

**UPnP test environment note:** Windows interface enumeration selected loopback on the first attempt. For the test run only, `test/test_upnp.cpp` was temporarily adjusted to exclude loopback and require an interface with a gateway; `test_upnp` then passed. The original upstream test source was restored afterwards. This was a test-harness-only adjustment and is not part of the wheel or production libtorrent code.

## Repository layout

The repository will grow as additional packages are added. The intended structure is:

```text
python315-wheelhouse/
├── README.md
├── THIRD_PARTY_NOTICES.md
├── docs/
│   ├── BUILDING.md
│   └── TEST_RESULTS.md
├── licenses/
│   └── component license texts and upstream notices
├── tools/
│   └── embed_wheel_licenses.py
└── releases/
    └── package-specific build notes and checksums
```

Binary wheels are distributed through GitHub Releases rather than committed directly to the source tree. The libtorrent 2.1.3 wheel is attached to a published stable GitHub Release. Microsoft Visual C++ Runtime redistribution remains subject to the publisher's applicable Visual Studio license; see the release notes and third-party notices.

## Third-party components and licensing

Each package and bundled dependency remains subject to its respective upstream license and applicable notice requirements. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for the pinned dependency revisions, license texts, source-code links, OpenSSL notice, and Microsoft Visual C++ Runtime redistribution reference.

Project names and trademarks are used only to identify the corresponding software. This repository is independently maintained and is not affiliated with or endorsed by the upstream projects.

## Disclaimer

The artifacts are provided "as is", without warranty of any kind. Review the relevant package release notes, license terms, and upstream documentation before using a wheel in production.

## Contributing

Compatibility reports, reproducibility improvements, build documentation, and well-supported package proposals are welcome. When reporting an issue, include the exact Python version, architecture, wheel filename, and relevant error output.
