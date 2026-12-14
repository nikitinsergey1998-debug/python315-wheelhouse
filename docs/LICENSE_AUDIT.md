# License audit — Python 3.15 Wheelhouse

**Audit date:** 2026-12-13  
**Scope:** all 13 distributions indexed or documented in the repository, plus documented bundled components of the libtorrent 2.1.3 Windows x64 wheel.  
**Method:** compare the repository's wheel metadata inspection with upstream project/PyPI license declarations, upstream source notices, and recorded build configuration. This is a technical audit, not a legal opinion.

## Executive summary

The repository MIT license applies only to original project materials. It does not apply to third-party wheels.

Several packages have additional or ambiguous license layers that must be shown separately:

- **LZ4:** python-lz4 bindings are BSD-3-Clause; bundled LZ4 C library is BSD-2-Clause.
- **PyClipper:** wrapper is MIT; embedded Clipper 6.4.2 core is Boost Software License 1.0.
- **sgmllib3k:** PyPI metadata says BSD License, while Debian's source copyright file assigns PSF-2 to all upstream files. We record PSF-2 conservatively and flag the conflict.
- **libtorrent:** native wheel includes BSD, BSL, MPL, MIT, permissive notices, OpenSSL Apache-2.0, and Microsoft runtime DLLs subject to separate redistribution terms.
- **llama-cpp-python and outlines-core:** top-level licenses are verified, but a complete inventory of every bundled/transitive native dependency has not been established.

## Package matrix

| Package | Version | Package license | Additional license layers | Audit status |
|---|---:|---|---|---|
| libtorrent | 2.1.3 | BSD-3-Clause core; file-specific upstream notices | Boost-1.0, MPL-2.0, BSD-3-Clause, MIT, Mark Adler, Orson Peters, Apache-2.0 OpenSSL; Microsoft VC++ runtime terms | **Conditional:** MPL source snapshots/modification status and MSVC redistribution permission remain open |
| lz4 | 4.4.5 | BSD-3-Clause (python-lz4) | BSD-2-Clause (bundled LZ4 C library) | **Artifact-level confirmation needed** |
| pyclipper | 1.4.0 | MIT (wrapper) | Boost Software License 1.0 (Clipper 6.4.2 core) | **Artifact-level confirmation needed** |
| chess | 1.11.2 | GPL-3.0-or-later | No additional bundled component identified in current record | **Package license verified** |
| diskcache | 5.6.3 | Apache-2.0 | No native bundled component identified | **Package license verified** |
| feedgen | 1.0.0 | FreeBSD-style BSD **or** LGPL-3.0-or-later | Upstream offers a choice; both notices retained | **Package license verified** |
| holehe | 1.61 | GPL-3.0 | Resolver dependencies are not asserted as bundled code | **Source/notice packaging review needed** |
| inflate64 | 1.0.4 | LGPL-2.1-or-later | Native extension; corresponding source available upstream | **Package license verified; preserve source access** |
| llama-cpp-python | 0.3.38 | MIT | llama.cpp is MIT; exact Vulkan/backend binary inventory incomplete | **Conditional: bundled binary SBOM incomplete** |
| outlines-core | 0.2.14 | Apache-2.0 | Native Rust extension; transitive crate licenses not fully inventoried | **Conditional: Cargo dependency inventory needed** |
| pybcj | 1.0.8 | LGPL-2.1-or-later | Derived p7zip code; retain Hiroshi Miura and Igor Pavlov notices | **Package license verified; preserve source access** |
| sgmllib3k | 1.0.0 | PSF-2 according to Debian source copyright record | PyPI metadata/classifier conflicts by saying BSD License | **Upstream metadata discrepancy unresolved** |
| fastuuid | 0.14.0 | BSD-3-Clause (upstream Cargo.toml declares `BSD3`) | Upstream license text is included in the wheel and preserved at `licenses/BSD-3-Clause-fastuuid.txt`; CycloneDX SBOM is present | **Package-level license identified; transitive dependency audit not completed** |

## fastuuid 0.14.0 — BSD-3-Clause

The upstream `fastuuid` 0.14.0 `Cargo.toml` declares `license = "BSD3"`, and the upstream `LICENSE` contains the BSD 3-Clause terms. The local wheel contains this notice under `.dist-info/licenses/LICENSE`; a copy is preserved in this repository at `licenses/BSD-3-Clause-fastuuid.txt`. The wheel also contains a CycloneDX SBOM. The SBOM's presence is not a completed license review of all transitive Rust crates or binary components; inspect the exact resolved dependency graph before claiming full dependency-license compliance. The legacy wheel `METADATA` `License:` field is empty, so the catalog relies on the upstream source declaration and included license text rather than that field.

## Important license interpretation

### Permissive licenses

MIT, BSD-2-Clause, BSD-3-Clause, Boost Software License 1.0, and Apache-2.0 generally permit redistribution and modification subject to their respective notice, attribution, patent, and other conditions. Preserve the correct notice for each component.

### Copyleft licenses

- **GPL-3.0-or-later / GPL-3.0:** retain the license and notices and meet applicable corresponding-source requirements when distributing covered software.
- **LGPL-2.1-or-later / LGPL-3.0-or-later:** retain notices and license texts and meet relevant source/relinking requirements for the covered library or extension.
- **MPL-2.0:** modified covered source files remain under MPL; recipients of executable form must be told how to obtain corresponding source code by reasonable means in a timely manner.

A successful wheel install or import does not establish license compliance.

## Required follow-up before claiming full compliance

1. Confirm that the libtorrent build's MPL-covered source trees are exactly the recorded upstream commits, determine whether local changes were made, and provide corresponding source snapshots.
2. Confirm that the Visual Studio license used for the build authorizes redistribution of the unmodified msvcp140.dll in this exact release scenario.
3. Inspect the exact LZ4 and PyClipper wheel archives and ensure both wrapper and embedded-library notices are included in distributed materials.
4. For the mirrored llama-cpp-python Vulkan wheel, enumerate exact bundled DLLs and licenses from the upstream release/build manifest.
5. Generate a Cargo dependency license inventory for outlines-core 0.2.14 from the exact source revision and Cargo.lock corresponding to the wheel.
6. Ask upstream sgmllib3k maintainers to clarify the BSD-vs-PSF-2 metadata conflict; until then, retain PSF-2 and do not silently replace it with a generic BSD label.

## Evidence and component details

See [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) for exact libtorrent component revisions, license texts, source links, and redistribution caveats.

Key upstream references:

- [python-chess 1.11.2](https://pypi.org/project/chess/1.11.2/)
- [DiskCache 5.6.3](https://pypi.org/project/diskcache/5.6.3/)
- [feedgen 1.0.0](https://pypi.org/project/feedgen/1.0.0/)
- [holehe 1.61](https://pypi.org/project/holehe/1.61/)
- [inflate64 1.0.4](https://pypi.org/project/inflate64/1.0.4/)
- [llama-cpp-python 0.3.38](https://pypi.org/project/llama-cpp-python/0.3.38/)
- [outlines-core 0.2.14](https://pypi.org/project/outlines-core/0.2.14/)
- [PyClipper licensing statement](https://github.com/fonttools/pyclipper/blob/main/README.rst)
- [python-lz4 licensing statement](https://github.com/python-lz4/python-lz4)
- [LZ4 library BSD-2-Clause license](https://github.com/lz4/lz4/blob/dev/lib/LICENSE)
- [pybcj license and source](https://github.com/miurahr/pybcj)
- [sgmllib3k PyPI metadata](https://pypi.org/project/sgmllib3k/1.0.0/)
- [Debian sgmllib3k copyright record](https://metadata.ftp-master.debian.org/changelogs/main/s/sgmllib3k/sgmllib3k_1.0.0-5_copyright)
- [Microsoft Visual C++ Redistributable guidance](https://learn.microsoft.com/visualstudio/releases/2022/redistribution)

