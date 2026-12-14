# CPython 3.15 Wheelhouse — Windows x64

**Status:** the nine additional wheel assets are published in the [CPython 3.15 Windows x64 Additional Wheels GitHub Release](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/python315-wheelhouse-2026.12.13). Archive integrity, CPython 3.15 Windows x64 tag compatibility, clean-environment dependency resolution, installation, import checks, and basic functional smoke tests completed on 2026-12-13. This is not a full upstream test suite or a security audit.

This is a community-maintained collection of binary Python distributions. It is not an official release of the upstream projects.

## Additional release candidates

These nine files are candidates for a separate GitHub Release. Their SHA-256 values are recorded exactly as reported by the local PowerShell audit.

| Distribution | Wheel tag | Size (bytes) | License metadata | License text in wheel |
|---|---|---:|---|---|
| chess 1.11.2 | py3-none-any | 147,915 | GPL-3.0-or-later | Yes |
| diskcache 5.6.3 | py3-none-any | 45,550 | Apache 2.0 | Yes, at `.dist-info/LICENSE` |
| feedgen 1.0.0 | py2-none-any; py3-none-any | 49,025 | BSD and LGPLv3+ | Yes, both notices |
| holehe 1.61 | py3-none-any | 126,052 | GPL-3.0 (PyPI project metadata and upstream repository) | No; accompanying text added at `licenses/GPL-3.0-holehe.txt` |
| inflate64 1.0.4 | cp315-cp315-win_amd64 | 36,120 | LGPL-2.1-or-later | Yes |
| llama_cpp_python 0.3.38 | py3-none-win_amd64 | 45,233,844 | MIT | Yes |
| outlines_core 0.2.14 | cp315-cp315-win_amd64 | 2,148,557 | Apache-2.0 | Yes |
| pybcj 1.0.8 | cp315-cp315-win_amd64 | 25,066 | LGPL-2.1-or-later | Yes |
| sgmllib3k 1.0.0 | py3-none-any | 6,116 | PSF-2 (Debian source copyright record; PyPI metadata/classifier says BSD License) | No; PSF-2 text supplied separately; discrepancy flagged |

The already-published `libtorrent 2.1.3` wheel is maintained in its own release and is not duplicated in this additional-assets release.

## SHA-256 manifest

```text
3032BA40D58B1DAD4ECB46178690F647710AF12A1F9CF64357696F1A542983AF  chess-1.11.2-py3-none-any.whl
5E31B2D5FBAD117CC363EBAF6B689474DB18A1F6438BC82358B024ABD4C2CA19  diskcache-5.6.3-py3-none-any.whl
528238D870551CE14ACE7D8CFB9A0F0FC0AFE289FEA782DC86A338D292491C1C  feedgen-1.0.0-py2.py3-none-any.whl
C3AF95BEA573BEE598F2B2D2536AB8A0C6D167D795E4769997988A68BF06996A  holehe-1.61-py3-none-any.whl
4C1AFA9CE2A33787CCDC5275ECB6660D79668C26C3A4A4B3E1E1E01CE2BDCEFB  inflate64-1.0.4-cp315-cp315-win_amd64.whl
8FF57108F7D4F5FE52B5C258A845A351DB497F220F8257EEE75C6191F408A065  llama_cpp_python-0.3.38-py3-none-win_amd64.whl
137D5F8FF3210958F6238C0655912F76A7EC88D3C5FA1F76A55DBC0E457F6F8F  outlines_core-0.2.14-cp315-cp315-win_amd64.whl
3F1CCB533124AE4CBB43B020C618FF08AA635A62C1A9480C6B0E22F5A462203D  pybcj-1.0.8-cp315-cp315-win_amd64.whl
545B087838430CF3F5687CDB36DF125571D2F862AA876F7B45D9E606F9AF143E  sgmllib3k-1.0.0-py3-none-any.whl
```

## fastuuid 0.14.0 — locally verified candidate (not published)

| Property | Value |
|---|---|
| Wheel | `fastuuid-0.14.0-cp315-cp315-win_amd64.whl` |
| Platform / ABI | Windows x86-64 / CPython 3.15 standard ABI (`cp315`) |
| Size | 166,538 bytes |
| SHA-256 | `3384238AE4744A13220CD444B389762F9B412D7980B9C1DE97C7AB8D2EA48595` |
| Local verification | 98 pytest tests passed; wheel ZIP integrity check passed; installation/import passed |
| Publication | No GitHub Release asset or PyPI upload |

The wheel was built locally from upstream fastuuid 0.14.0 with PyO3 0.29.3 and the source compatibility changes described in the [build record](../releases/fastuuid-0.14.0-cp315-windows.md). The upstream classifiers stop at Python 3.14; this is a community adaptation tested on CPython 3.15.3, not a claim of upstream support. No free-threaded or non-Windows artifact is included.

## Package-specific license clarifications

- **PyClipper 1.4.0:** the Python/Cython wrapper is MIT-licensed, but embedded Clipper 6.4.2 core is under Boost Software License 1.0. Do not describe the package as MIT-only. The BSL-1.0 text is available at [licenses/BSL-1.0-Boost.txt](../licenses/BSL-1.0-Boost.txt).
- **LZ4 4.4.5:** python-lz4 binding code is BSD-3-Clause; bundled LZ4 C library is BSD-2-Clause. See [the separate BSD-2-Clause notice](../licenses/BSD-2-Clause-LZ4.txt).
- **sgmllib3k 1.0.0:** PyPI metadata says BSD License, but Debian's source copyright record assigns PSF-2 to all upstream files. This catalog follows PSF-2 conservatively and flags the discrepancy; see [the Debian copyright record](https://metadata.ftp-master.debian.org/changelogs/main/s/sgmllib3k/sgmllib3k_1.0.0-5_copyright).
- **feedgen 1.0.0:** upstream expressly offers a choice of its FreeBSD-style BSD license or LGPL-3.0-or-later; both notices are retained in the wheel.

## Package-specific notes

### llama_cpp_python 0.3.38

The wheel's size and SHA-256 match the Windows x64 asset published in the upstream `v0.3.38-vulkan` release. Its archive contains Vulkan-related GGML DLLs, including `ggml-vulkan.dll`. This file is therefore identified as an upstream binary asset mirrored in this collection, not as a build produced by this repository.

Upstream release: https://github.com/abetlen/llama-cpp-python/releases/tag/v0.3.38-vulkan

### holehe 1.61

The wheel does not contain a license file. PyPI identifies the project as GPLv3, and the upstream repository provides the GPL-3.0 license. The license text is supplied separately in this repository at `licenses/GPL-3.0-holehe.txt`.

PyPI release: https://pypi.org/project/holehe/1.61/  
Upstream source: https://github.com/megadose/holehe

### sgmllib3k 1.0.0

The wheel does not contain a license file. Although the wheel metadata and PyPI page say `BSD License`, Debian's source copyright record identifies the package files as derived from Python Software Foundation code and assigns `PSF-2`. This catalog follows the source copyright record and includes that text separately at `licenses/PSF-2.0-sgmllib3k.txt`. The inconsistent PyPI metadata is noted so users are not misled.

PyPI project: https://pypi.org/project/sgmllib3k/1.0.0/  
Debian copyright record: https://metadata.ftp-master.debian.org/changelogs/main/s/sgmllib3k/sgmllib3k_1.0.0-5_copyright

## License audit status

The package-level license review and unresolved redistribution items are tracked in [LICENSE_AUDIT.md](LICENSE_AUDIT.md). Open items include libtorrent MPL source snapshots and Microsoft runtime redistribution permission, the complete bundled-binary inventory for the mirrored llama-cpp-python Vulkan wheel, the transitive Rust crate license inventory for outlines-core, and the sgmllib3k metadata discrepancy.

## Verification performed

### Archive and resolver checks

For all ten unique wheel files (including the already-published libtorrent wheel):

- ZIP CRC check passed.
- Every file matched its wheel `RECORD` entry for hash and size.
- Wheel tags were accepted by CPython 3.15.3 Windows x64.
- A `pip install --dry-run --ignore-installed --only-binary=:all:` resolver run over all nine additional wheels completed with exit code 0.

### Clean-environment installation and import checks

All nine additional wheels and their resolved dependencies installed into a temporary CPython 3.15.3 virtual environment. `pip check` reported no broken requirements.

All nine top-level/package imports passed:

- `chess`
- `diskcache`
- `feedgen.feed`
- `holehe`
- `inflate64`
- `llama_cpp.llama_cpp`
- `outlines_core`
- `bcj`
- `sgmllib`

### Functional smoke tests

All nine package-level smoke checks passed:

- chess: created a board and played legal SAN moves.
- diskcache: wrote, read, and closed a temporary cache.
- feedgen: generated Atom XML and parsed it successfully.
- inflate64: compression/decompression round-trip returned the original bytes.
- pybcj: BCJ encode/decode round-trip returned the original bytes.
- sgmllib3k: parsed a simple SGML document.
- outlines_core: generated a regex from a JSON Schema containing a date field; the native extension was present in the installed package.
- holehe: package import passed. No live account-enumeration requests were run.
- llama_cpp_python: the Vulkan DLL loaded, llama backend initialized and shut down, and `llama_supports_gpu_offload()` returned true. The backend enumerated an NVIDIA GeForce RTX 3050 device on the test host.

### Remaining limitations

- No actual LLM model was loaded or used for inference; Vulkan backend initialization and GPU enumeration are not an end-to-end generation test.
- No live Holehe requests or external service integrations were tested.
- No full upstream unit-test suites were run for these nine packages.
- Broad Windows-version / GPU-driver compatibility and clean-machine reproducibility have not been established.
- The package import and smoke checks are a useful functional baseline, not a security audit.
- The llama-cpp-python wheel is an upstream binary asset mirrored here; it was not built by this repository.

Do not interpret archive integrity, dependency resolution, import checks, or smoke tests as proof that every feature works on every Windows 64-bit system.
