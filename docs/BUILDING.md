# Building libtorrent 2.1.3 for CPython 3.15 on Windows x64

This document records the build that produced:

`libtorrent-2.1.3-cp315-cp315-win_amd64.whl`

It distinguishes verified build facts from steps that still need a fully automated, clean-machine reproduction. It is a build record, not a claim that the complete upstream test suite has passed.

## 1. Build target

| Property | Recorded value |
|---|---|
| Upstream project | [arvidn/libtorrent](https://github.com/arvidn/libtorrent) |
| Upstream tag | `v2.1.3` |
| Upstream commit | `87b77c039e98200e0e7625ddc5bdc55b44c7f2c1` |
| Python implementation | CPython |
| Python version | 3.15.3 |
| Python ABI | `cp315` |
| Target platform | Windows x86-64 |
| Wheel platform tag | `win_amd64` |
| Native extension | `libtorrent/__init__.cp315-win_amd64.pyd` |
| Upstream library version reported at runtime | `2.1.3.0` |

The extension is the original libtorrent C++ implementation with its upstream Python bindings. It is not a Rust rewrite or an alternative protocol implementation.

## 2. Recorded toolchain

| Component | Version / location |
|---|---|
| Operating system | Windows 11 x64 |
| Python | CPython 3.15.3 |
| Visual Studio | Visual Studio 2022 Community |
| MSVC toolset directory | 14.44.35207 |
| MSVC compiler | 19.44.35230 |
| Boost | 1.92.0 |
| Boost.Build (B2) | 5.5.3 |
| Boost.Python | Static library for Python 3.15, x64, MSVC 14.3 |
| OpenSSL | 4.1.1, Windows x64 |
| CMake | 4.4.4 |
| Wheel tooling | wheel 0.48.0, setuptools 84.2.1 |
| DLL repair tooling | delvewheel 1.13.4 |

The Boost.Python library used by the build was:

`libboost_python315-vc143-mt-x64-1_92.lib`

The Python interpreter used for the build was:

`%LOCALAPPDATA%\Python\pythoncore-3.15-64\python.exe`

The Boost root and B2 executable were under:

`%USERPROFILE%\dev\boost_1_92_0`

The Python build configuration was supplied to B2 through a dedicated `user-config-python315.jam` file. The exact include and library paths in that file are machine-specific and must be updated when reproducing the build elsewhere.

## 3. Source checkout and submodules

The build used the upstream `v2.1.3` source tag at commit `87b77c039e98200e0e7625ddc5bdc55b44c7f2c1`.

Upstream repository:

`https://github.com/arvidn/libtorrent.git`

The WebTorrent build option was enabled. The relevant WebRTC dependency tree included the `deps/libdatachannel` submodule and its nested dependencies, as well as `deps/try_signal`.

Recorded submodule revisions included:

| Dependency | Recorded revision |
|---|---|
| libdatachannel | `6c50b6d88fd691957f1d7df0d80875e9cd57606b` |
| libjuice | `4fa015bb` (recorded prefix) |
| libsrtp | `24b3bf8f` (recorded prefix) |
| usrsctp | `6a768c461` (recorded prefix) |
| plog | `94899e0b` (recorded prefix) |
| try_signal | `105cce59972f` (recorded prefix) |

The `deps/asio-gnutls` and `simulation/libsimulator` submodules were not initialized for this build.

Full submodule commit IDs are recorded above. The build dependency notices and license texts are collected in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

## 4. Native build configuration

The Python extension was built with Boost.Build (B2) using the following recorded features:

| Feature | Value |
|---|---|
| Toolset | `msvc-14.3` |
| Address model | `64` |
| Python target | `3.15` |
| Variant | `release` |
| Extension linkage | `link=shared` |
| Runtime linkage | `runtime-link=shared` |
| Threading | `multi` |
| libtorrent linkage | `libtorrent-link=static` |
| Boost linkage | `boost-link=static` |
| Crypto backend | `crypto=openssl` |
| WebTorrent | `webtorrent=on` |
| DHT | `dht=on` |
| Encryption | `encryption=on` |
| Extensions | `extensions=on` |
| Deprecated API compatibility | `deprecated-functions=on` |

The OpenSSL include and library directories were explicitly supplied to B2:

- Include: `C:\Program Files\OpenSSL-Win64\include`
- Libraries: `C:\Program Files\OpenSSL-Win64\lib\VC\x64\MD`

The Boost and Python configuration were supplied using `--user-config`, and the build was run with six parallel jobs.

The effective B2 target was `stage_module`. The build was run from `bindings/python` with six parallel jobs. The following PowerShell template records the effective B2 invocation; update the paths to match the local checkout and toolchain:

```powershell
$sourceRoot = "$HOME\dev\libtorrent-2.1.3"
$boostRoot = "$HOME\dev\boost_1_92_0"
$pythonConfig = Join-Path $boostRoot "user-config-python315.jam"
$opensslRoot = "C:\Program Files\OpenSSL-Win64"

$env:BOOST_ROOT = $boostRoot
$env:BOOST_BUILD_PATH = Join-Path $boostRoot "tools\build"
$env:PATH = "$boostRoot;$env:PATH"

Push-Location (Join-Path $sourceRoot "bindings\python")
try {
    & (Join-Path $boostRoot "b2.exe") "--user-config=$pythonConfig" -j6 stage_module toolset=msvc-14.3 address-model=64 python=3.15 variant=release link=shared runtime-link=shared threading=multi libtorrent-link=static boost-link=static crypto=openssl "openssl-include=$opensslRoot\include" "openssl-lib=$opensslRoot\lib\VC\x64\MD" webtorrent=on dht=on encryption=on extensions=on deprecated-functions=on
    if ($LASTEXITCODE -ne 0) { throw "B2 build failed: $LASTEXITCODE" }
}
finally {
    Pop-Location
}
```

The `user-config-python315.jam` file must describe the local CPython 3.15 executable, headers, and import library. The Boost.Python library for the same Python ABI, architecture, and MSVC toolset must already be available. The OpenSSL include and library paths must point to a compatible x64 installation.

The produced native module was:

`bindings/python/libtorrent.pyd`

The generated extension was approximately 8.85 MB.

### WebRTC native prerequisites

Because WebTorrent was enabled, the build also required native WebRTC dependency libraries. The following libraries were built and made available to the libtorrent build:

- `juice-static.lib`
- `usrsctp.lib`

The recorded outputs were placed under:

`deps/libdatachannel/bin/`

The exact CMake command lines and complete dependency build logs were not retained in this build record. Consequently, rebuilding these prerequisites from a clean checkout still requires consulting the corresponding libdatachannel build instructions and matching the recorded submodule revisions.

## 5. Python package staging

The upstream Python package metadata and type information were retained:

- `libtorrent/__init__.pyi`
- `libtorrent/py.typed`

The B2-built extension was staged under the CPython 3.15 extension suffix:

`libtorrent/__init__.cp315-win_amd64.pyd`

The package was then placed in setuptools' platform-specific build directory:

`bindings/python/build/lib.win-amd64-cpython-315/libtorrent/`

The wheel was created with the upstream `setup.py` using:

```powershell
python setup.py bdist_wheel --skip-build --dist-dir <wheel-output-directory>
```

`--skip-build` was intentional: the native extension had already been compiled by B2. The initial staging attempt used the wrong setuptools build directory and produced a metadata-only wheel; that artifact was discarded. The validated raw wheel contained the native extension, type stub, and `py.typed` marker.

## 6. Wheel dependency repair

The raw wheel depended on the following non-system DLLs:

- `libcrypto-4-x64.dll`
- `libssl-4-x64.dll`
- `msvcp140.dll`

The OpenSSL DLLs were taken from:

`C:\Program Files\OpenSSL-Win64\bin`

The Microsoft C++ runtime DLL was deliberately selected from the Visual Studio 2022 x64 Redistributable directory (`VC\\Redist\\MSVC\\14.44.35112\\x64\\Microsoft.VC143.CRT`) and reported file version `14.44.35211.0`. A newer copy existed in Windows System32, but it was not used in the final wheel.

The raw wheel was inspected with `delvewheel show` and repaired with `delvewheel repair`, using:

- the OpenSSL binary directory as an additional DLL search path;
- `--namespace-pkg libtorrent` to preserve the root-level extension module name and avoid adding a package `__init__.py);
- `--no-mangle msvcp140.dll` so the Microsoft runtime DLL retains its original filename and bytes;
- a separate output directory so the raw wheel remained unchanged.

Example command shape (replace paths for the local machine; the MSVC Redistributable directory is included explicitly and `msvcp140.dll` is excluded from name mangling):

```powershell
delvewheel repair --add-path "<VC-Redist-x64>;<OpenSSL-bin>" --namespace-pkg libtorrent --no-mangle msvcp140.dll -w <repaired-wheel-directory> <raw-wheel>
```

### Namespace-package warning

During repair, delvewheel warned that the namespace package contains a root-level extension module and therefore needs an additional copy of the vendored DLLs. The resulting wheel contains the vendored DLLs both beside the extension under `libtorrent/` and in `libtorrent.libs/`. `msvcp140.dll` retains its original filename (it is not hash-mangled); the OpenSSL DLLs are renamed by delvewheel.

This duplication was observed in the validated artifact. It was not removed manually because the repaired wheel passed the isolated import test. A future packaging revision may investigate a regular-package layout that avoids duplicate vendored DLLs, but must preserve the import name and upstream Python API.

## 7. Artifact and checksum

| Property | Value |
|---|---|
| Wheel | `libtorrent-2.1.3-cp315-cp315-win_amd64.whl` |
| Size | 9,400,004 bytes |
| SHA-256 | `A885AD574215CF8F0F13B94A63C8DBDD769F19E49313180E280CD1F6EC1104DC` |

The Microsoft runtime DLL in both vendored locations was compared against the original Visual Studio Redistributable file. Its SHA-256 was identical: `0F885B509A685D2BBFA652FED26B5FB31D88FBDAB0A978C641D1C7B8AA460AA9`. The final wheel was installed and smoke-tested in a separate CPython 3.15 virtual environment. The final wheel was then copied to the local wheelhouse and the source and destination SHA-256 hashes were compared successfully.

## 8. Verification performed

The repaired wheel was installed into a separate CPython 3.15 virtual environment. The test was run with the OpenSSL installation directory removed from the process `PATH`.

Verified checks:

- Import of the installed native extension.
- Runtime version reported as `2.1.3.0`.
- Creation of a libtorrent session.
- Session pause and resume.
- Magnet URI parsing and generation.
- DHT activation after enabling the setting, allowing for asynchronous startup.
- DHT deactivation after disabling the setting.
- Session state serialization and restoration.
- `pip check` reported no broken requirements.

A separate pre-packaging test of the native extension also exercised torrent creation, piece hashing, adding a torrent to a session, and Fast Resume parameter serialization/restoration.

### Not yet verified

The following should not be inferred from the smoke tests above:

- A complete run of the upstream libtorrent test suite.
- Successful end-to-end torrent transfers between independent peers.
- WebTorrent/WebRTC peer connectivity.
- Compatibility across Windows versions and clean machines with different system runtime states.
- Reproducibility of every native dependency build from a clean checkout.

## 9. References

- [libtorrent source repository](https://github.com/arvidn/libtorrent)
- [libtorrent v2.1.3 release](https://github.com/arvidn/libtorrent/releases/tag/v2.1.3)
- [Python bindings build documentation](https://libtorrent.org/python_binding.html)
- [libtorrent build documentation](https://libtorrent.org/building.html)
- [delvewheel documentation](https://github.com/adang1345/delvewheel)

---

This document records the actual build and tests performed for this wheel. Update it when the build process, toolchain, dependencies, or verification coverage changes.

## 10. License materials required for distribution

The original wheel uploaded to the draft release was created before the corrected license inventory was completed and contains no embedded license directory. A replacement candidate has now been prepared from that original wheel with the applicable component notices and license texts embedded under `.dist-info/licenses/`.

For the release candidate, include:

- `THIRD_PARTY_NOTICES.md`;
- all applicable files under `licenses/`, including the complete upstream libtorrent `LICENSE`, the separate Mark Adler puff notice, and the Orson Peters Ed25519 notice;
- the pinned MPL source links and source-retrieval instructions.

Preferred final packaging is to embed these files in `.dist-info/licenses/`, update `METADATA` with `License-File` entries, and regenerate `RECORD`. Repacking changes the wheel checksum and requires a new SHA-256 in the release notes. If the wheel is not repacked, attach a companion license archive to the GitHub Release and link it prominently from the release description.

The Microsoft runtime copy is recorded as byte-identical to the original Visual Studio 2022 x64 Redistributable file. This technical verification does not itself establish that the publisher holds the required Visual Studio redistribution entitlement; confirm that before publication.

## 11. Embed license materials in the final wheel

The repository includes a standard-library-only packaging tool:

`tools/embed_wheel_licenses.py`

Run it from the repository root against the original wheel:

```powershell
pymanager exec -V:3.15 tools/embed_wheel_licenses.py "$HOME\Downloads\libtorrent-2.1.3-cp315-cp315-win_amd64.whl"
```

The script leaves the original wheel unchanged and writes a new wheel to `dist-licensed/`. It:

- copies `THIRD_PARTY_NOTICES.md` and every file under `licenses/` into the wheel's `.dist-info/licenses/` directory;
- adds PEP 639 `License-File` metadata entries and sets `Metadata-Version: 2.4` when required;
- regenerates every hash and size in `.dist-info/RECORD`;
- checks the resulting ZIP archive and prints the new file size and SHA-256.

Candidate validation completed: ZIP CRC passed, all 12 License-File paths exist, all 26 file entries have correct RECORD hashes and sizes, and the two msvcp140.dll copies match the build-record SHA-256. The original extension and DLL payloads are byte-for-byte preserved. The repackaged candidate has not yet been installed/imported on Windows after repackaging; repeat the import/session smoke tests before treating it as fully runtime-verified. Candidate size: 9,122,531 bytes. Candidate SHA-256: `21BDB1D73624C7D9E3ADD612E349B01F0ABD3251FC3858BB8B496AAEA8A166F0`. Replace the existing draft asset and update published checksums before release.
