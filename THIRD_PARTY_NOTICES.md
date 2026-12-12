# Third-party notices — libtorrent 2.1.3 / CPython 3.15 / Windows x64

This file accompanies the community-built wheel **libtorrent-2.1.3-cp315-cp315-win_amd64.whl**.
It records the components identified in the build configuration. The distribution is independent
and is not an official upstream libtorrent release.

## Components and license texts

| Component | Recorded version / source | License | Included text |
|---|---|---|---|
| libtorrent core | v2.1.3, commit **87b77c039e98200e0e7625ddc5bdc55b44c7f2c1** | BSD 3-Clause | **licenses/BSD-3-Clause-libtorrent.txt** |
| Boost / Boost.Python | 1.92.0; Boost.Python linked statically | Boost Software License 1.0 | **licenses/BSL-1.0-Boost.txt** |
| puff decompression helper | Upstream libtorrent v2.1.3 | Mark Adler permissive license | **licenses/Mark-Adler-puff.txt** |
| Ed25519 implementation | Upstream libtorrent v2.1.3 | Orson Peters permissive license | **licenses/Orson-Peters-ed25519.txt** |
| try_signal | **105cce59972f925a33aa6b1c3109e4cd3caf583d** | BSD 3-Clause | **licenses/BSD-3-Clause-try_signal.txt** |
| libdatachannel | **6c50b6d88fd691957f1d7df0d80875e9cd57606b** | Mozilla Public License 2.0 | **licenses/MPL-2.0.txt** |
| libjuice | **4fa015bb029c254443e01f1ead24360df40ceb2e** | Mozilla Public License 2.0 | **licenses/MPL-2.0.txt** |
| libsrtp | **24b3bf8f19b6f5ab4cd2bcceb4f4064efca86fd5** | BSD 3-Clause | **licenses/BSD-3-Clause-libsrtp.txt** |
| usrsctp | **6a768c4618ca2442cfda21064075f84ff94c1863** | BSD 3-Clause | **licenses/BSD-3-Clause-usrsctp.txt** |
| plog | **94899e0b926ac1b0f4750bfbd495167b4a6ae9ef** | MIT | **licenses/MIT-plog.txt** |
| OpenSSL | 4.1.1 | Apache License 2.0 | **licenses/Apache-2.0-OpenSSL.txt** |

The complete upstream libtorrent LICENSE is preserved in the wheelhouse repository as
**licenses/UPSTREAM-LICENSE-libtorrent.txt** and is also available from the upstream
[source tag v2.1.3](https://github.com/arvidn/libtorrent/blob/v2.1.3/LICENSE). It contains
source-file-specific notices in addition to the core library BSD 3-Clause license; it must not
be read as saying that every file in that upstream notice bundle is under BSD 3-Clause. The
applicable Mark Adler, Orson Peters and Boost notices are reproduced separately above.
Public-domain attributions in the upstream file include Steve Reid's SHA-1 implementation and
SHA-256 code adapted from LibTomCrypt.

The nlohmann/json submodule was checked out in the build tree, but the build record does not
establish that its code is linked into the Python extension. Its MIT license text is included for
build-tree attribution only; it is not asserted to be a component of this wheel.

## MPL 2.0 source-code availability

WebTorrent was enabled in the build. The exact source revisions for the MPL-covered components are:

- libdatachannel: https://github.com/paullouisageneau/libdatachannel/tree/6c50b6d88fd691957f1d7df0d80875e9cd57606b
- libjuice: https://github.com/paullouisageneau/libjuice/tree/4fa015bb029c254443e01f1ead24360df40ceb2e

Under MPL 2.0 Sections 3.1 and 3.2, recipients of executable form must be told how to obtain the
corresponding source code form by reasonable means in a timely manner, at a charge no more than
the cost of distribution. If any covered files were modified for this build, those modified
source files must also be made available under MPL 2.0. The build record identifies upstream
commits and does not document local modifications to these components.

## OpenSSL

The wheel contains OpenSSL runtime DLLs libcrypto-4-x64 and libssl-4-x64 (with delvewheel
renaming suffixes). OpenSSL 4.1.1 is distributed under Apache License 2.0. The full license text
is included in licenses/Apache-2.0-OpenSSL.txt.

## Microsoft Visual C++ Runtime

The wheel contains two copies of msvcp140.dll. The build record states that both copies were
compared byte-for-byte with the original Visual Studio 2022 x64 Redistributable file from
VC\Redist\MSVC\14.44.35112\x64\Microsoft.VC143.CRT, file version 14.44.35211.0.
The recorded SHA-256 is:

**0F885B509A685D2BBFA652FED26B5FB31D88FBDAB0A978C641D1C7B8AA460AA9**

Microsoft redistribution is subject to a valid Visual Studio license and applicable exclusions.
The publisher must confirm that the license used for this build permits this redistribution.
The DLL must remain unmodified. Official references:

- https://learn.microsoft.com/visualstudio/releases/2022/redistribution
- https://learn.microsoft.com/en-us/cpp/windows/redistributing-visual-cpp-files

## Disclaimer

This inventory is based on the recorded build configuration and source revision notes. It is not
legal advice and does not establish the publisher's entitlement under the Microsoft Visual Studio
license. The publisher must verify that all source revisions and runtime files match the final
wheel and that any local MPL modifications, if present, are made available as required.
