# Third-party notices — Python 3.15 Wheelhouse

This file records the upstream licenses and third-party components identified for the package distributions currently published or documented in this repository. It is a project-maintained inventory, not a legal opinion or a substitute for inspecting the exact bytes of every wheel.

The repository-level MIT license applies only to original project materials that the maintainer has the right to license. It does not relicense upstream packages, source code, binaries, or bundled dependencies.

## Package license inventory

| Distribution | Upstream version | Package / source license | Additional component licenses and notes |
|---|---:|---|---|
| libtorrent | 2.1.3 | BSD 3-Clause for core, with file-specific upstream notices | Boost Software License 1.0; MPL 2.0 (libdatachannel, libjuice); BSD 3-Clause (try_signal, libsrtp, usrsctp); MIT (plog); Mark Adler and Orson Peters permissive notices; Apache-2.0 (OpenSSL 4.1.1); Microsoft Visual C++ Runtime redistribution terms apply |
| lz4 | 4.4.5 | BSD 3-Clause for python-lz4 bindings | Bundled LZ4 C library is BSD 2-Clause; see licenses/BSD-2-Clause-LZ4.txt |
| pyclipper | 1.4.0 | MIT for Python/Cython wrapper | Embedded Clipper 6.4.2 core is Boost Software License 1.0; see licenses/BSL-1.0-Boost.txt |
| chess / python-chess | 1.11.2 | GPL-3.0-or-later | License text is present in the wheel |
| diskcache | 5.6.3 | Apache-2.0 | License text is present in the wheel |
| feedgen | 1.0.0 | FreeBSD-style BSD license OR LGPL-3.0-or-later | Upstream expressly offers either option; both notices are present in the wheel |
| holehe | 1.61 | GPL-3.0 | Wheel has no license file; repository supplies licenses/GPL-3.0-holehe.txt; source links below |
| inflate64 | 1.0.4 | LGPL-2.1-or-later | License text is present in the wheel; source distribution is available from PyPI |
| llama-cpp-python | 0.3.38 | MIT | llama.cpp components are also MIT; complete inventory of every binary bundled in the Vulkan asset is not yet established |
| outlines-core | 0.2.14 | Apache-2.0 | License text is present in the wheel; transitive Rust crate licenses are not yet fully inventoried |
| pybcj | 1.0.8 | LGPL-2.1-or-later | Contains code derived from p7zip; retain Hiroshi Miura and Igor Pavlov notices |
| sgmllib3k | 1.0.0 | PSF-2 according to Debian source copyright record | PyPI metadata says BSD License; conflicting indicators are flagged and PSF-2 text is preserved |
| fastuuid | 0.14.0 | BSD 3-Clause | Upstream notice preserved in `licenses/BSD-3-Clause-fastuuid.txt` and in the locally built wheel; transitive Rust dependency license inventory not yet completed |

## fastuuid 0.14.0 — local CPython 3.15 Windows x64 build

Upstream source: https://github.com/fastuuid/fastuuid/tree/0.14.0

The upstream `Cargo.toml` declares `license = "BSD3"`. The upstream BSD 3-Clause notice is preserved in `licenses/BSD-3-Clause-fastuuid.txt` and was found in the wheel at `.dist-info/licenses/LICENSE`. The wheel contains a CycloneDX SBOM, but the transitive Rust crate license inventory has not yet been independently reviewed. Do not treat the SBOM's presence as proof that every dependency's license obligations have been audited.

The local adaptation changes PyO3 from 0.26 to 0.29.3 and updates Rust API usage for Python 3.15 compatibility. The package's upstream version and license are unchanged. This record covers only the local Windows x64 `cp315` wheel; no `cp315t` or other platform artifact is claimed.

## libtorrent 2.1.3 — Windows x64 wheel

This section applies to libtorrent-2.1.3-cp315-cp315-win_amd64.whl, built from upstream libtorrent v2.1.3, commit 87b77c039e98200e0e7625ddc5bdc55b44c7f2c1.

| Component | Recorded version / source | License | Included text |
|---|---|---|---|
| libtorrent core | v2.1.3, commit 87b77c039e98200e0e7625ddc5bdc55b44c7f2c1 | BSD 3-Clause, with source-file-specific notices | licenses/BSD-3-Clause-libtorrent.txt and licenses/UPSTREAM-LICENSE-libtorrent.txt |
| Boost / Boost.Python | 1.92.0; Boost.Python linked statically | Boost Software License 1.0 | licenses/BSL-1.0-Boost.txt |
| puff decompression helper | Upstream libtorrent v2.1.3 | Mark Adler permissive license | licenses/Mark-Adler-puff.txt |
| Ed25519 implementation | Upstream libtorrent v2.1.3 | Orson Peters permissive license | licenses/Orson-Peters-ed25519.txt |
| try_signal | commit 105cce59972f925a33aa6b1c3109e4cd3caf583d | BSD 3-Clause | licenses/BSD-3-Clause-try_signal.txt |
| libdatachannel | commit 6c50b6d88fd691957f1d7df0d80875e9cd57606b | MPL-2.0 | licenses/MPL-2.0.txt |
| libjuice | commit 4fa015bb029c254443e01f1ead24360df40ceb2e | MPL-2.0 | licenses/MPL-2.0.txt |
| libsrtp | commit 24b3bf8f19b6f5ab4cd2bcceb4f4064efca86fd5 | BSD 3-Clause | licenses/BSD-3-Clause-libsrtp.txt |
| usrsctp | commit 6a768c4618ca2442cfda21064075f84ff94c1863 | BSD 3-Clause | licenses/BSD-3-Clause-usrsctp.txt |
| plog | commit 94899e0b926ac1b0f4750bfbd495167b4a6ae9ef | MIT | licenses/MIT-plog.txt |
| OpenSSL | 4.1.1 | Apache-2.0 | licenses/Apache-2.0-OpenSSL.txt |
| nlohmann/json | Checked out in build tree; linkage into wheel not established | MIT | licenses/MIT-nlohmann-json.txt; build-tree attribution only, not asserted as a wheel component |

The full upstream libtorrent LICENSE is preserved in licenses/UPSTREAM-LICENSE-libtorrent.txt. It contains file-specific notices and must not be interpreted as placing every file under BSD-3-Clause. Public-domain attributions in the upstream file include Steve Reid's SHA-1 implementation and SHA-256 code adapted from LibTomCrypt.

### MPL-2.0 source availability

WebTorrent was enabled in the build. Exact upstream source revisions:

- libdatachannel: https://github.com/paullouisageneau/libdatachannel/tree/6c50b6d88fd691957f1d7df0d80875e9cd57606b
- libjuice: https://github.com/paullouisageneau/libjuice/tree/4fa015bb029c254443e01f1ead24360df40ceb2e

MPL-2.0 Sections 3.1–3.2 require recipients of executable form to be told how to obtain the corresponding source code form by reasonable means in a timely manner. If covered files were modified, the modified files must also be made available under MPL-2.0. The current build record does not establish whether local modifications were made. The maintainer should provide the exact corresponding source snapshots and confirm whether any covered files were modified.

### OpenSSL

The wheel contains OpenSSL runtime DLLs libcrypto-4-x64 and libssl-4-x64 (with delvewheel renaming suffixes). OpenSSL 4.1.1 is distributed under Apache-2.0; its full license text is included above.

### Microsoft Visual C++ Runtime — unresolved permission check

The wheel contains two copies of msvcp140.dll. The build record says both were compared byte-for-byte with the Visual Studio 2022 x64 Redistributable file from VC\\Redist\\MSVC\\14.44.35112\\x64\\Microsoft.VC143.CRT, file version 14.44.35211.0. Recorded SHA-256:

**0F885B509A685D2BBFA652FED26B5FB31D88FBDAB0A978C641D1C7B8AA460AA9**

Technical identity does not prove redistribution permission. The publisher must confirm that the specific Visual Studio license used for the build permits this redistribution scenario and that all applicable exclusions and conditions are met. The DLL must remain unmodified.

Official references:
- https://learn.microsoft.com/visualstudio/releases/2022/redistribution
- https://learn.microsoft.com/en-us/cpp/windows/redistributing-visual-cpp-files

## Source locations for packages with copyleft obligations

- **holehe 1.61:** https://pypi.org/project/holehe/1.61/ and https://github.com/megadose/holehe. The wheel has no embedded license file; the GPL-3.0 text is supplied in this repository.
- **inflate64 1.0.4:** https://pypi.org/project/inflate64/1.0.4/ and https://github.com/miurahr/inflate64.
- **pybcj 1.0.8:** https://github.com/miurahr/pybcj; source is derived from p7zip and licensed LGPL-2.1-or-later.
- **python-chess 1.11.2:** https://pypi.org/project/chess/1.11.2/ and https://github.com/niklasf/python-chess. The wheel contains its GPL license text.
- **feedgen 1.0.0:** https://pypi.org/project/feedgen/1.0.0/. Upstream expressly offers BSD-style or LGPL-3.0-or-later licensing.

For LGPL distributions, keep the corresponding source available and preserve license/copyright notices. If a wheel or its native extension is modified, reassess applicable LGPL source, relinking, and replacement requirements before redistribution.

## Scope, limitations, and follow-up checks

1. This inventory covers the twelve distributions indexed in the repository and the libtorrent build dependencies documented above. It is not a complete software bill of materials for every transitive dependency or every DLL.
2. The llama-cpp-python Vulkan wheel is mirrored from an upstream release, not built here. Its top-level MIT license is verified, but every bundled Vulkan/backend binary still needs an exact component and license inventory before claiming complete third-party compliance.
3. outlines-core is Apache-2.0 at package level; transitive Rust crate license obligations are not yet fully inventoried.
4. sgmllib3k has conflicting license indicators: PyPI says BSD License, while Debian's source copyright file assigns PSF-2 to all upstream files. The catalog records PSF-2 conservatively and flags the discrepancy.
5. For the libtorrent wheel, exact MPL source snapshots and any local modifications must be confirmed, and the publisher's Microsoft Visual C++ Runtime redistribution rights must be checked.
6. Before publishing future wheels, inspect the exact wheel archive, METADATA, licenses directory, bundled native libraries, source revision, and build configuration. Do not infer complete compliance from a PyPI license classifier alone.

## Disclaimer

This document is a technical attribution and compliance checklist, not legal advice. It records public upstream license statements and the build evidence currently available in this repository. The publisher remains responsible for confirming the exact contents of each distributed artifact and satisfying all applicable license terms.
