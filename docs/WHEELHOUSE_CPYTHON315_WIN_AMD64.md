# CPython 3.15 Wheelhouse — Windows x64

**Status:** archive-level verification completed on 2026-12-13. Dependency resolution, clean-environment installation, import tests, runtime tests, and security review are not claimed by this document.

This is a community-maintained collection of binary Python distributions. It is not an official release of the upstream projects.

## Additional release candidates

These nine files are candidates for a separate GitHub Release. Their SHA-256 values are recorded exactly as reported by the local PowerShell audit.

| Distribution | Wheel tag | Size (bytes) | License metadata | License text in wheel |
|---|---|---:|---|---|
| chess 1.11.2 | py3-none-any | 147,915 | GPL-3.0+ | Yes |
| diskcache 5.6.3 | py3-none-any | 45,550 | Apache 2.0 | Yes, at `.dist-info/LICENSE` |
| feedgen 1.0.0 | py2-none-any; py3-none-any | 49,025 | BSD and LGPLv3+ | Yes, both notices |
| holehe 1.61 | py3-none-any | 126,052 | GPL-3.0 (PyPI project metadata and upstream repository) | No; accompanying text added at `licenses/GPL-3.0-holehe.txt` |
| inflate64 1.0.4 | cp315-cp315-win_amd64 | 36,120 | LGPL-2.1-or-later | Yes |
| llama_cpp_python 0.3.38 | py3-none-win_amd64 | 45,233,844 | MIT | Yes |
| outlines_core 0.2.14 | cp315-cp315-win_amd64 | 2,148,557 | Apache-2.0 | Yes |
| pybcj 1.0.8 | cp315-cp315-win_amd64 | 25,066 | LGPL-2.1-or-later | Yes |
| sgmllib3k 1.0.0 | py3-none-any | 6,116 | PyPI metadata says BSD License | No |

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

## Package-specific notes

### llama_cpp_python 0.3.38

The wheel's size and SHA-256 match the Windows x64 asset published in the upstream `v0.3.38-vulkan` release. Its archive contains Vulkan-related GGML DLLs, including `ggml-vulkan.dll`. This file is therefore identified as an upstream binary asset mirrored in this collection, not as a build produced by this repository.

Upstream release: https://github.com/abetlen/llama-cpp-python/releases/tag/v0.3.38-vulkan

### holehe 1.61

The wheel does not contain a license file. PyPI identifies the project as GPLv3, and the upstream repository provides the GPL-3.0 license. The license text is supplied separately in this repository at `licenses/GPL-3.0-holehe.txt`.

PyPI release: https://pypi.org/project/holehe/1.61/  
Upstream source: https://github.com/megadose/holehe

### sgmllib3k 1.0.0

The wheel metadata and PyPI project page report BSD License, but the wheel has no bundled license file. Some downstream package records classify the project as PSF-2.0 while others retain BSD. This catalog preserves the PyPI metadata claim and flags the classification discrepancy; it does not independently resolve the underlying licensing question.

PyPI project: https://pypi.org/project/sgmllib3k/1.0.0/  
Fedora package record: https://packages.fedoraproject.org/pkgs/python-sgmllib3k/python3-sgmllib3k/

## Archive-level checks performed

The local audit reported for all ten unique wheel files (including the already-published libtorrent wheel):

- ZIP CRC check passed.
- Every listed file had a matching `RECORD` entry.
- Recorded SHA-256 hashes and file sizes matched the archive contents.
- Wheel tags were accepted by the local CPython 3.15 Windows x64 environment.

## Checks not yet claimed

- A clean-environment pip dependency-resolution dry run for the complete set.
- Installation and import tests for every package.
- Runtime tests of the native extensions and Vulkan backend.
- Broad Windows-version / GPU-driver compatibility.
- Independent provenance verification for locally built wheels other than the exact upstream llama-cpp-python asset.

Do not interpret archive integrity and compatible wheel tags as proof that every package or optional backend works on every Windows 64-bit system.
