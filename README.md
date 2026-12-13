# Python 3.15 Wheelhouse

A curated collection of native Windows x64 wheels built and tested for CPython 3.15.

This repository documents package builds, binary artifacts, bundled dependencies, compatibility details, and verification results. The goal is to make selected Python packages available on CPython 3.15 when suitable upstream wheels are not yet available.

> **Status:** The libtorrent 2.1.3 / CPython 3.15 wheel is published as a stable GitHub Release. Its artifact checksum is verified; package and upstream test results are documented below and in [`docs/TEST_RESULTS.md`](docs/TEST_RESULTS.md).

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
| [libtorrent](https://github.com/arvidn/libtorrent) | 2.1.3 | `cp315` | `win_amd64` | Published stable release; 116 default B2 test targets passed |

Current verified libtorrent wheel: `libtorrent-2.1.3-cp315-cp315-win_amd64.whl` (9,122,142 bytes). SHA-256: `715DB20488464477EB55E2429A11259E41F74E2E4EE6186751A3412E0B388ABC`.

The libtorrent wheel is built from the original libtorrent 2.1.3 C++ source and its Python bindings. It is not a replacement implementation. The published license-annotated wheel contains 12 PEP 639 `License-File` entries; its native extension and bundled runtime payload were preserved byte-for-byte during license repackaging. The GitHub Release asset name, size, and SHA-256 match the locally verified wheel. GitHub currently reports this as a stable (non-pre-release) release.

## Additional CPython 3.15 wheel candidates

Nine additional wheel files have passed archive-level CRC and RECORD hash/size checks, and their wheel tags match the local CPython 3.15 Windows x64 environment. They are documented in [the additional wheelhouse catalog](docs/WHEELHOUSE_CPYTHON315_WIN_AMD64.md), including SHA-256 values and package-specific licensing notes. These additional assets have not yet been published as a GitHub Release; clean-environment dependency resolution, installation/import checks, and runtime tests remain pending.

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
