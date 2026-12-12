# Third-Party Notices — libtorrent 2.1.3 / CPython 3.15

This file identifies upstream components and license texts relevant to the recorded Windows x64 wheel:

`libtorrent-2.1.3-cp315-cp315-win_amd64.whl`

The source revisions below are pinned to the build record wherever a full commit ID is available. License copies are stored in the repository's `licenses/` directory. These notices are provided for attribution and compliance information; they do not replace the complete license texts.

## Components used by the build

| Component | Recorded version / revision | License | License text |
|---|---|---|---|
| libtorrent | v2.1.3, `87b77c039e98200e0e7625ddc5bdc55b44c7f2c1` | BSD 3-Clause | [License](licenses/BSD-3-Clause-libtorrent.txt) |
| try_signal | `105cce59972f925a33aa6b1c3109e4cd3caf583d` | BSD 3-Clause | [License](licenses/BSD-3-Clause-try_signal.txt) |
| Boost / Boost.Python | 1.92.0 | Boost Software License 1.0 | [License](licenses/BSL-1.0-Boost.txt) |
| libdatachannel | `6c50b6d88fd691957f1d7df0d80875e9cd57606b` | Mozilla Public License 2.0 | [License](licenses/MPL-2.0.txt) |
| libjuice | `4fa015bb029c254443e01f1ead24360df40ceb2e` | Mozilla Public License 2.0 | [License](licenses/MPL-2.0.txt) |
| libsrtp | `24b3bf8f19b6f5ab4cd2bcceb4f4064efca86fd5` | BSD 3-Clause | [License](licenses/BSD-3-Clause-libsrtp.txt) |
| usrsctp | `6a768c4618ca2442cfda21064075f84ff94c1863` | BSD 3-Clause | [License](licenses/BSD-3-Clause-usrsctp.txt) |
| plog | `94899e0b926ac1b0f4750bfbd495167b4a6ae9ef` | MIT | [License](licenses/MIT-plog.txt) |
| OpenSSL | 4.1.1 | Apache License 2.0 | [License](licenses/Apache-2.0-OpenSSL.txt) |
| Microsoft Visual C++ Runtime | MSVC 14.44 Redistributable, file version 14.44.35211.0 | Microsoft Visual Studio 2022 License Terms / Distributable Code | See [Microsoft redistribution terms](https://learn.microsoft.com/en-us/visualstudio/releases/2022/redistribution) |

### Pinned upstream source locations

- [libtorrent v2.1.3](https://github.com/arvidn/libtorrent/tree/v2.1.3)
- [try_signal at the recorded commit](https://github.com/arvidn/try_signal/tree/105cce59972f925a33aa6b1c3109e4cd3caf583d)
- [Boost 1.92.0](https://github.com/boostorg/boost/tree/boost-1.92.0)
- [libdatachannel at the recorded commit](https://github.com/paullouisageneau/libdatachannel/tree/6c50b6d88fd691957f1d7df0d80875e9cd57606b)
- [libjuice at the recorded commit](https://github.com/paullouisageneau/libjuice/tree/4fa015bb029c254443e01f1ead24360df40ceb2e)
- [libsrtp at the recorded commit](https://github.com/cisco/libsrtp/tree/24b3bf8f19b6f5ab4cd2bcceb4f4064efca86fd5)
- [usrsctp at the recorded commit](https://github.com/paullouisageneau/usrsctp/tree/6a768c4618ca2442cfda21064075f84ff94c1863)
- [plog at the recorded commit](https://github.com/SergiusTheBest/plog/tree/94899e0b926ac1b0f4750bfbd495167b4a6ae9ef)
- [OpenSSL 4.1.1](https://github.com/openssl/openssl/tree/openssl-4.1.1)

## MPL 2.0 source availability

The build enabled the WebTorrent integration and used libdatachannel and libjuice. Their recorded source revisions are available at the pinned upstream links above, and the full MPL 2.0 license text is included in [licenses/MPL-2.0.txt](licenses/MPL-2.0.txt).

For recipients of the executable wheel: the corresponding source code for the MPL-covered components can be obtained from the exact upstream repositories and commits linked above. The relevant source is made available under MPL 2.0. This notice is intended to identify those source locations in connection with MPL 2.0 Section 3.2.

No claim is made here that the entire libtorrent wheel or all of its components are licensed under MPL 2.0. The license applies to the covered source files/components according to their own terms.

## OpenSSL

The wheel contains the OpenSSL 4.1.1 runtime DLLs:

- `libcrypto-4-x64.dll`
- `libssl-4-x64.dll`

OpenSSL 3.0 and later are distributed under Apache License 2.0. The full license text for the version used in this build is included at [licenses/Apache-2.0-OpenSSL.txt](licenses/Apache-2.0-OpenSSL.txt). See the [OpenSSL license information](https://www.openssl-library.org/source/license/) and the [OpenSSL 4.1.1 source tag](https://github.com/openssl/openssl/tree/openssl-4.1.1).

## Microsoft Visual C++ Runtime

The wheel contains two vendored copies of `msvcp140.dll` (one beside the extension and one in `libtorrent.libs/`), file version `14.44.35211.0`, selected from the Visual Studio 2022 x64 Redistributable directory. The filename was preserved using delvewheel's `--no-mangle msvcp140.dll` option. Both copies were verified byte-for-byte against the source Redistributable DLL; SHA-256:

`VC\\Redist\\MSVC\\14.44.35112\\x64\\Microsoft.VC143.CRT`

`0F885B509A685D2BBFA652FED26B5FB31D88FBDAB0A978C641D1C7B8AA460AA9`

Microsoft states that unmodified files from the Visual Studio `VC\\redist` folder may be copied and distributed with a program, subject to the Visual Studio License Terms and applicable exclusions. Redistribution of individual runtime binaries is limited to users with an appropriately licensed Visual Studio installation. The DLL must not be modified.

- [Microsoft: Visual Studio 2022 redistribution list](https://learn.microsoft.com/en-us/visualstudio/releases/2022/redistribution)
- [Microsoft: Redistribute Visual C++ files](https://learn.microsoft.com/en-us/cpp/windows/redistributing-visual-cpp-files)

The publisher must ensure that their Visual Studio license permits this redistribution. This file is not licensed under an OSI open-source license.

## Build-tree dependency note

The libdatachannel checkout also contained the nlohmann/json submodule at commit `55f93686c01528224f448c19128836e7df245f72`. Upstream libdatachannel documents this dependency as required for building examples. The recorded wheel build did not establish that nlohmann/json code is linked into the Python extension; it is therefore listed as a checked-out build-tree dependency, not asserted to be a component of the distributed wheel.

- [nlohmann/json at the recorded commit](https://github.com/nlohmann/json/tree/55f93686c01528224f448c19128836e7df245f72)
- [MIT license copy](licenses/MIT-nlohmann-json.txt)

## Important

This notice is a technical attribution record based on the recorded build configuration and upstream license files at the listed revisions. It is not legal advice or a legal determination that every possible redistribution condition has been satisfied. Before publishing the binary, the maintainer should confirm that the relevant license texts/notices accompany the artifact and that the Microsoft Visual Studio license entitlement permits redistribution of the selected runtime DLL.
