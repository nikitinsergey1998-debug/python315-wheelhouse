# Third-party notices — libtorrent 2.1.3 / CPython 3.15 / Windows x64

This notice applies to the community-built wheel:

`libtorrent-2.1.3-cp315-cp315-win_amd64.whl`

It records the components identified in the build configuration and the notices preserved from the upstream source tree. It is a technical attribution record, not a legal opinion.

## 1. Components used by the Windows x64 build

| Component | Version / pinned revision | License | License / notice file |
|---|---|---|---|
| libtorrent core | v2.1.3 — `87b77c039e98200e0e7625ddc5bdc55b44c7f2c1` | BSD 3-Clause | [BSD-3-Clause-libtorrent.txt](licenses/BSD-3-Clause-libtorrent.txt) |
| Boost / Boost.Python | 1.92.0; Boost.Python linked statically | Boost Software License 1.0 | [BSL-1.0-Boost.txt](licenses/BSL-1.0-Boost.txt) |
| puff decompression helper | Upstream libtorrent v2.1.3 source | Mark Adler permissive license | [Mark-Adler-puff.txt](licenses/Mark-Adler-puff.txt) |
| Ed25519 implementation | Upstream libtorrent v2.1.3 source | Orson Peters permissive license | [Orson-Peters-ed25519.txt](licenses/Orson-Peters-ed25519.txt) |
| try_signal | `105cce59972f925a33aa6b1c3109e4cd3caf583d` | BSD 3-Clause | [BSD-3-Clause-try_signal.txt](licenses/BSD-3-Clause-try_signal.txt) |
| libdatachannel | `6c50b6d88fd691957f1d7df0d80875e9cd57606b` | Mozilla Public License 2.0 | [MPL-2.0.txt](licenses/MPL-2.0.txt) |
| libjuice | `4fa015bb029c254443e01f1ead24360df40ceb2e` | Mozilla Public License 2.0 | [MPL-2.0.txt](licenses/MPL-2.0.txt) |
| libsrtp | `24b3bf8f19b6f5ab4cd2bcceb4f4064efca86fd5` | BSD 3-Clause | [BSD-3-Clause-libsrtp.txt](licenses/BSD-3-Clause-libsrtp.txt) |
| usrsctp | `6a768c4618ca2442cfda21064075f84ff94c1863` | BSD 3-Clause | [BSD-3-Clause-usrsctp.txt](licenses/BSD-3-Clause-usrsctp.txt) |
| plog | `94899e0b926ac1b0f4750bfbd495167b4a6ae9ef` | MIT | [MIT-plog.txt](licenses/MIT-plog.txt) |
| OpenSSL | 4.1.1 | Apache License 2.0 | [Apache-2.0-OpenSSL.txt](licenses/Apache-2.0-OpenSSL.txt) |
| Microsoft Visual C++ Runtime | MSVC 14.44 Redistributable; `msvcp140.dll` file version 14.44.35211.0 | Microsoft Visual Studio 2022 license terms / Distributable Code | See [Microsoft's Visual Studio 2022 redistribution list](https://learn.microsoft.com/visualstudio/releases/2022/redistribution) |

The complete upstream libtorrent `LICENSE` file is also preserved as [UPSTREAM-LICENSE-libtorrent.txt](licenses/UPSTREAM-LICENSE-libtorrent.txt). It contains source-file-specific notices in addition to the core library's BSD 3-Clause license; it must not be read as saying that every file in that upstream notice bundle is under BSD 3-Clause.

The libtorrent upstream notice identifies the Boost-licensed Python binding source, the Mark Adler puff helper, the Orson Peters Ed25519 implementation, and public-domain SHA-1 / SHA-256 code. The separately listed license files above make the two non-standard permissive notices easier to find.

### Platform-specific upstream source notice

The upstream `LICENSE` also preserves a file-specific Apple Public Source License 2.0 / University of California BSD notice for `include/libtorrent/_aux/route.h`. That notice is retained in the complete upstream license file for source-tree completeness. The recorded Windows x64 build target does not identify that platform-specific header as a separately linked component; do not infer from this notice that the header is part of the wheel's runtime payload.

## 2. MPL 2.0 source-code availability

The build enabled WebTorrent and used libdatachannel and libjuice. The exact source revisions are pinned here:

- [libdatachannel — exact commit](https://github.com/paullouisageneau/libdatachannel/tree/6c50b6d88fd691957f1d7df0d80875e9cd57606b)
- [libjuice — exact commit](https://github.com/paullouisageneau/libjuice/tree/4fa015bb029c254443e01f1ead24360df40ceb2e)

The full MPL 2.0 text is included in [MPL-2.0.txt](licenses/MPL-2.0.txt). Under MPL 2.0 Sections 3.1 and 3.2, recipients of the executable form must be informed how to obtain the corresponding Source Code Form by reasonable means in a timely manner, at a charge no more than the cost of distribution. If any covered files were modified for this build, those modified Source Code Form files must also be made available under MPL 2.0. The build record currently identifies upstream commits and does not document local modifications to these MPL components.

Keep the pinned source locations accessible and include this notice with the wheel. The GitHub source links are not a substitute for publishing any local modifications, should such modifications exist.

## 3. OpenSSL

The wheel contains these OpenSSL runtime DLLs:

- `libcrypto-4-x64.dll`
- `libssl-4-x64.dll`

OpenSSL 4.1.1 is distributed under Apache License 2.0. The complete license text is included in [Apache-2.0-OpenSSL.txt](licenses/Apache-2.0-OpenSSL.txt). The source reference is [OpenSSL 4.1.1](https://github.com/openssl/openssl/tree/openssl-4.1.1). The distribution must include a copy of the Apache 2.0 license and preserve any applicable upstream attribution notices.

## 4. Microsoft Visual C++ Runtime

The build record states that the wheel contains two byte-identical copies of `msvcp140.dll`: one beside the extension and one in `libtorrent.libs/`. Both were compared with the original file from:

`VC\\Redist\\MSVC\\14.44.35112\\x64\\Microsoft.VC143.CRT`

Recorded file version: `14.44.35211.0`.

Recorded SHA-256 of the original and packaged DLL:

`0F885B509A685D2BBFA652FED26B5FB31D88FBDAB0A978C641D1C7B8AA460AA9`

Microsoft's Visual Studio 2022 redistribution list permits a holder of a validly licensed copy to distribute unmodified files from `VC\\redist` and its subfolders with a program, subject to the applicable Visual Studio license terms and exclusions. The DLL must remain unmodified. The `debug_nonredist` and `onecore\\debug_nonredist` folders are excluded.

Official references:

- [Visual Studio 2022 — Distributable Code Files](https://learn.microsoft.com/visualstudio/releases/2022/redistribution)
- [Redistribute Visual C++ files](https://learn.microsoft.com/en-us/cpp/windows/redistributing-visual-cpp-files)
- [Visual Studio license terms directory](https://visualstudio.microsoft.com/license-terms/)

**Publisher check required:** only a person or organization holding the appropriate Visual Studio license may redistribute these runtime files. Visual Studio Community has individual-developer and organizational eligibility rules. Confirm that the specific license used for this build covers the publisher and this distribution scenario. This file is not an open-source license.

## 5. Build-tree-only dependency

The libdatachannel checkout also contained the nlohmann/json submodule at commit `55f93686c01528224f448c19128836e7df245f72`. The build record does not establish that nlohmann/json code is linked into the Python extension; it is therefore recorded as a checked-out build-tree dependency, not as a component of the distributed wheel.

- [nlohmann/json — exact commit](https://github.com/nlohmann/json/tree/55f93686c01528224f448c19128836e7df245f72)
- [MIT license copy](licenses/MIT-nlohmann-json.txt)

## 6. What must accompany the wheel

The repository contains the license texts and this notice, but the current wheel asset was built before these files were embedded in its `.dist-info/licenses/` directory. Before publishing the release, distribute the wheel together with a companion license archive containing:

- this `THIRD_PARTY_NOTICES.md`;
- every applicable file under `licenses/`, including the complete upstream libtorrent license;
- the exact MPL source links above.

The preferred final packaging step is to embed the same notice and license files inside the wheel's `.dist-info/licenses/` directory and regenerate its `RECORD`. The repository includes [tools/embed_wheel_licenses.py](tools/embed_wheel_licenses.py) to do this without changing the original wheel. Any such change produces a new wheel SHA-256; update the release notes and replace the old asset rather than continuing to advertise the old checksum.

## 7. Scope and disclaimer

This inventory is based on the recorded build configuration, upstream license files, and the file manifest in the build record. It is not a legal opinion and does not establish the publisher's entitlement under the Microsoft Visual Studio license. Before release, confirm that the final wheel's actual contents still match this inventory and that all notices travel with the distributed artifact.
