# Python 3.15 Wheelhouse

**Community-maintained CPython 3.15 wheels, build records, checksums, and verification results.**

This project collects and publishes Python wheels for CPython 3.15, including native extensions and platform-independent packages. It focuses on packages whose CPython 3.15 wheels are unavailable or difficult to obtain from upstream.

[**Browse downloadable wheels**](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases) · [Build records](releases/) · [Test results](docs/TEST_RESULTS.md) · [Report a problem](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/issues)

> **Current snapshot — 2026-12-14:** 13 package distributions are tracked in the catalog. The existing 38 wheel files remain attached across four published GitHub Releases; the fastuuid 0.14.0 CPython 3.15 Windows x64 wheel is documented as a locally verified candidate and has not been published. The inventory below distinguishes locally tested artifacts, CI-produced artifacts, and upstream binaries mirrored without modification.

## Start here

1. Open [GitHub Releases](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases).
2. Choose the wheel matching your Python version, ABI, operating system, and CPU architecture.
3. Download the wheel and, where supplied, verify its SHA-256 checksum against the release manifest.
4. Install the local file, for example:

   ```powershell
   py -3.15 -m pip install .\package-version-cp315-cp315-win_amd64.whl
   ```

A standard `cp315` wheel is for the regular CPython 3.15 build. A `cp315t` wheel targets the free-threaded CPython build. These are different ABIs and are not interchangeable. Always check the complete wheel tag before installing.

## What this project provides

- CPython 3.15 wheels for selected native and pure-Python packages.
- Build workflows and package-specific build notes.
- Platform and ABI information for each artifact.
- SHA-256 manifests for published release assets.
- Installation checks and functional smoke-test records, with limitations stated explicitly.

**This is an independent community project.** It is not an official release channel for CPython or the upstream package maintainers. A successful build or smoke test does not imply exhaustive testing of every API or environment. See the package-specific records before using an artifact in production.

## Scope

- CPython 3.15-compatible wheels, including native Windows x64 builds and pure-Python distributions.
- Original upstream implementations, including native C and C++ extensions where applicable.
- Build configuration and toolchain records.
- Documentation of bundled runtime dependencies.
- SHA-256 checksums for published wheel artifacts.
- Installation instructions and package-specific verification results.

Locally built wheels are community-maintained distributions. Any upstream binary mirrored without modification is identified as such. This repository is not an official release of the upstream projects.

## Package inventory

The table lists the twelve package distributions currently tracked by this wheelhouse. The nine additional wheel files are published as assets in the [CPython 3.15 Windows x64 Additional Wheels release](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/python315-wheelhouse-2026.12.13).

| Package | Version | Wheel tag | Artifact and verification status |
|---|---:|---|---|
| [libtorrent](https://github.com/arvidn/libtorrent) | 2.1.3 | `cp315-cp315-win_amd64` | [⬇ Download wheel](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/download/libtorrent-2.1.3-cp315-win_amd64/libtorrent-2.1.3-cp315-cp315-win_amd64.whl) · Published stable release; native wheel verified; 116 default B2 test targets passed |
| [lz4](https://github.com/python-lz4/python-lz4) | 4.4.5 | `cp315-cp315-win_amd64`, `cp315t-cp315t-win_amd64` (plus win32 and ARM64 assets) | [⬇ Download CPython 3.15 x64](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/download/lz4-4.4.5-cp315-windows/lz4-4.4.5-cp315-cp315-win_amd64.whl) · [⬇ Download free-threaded x64](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/download/lz4-4.4.5-cp315-windows/lz4-4.4.5-cp315-cp315t-win_amd64.whl) · Published stable release; CPython 3.15 x64 frame round-trip passed |
| [pyclipper](https://github.com/fonttools/pyclipper) | 1.4.0 | `cp315` and `cp315t` (Windows, Linux, macOS targets) | [Actions artifacts](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49157523102) · Windows x64 standard wheel installed and polygon-intersection test passed; other platform wheels not locally verified |
| [chess](https://pypi.org/project/chess/) | 1.11.2 | `py3-none-any` | [Download wheel](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/download/python315-wheelhouse-2026.12.13/chess-1.11.2-py3-none-any.whl); functional smoke test passed |
| [diskcache](https://pypi.org/project/diskcache/) | 5.6.3 | `py3-none-any` | [Download wheel](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/download/python315-wheelhouse-2026.12.13/diskcache-5.6.3-py3-none-any.whl); functional smoke test passed |
| [feedgen](https://pypi.org/project/feedgen/) | 1.0.0 | `py2.py3-none-any` | [Download wheel](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/download/python315-wheelhouse-2026.12.13/feedgen-1.0.0-py2.py3-none-any.whl); Atom feed smoke test passed |
| [holehe](https://pypi.org/project/holehe/) | 1.61 | `py3-none-any` | [Download wheel](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/download/python315-wheelhouse-2026.12.13/holehe-1.61-py3-none-any.whl); import passed; no live account checks performed |
| [inflate64](https://pypi.org/project/inflate64/) | 1.0.4 | `cp315-cp315-win_amd64` | [Download wheel](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/download/python315-wheelhouse-2026.12.13/inflate64-1.0.4-cp315-cp315-win_amd64.whl); native round-trip passed |
| [llama-cpp-python](https://pypi.org/project/llama-cpp-python/) | 0.3.38 | `py3-none-win_amd64` | [Download wheel](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/download/python315-wheelhouse-2026.12.13/llama_cpp_python-0.3.38-py3-none-win_amd64.whl); upstream Vulkan wheel mirrored; backend detected RTX 3050; inference not tested |
| [outlines-core](https://pypi.org/project/outlines-core/) | 0.2.14 | `cp315-cp315-win_amd64` | [Download wheel](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/download/python315-wheelhouse-2026.12.13/outlines_core-0.2.14-cp315-cp315-win_amd64.whl); native extension and schema-to-regex test passed |
| [pybcj](https://pypi.org/project/pybcj/) | 1.0.8 | `cp315-cp315-win_amd64` | [Download wheel](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/download/python315-wheelhouse-2026.12.13/pybcj-1.0.8-cp315-cp315-win_amd64.whl); native BCJ round-trip passed |
| [sgmllib3k](https://pypi.org/project/sgmllib3k/) | 1.0.0 | `py3-none-any` | [Download wheel](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/download/python315-wheelhouse-2026.12.13/sgmllib3k-1.0.0-py3-none-any.whl); SGML parser smoke test passed |
| [fastuuid](https://github.com/fastuuid/fastuuid) | 0.14.0 | `cp315-cp315-win_amd64` | [Local build record](releases/fastuuid-0.14.0-cp315-windows.md); 98 pytest tests passed; not yet published |

## What the nine additional packages do

These descriptions explain the purpose of each additional distribution and the kinds of Python projects in which it can be useful.

### 1. [chess 1.11.2 — python-chess](https://python-chess.readthedocs.io/en/stable/)

A Python library for working with chess positions and games. It generates and validates legal moves, updates board state, detects game outcomes, and reads or writes PGN game records. It also provides interfaces for chess-engine communication through UCI and XBoard, opening-book access, endgame tablebases, and several chess variants.

**Typical use:** chess engines, move-analysis tools, PGN databases, training applications, and chess game viewers.

### 2. [diskcache 5.6.3](https://grantjenks.com/docs/diskcache/)

A persistent, disk-backed cache for Python. It stores key-value data beyond the lifetime of a process, using SQLite and the filesystem rather than keeping the entire cache only in RAM. The package provides cache interfaces including `Cache` and `FanoutCache`, with support for concurrent application workloads.

**Typical use:** caching expensive computations, API responses, downloaded metadata, and intermediate results in scripts or services.

### 3. [feedgen 1.0.0](https://feedgen.kiesow.be/)

A feed-generation library for creating RSS and Atom web feeds programmatically. It lets an application define feed metadata, add entries, set links and publication information, and serialize the result into a feed document. It also supports extensions, including podcast-related feed elements.

**Typical use:** publishing feeds for blogs, news aggregators, podcasts, changelogs, and automated content pipelines.

### 4. [holehe 1.61](https://github.com/megadose/holehe)

An OSINT utility that checks whether an email address appears to be registered with supported online services. It queries service-specific registration or account-recovery flows and reports the results in a structured form. Responses may be affected by service changes, rate limits, privacy protections, or network errors; a result is not definitive proof of account ownership.

**Typical use:** authorized digital-footprint checks and investigations where the email address may legitimately be examined. Use only with a lawful basis and respect the terms and privacy rules of the services queried.

### 5. [inflate64 1.0.4](https://inflate64.readthedocs.io/en/latest/)

A native Python extension that implements the Enhanced Deflate / Deflate64 compression format. It exposes `Deflater` and `Inflater` classes for compressing and decompressing data encoded with this format. It is distinct from ordinary zlib/Deflate and is useful when working with archives or data streams that specifically use Deflate64.

**Typical use:** archive readers, extraction utilities, and applications that need to process Deflate64-compressed content.

### 6. [llama-cpp-python 0.3.38](https://llama-cpp-python.readthedocs.io/en/stable/)

Python bindings for the native `llama.cpp` inference engine. They provide low- and high-level interfaces for loading compatible local language models, generating text, creating embeddings, and integrating inference into Python applications. The upstream project also provides an optional OpenAI-compatible HTTP server, function-calling interfaces, and multimodal capabilities where supported by the selected model and backend.

**Wheel note:** the Windows x64 wheel in this collection is the upstream Vulkan-enabled binary mirrored from the project's release; it is not built by this repository. On the test machine its Vulkan backend initialized and detected an NVIDIA RTX 3050. A model was not loaded and end-to-end inference was not tested.

**Typical use:** local LLM applications, offline text generation, embeddings, and local inference services.

### 7. [outlines-core 0.2.14](https://docs.rs/outlines-core/0.2.14/outlines_core/)

The native core component of Outlines' constrained-generation tooling. It can derive regular expressions from supported parts of a JSON Schema and combine a regex with a model vocabulary to build state-machine structures used to guide token generation. This helps applications constrain generated output to a desired structure, such as JSON matching a schema.

**Typical use:** structured LLM output, schema-constrained JSON generation, and token-level decoding constraints.

### 8. [pybcj 1.0.8](https://github.com/miurahr/pybcj)

Python bindings for BCJ (Branch-Call-Jump) filters used in compression pipelines. A BCJ filter transforms relative branch and call addresses in executable machine code so that repeated instruction patterns become easier for a compressor such as LZMA to identify. It is a preprocessing filter, not a standalone general-purpose archive format or replacement for the compressor.

**Typical use:** 7-Zip-style compression workflows and tools that process executable binaries before LZMA compression.

### 9. [sgmllib3k 1.0.0](https://pypi.org/project/sgmllib3k/)

A Python 3 port of the historical `sgmllib` standard-library module that was removed from Python 3. It provides the legacy `SGMLParser`-style interface for processing SGML-like markup and the subset of tag/entity syntax historically used by HTML-oriented applications. It is not a full general-purpose SGML parser.

**Maintenance note:** this is a compatibility package for older code. Its upstream port is described by downstream package records as a quick, unmaintained port, so it is best treated as a legacy dependency rather than a first choice for new parsing projects.

Wheel tags are shown as published in each wheel filename. `any` denotes a platform-independent wheel; `win_amd64` denotes Windows x86-64. The nine additional files have also passed archive CRC and RECORD checks, dependency resolution, clean-environment installation, and import checks. See the [complete catalog, SHA-256 values, licensing notes, and test scope](docs/WHEELHOUSE_CPYTHON315_WIN_AMD64.md).

Current verified libtorrent wheel: `libtorrent-2.1.3-cp315-cp315-win_amd64.whl` (9,122,142 bytes). SHA-256: `715DB20488464477EB55E2429A11259E41F74E2E4EE6186751A3412E0B388ABC`.

The libtorrent wheel is built from the original libtorrent 2.1.3 C++ source and its Python bindings. It is not a replacement implementation. The published license-annotated wheel contains 12 PEP 639 `License-File` entries; its native extension and bundled runtime payload were preserved byte-for-byte during license repackaging. The GitHub Release asset name, size, and SHA-256 match the locally verified wheel. GitHub currently reports this as a stable (non-pre-release) release.

## LZ4 4.4.5 / CPython 3.15

The LZ4 Windows wheel workflow is available at [`.github/workflows/lz4-cp315-windows-wheels.yml`](.github/workflows/lz4-cp315-windows-wheels.yml). It builds CPython 3.15 standard-GIL (`cp315`) and free-threaded (`cp315t`) wheels for Windows x64 and x86, with a separate Windows ARM64 build job.

The `lz4-4.4.5` build artifacts were generated by GitHub Actions. The standard x64 wheel, `lz4-4.4.5-cp315-cp315-win_amd64.whl`, was then installed on a Windows 11 x64 machine with CPython 3.15. Importing `lz4.frame` and a compression/decompression round trip both passed.

See [the LZ4 build and verification record](releases/lz4-4.4.5-cp315-windows.md) for the tested command and verification scope. This is a community-built wheel, not an official upstream binary release.

## PyClipper 1.4.0 / CPython 3.15

The [PyClipper workflow](.github/workflows/pyclipper-cp315-wheels.yml) completed successfully in [Actions run #49157523102](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49157523102). It produced CPython 3.15 standard and free-threaded wheel artifacts for the configured Windows, Linux, and macOS targets, plus a source distribution.

The standard Windows x64 wheel, `pyclipper-1.4.0-cp315-cp315-win_amd64.whl`, was installed on Windows 11 x64 using `py -3.15`. Import/version verification and a real polygon-intersection operation passed. This local test confirms that specific wheel only; other platform and free-threaded artifacts have not been independently installed on the maintainer's machine.

The Actions artifacts are temporary and expire on 2027-01-12. They are not permanent Release assets yet. See [the PyClipper build and verification record](releases/pyclipper-1.4.0-cp315.md) and [artifact ZIP SHA-256 manifest](releases/pyclipper-1.4.0-artifact-SHA256SUMS.txt). The recorded digests identify the ZIP artifacts, not the individual wheels.

## fastuuid 0.14.0 / CPython 3.15

The upstream fastuuid 0.14.0 release uses PyO3 0.26, which does not accept Python 3.15. A local adaptation updates PyO3 to 0.29.3 and adjusts the PyO3/UUID APIs. The resulting Windows x64 standard-ABI wheel was installed and tested on CPython 3.15.3; the complete test suite reported 98 passed. This is a community build, not an upstream release, and upstream classifiers still stop at Python 3.14.

- [Detailed build, adaptation, test, and limitation record](releases/fastuuid-0.14.0-cp315-windows.md)
- [Individual wheel SHA-256 manifest](releases/fastuuid-0.14.0-SHA256SUMS.txt)
- [BSD 3-Clause upstream license notice](licenses/BSD-3-Clause-fastuuid.txt)

The wheel is a local verification artifact only. No GitHub Release asset, PyPI upload, free-threaded wheel, or cross-platform build is claimed.

## Additional CPython 3.15 wheel release

Nine additional wheel files are published in the [CPython 3.15 Windows x64 Additional Wheels release](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/python315-wheelhouse-2026.12.13). They passed archive CRC and RECORD checks, CPython 3.15 tag validation, dependency resolution, temporary-environment installation, nine imports, and nine basic functional smoke tests. `pip check` reported no broken requirements. The llama.cpp Vulkan backend also initialized and detected the test host's RTX 3050. See [the additional wheelhouse catalog](docs/WHEELHOUSE_CPYTHON315_WIN_AMD64.md) for SHA-256 values, test scope, and licensing notes.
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

Compatibility reports, reproducibility improvements, build documentation, and well-supported package proposals are welcome. Please read the [contribution guidelines](CONTRIBUTING.md) before opening a pull request. For installation or runtime problems, use the [wheel compatibility issue form](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/issues/new?template=wheel-compatibility.yml) and include the exact Python version, ABI, architecture, wheel filename, SHA-256, and relevant error output.
