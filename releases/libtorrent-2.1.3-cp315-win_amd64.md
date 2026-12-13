# Release record: libtorrent 2.1.3 for CPython 3.15 on Windows x64

**GitHub release title**

`libtorrent 2.1.3 — CPython 3.15 / Windows x64`

**Published tag**

`libtorrent-2.1.3-cp315-win_amd64`

## Release description

This release provides a community-built native Windows x64 wheel of the original **libtorrent 2.1.3** Python bindings for **CPython 3.15**.

The extension was built from the upstream libtorrent source tag `v2.1.3` (commit `87b77c039e98200e0e7625ddc5bdc55b44c7f2c1`) using the Microsoft Visual C++ 2022 toolchain.

### Artifact

| Field | Value |
|---|---|
| Filename | `libtorrent-2.1.3-cp315-cp315-win_amd64.whl` |
| Python | CPython 3.15 |
| ABI | `cp315` |
| Platform | Windows x86-64 |
| File size | 9,122,142 bytes |
| SHA-256 | `715DB20488464477EB55E2429A11259E41F74E2E4EE6186751A3412E0B388ABC` |

### Included runtime dependencies

The wheel bundles the detected non-system DLL dependencies. The Microsoft C++ runtime DLL was selected from the Visual Studio 2022 x64 Redistributable (`14.44.35211.0`), rather than the newer copy in Windows System32:

- OpenSSL crypto runtime.
- OpenSSL SSL runtime.
- Microsoft Visual C++ runtime (`msvcp140.dll`), preserved under its original filename and verified byte-for-byte against the Visual Studio Redistributable file.

Windows system libraries and the CPython runtime are not bundled.

### Installation

Download the wheel asset attached to this release and install it with CPython 3.15 x64:

```powershell
python -m pip install .\libtorrent-2.1.3-cp315-cp315-win_amd64.whl
```

### Verification

The published, license-annotated wheel was installed in an isolated CPython 3.15 virtual environment.

Wheel-level checks passed:

- Offline installation and native extension import.
- Runtime version `2.1.3.0`.
- Session creation, pause, and resume.
- Magnet URI parsing.
- `pip check` reported no broken requirements.
- ZIP CRC, 12 PEP 639 license paths, and all 26 `RECORD` hashes/sizes validated.

The upstream libtorrent 2.1.3 default B2 test set was built and run on Windows x64 with WebTorrent, DHT, encryption, extensions, and OpenSSL enabled. **116/116 default test targets passed**, with **zero test errors** and **B2 exit code 0**. Explicit/opt-in utility targets in the upstream Jamfile are outside this count.

Focused upstream targets passed: `test_tracker`, `test_rtc`, `test_webtorrent_transfer`, and `test_upnp`. The WebSocket tracker test required the local Python test-helper package `websockets 17.4`; this package is not a dependency of the wheel.

Additional tests with the installed wheel:

- Local TCP peer transfer of a 2 MiB payload completed and passed SHA-256 comparison.
- `wss://tracker.openwebtorrent.com` returned successful replies for v1 and v2 tracker announces, with zero tracker errors; it returned zero peers during that test.
- Two independent local-network sessions completed a 2 MiB WebTorrent/RTC transfer with matching SHA-256. Peer-connect alerts identified RTC transport. This was a local-network test, not public-Internet NAT-traversal validation.

**UPnP test note:** the Windows host's interface enumeration caused the upstream UPnP test helper to select loopback. The test-only `test_upnp.cpp` interface selector was temporarily adjusted to exclude loopback and require a default gateway. The test then passed, including in the 116-target run. The original upstream test source was restored afterwards; no production libtorrent code or wheel contents were changed by this workaround.

See [`docs/TEST_RESULTS.md`](../docs/TEST_RESULTS.md) for detailed scope, outputs, and limitations.

### Remaining limitations

- Public-Internet RTC connectivity across arbitrary NAT and firewall configurations has not been established.
- The observed DHT lookup exchange produced replies, but no peer-count result is claimed.
- Broad Windows-version compatibility and clean-machine reproducibility have not been established.
- The upstream default test set does not include explicit/opt-in utility targets.
- Microsoft Visual C++ Runtime redistribution remains subject to the publisher's applicable Visual Studio license; byte-for-byte verification of the DLL does not establish legal entitlement.

### Build documentation and third-party notices### Build documentation and third-party notices

- [Build record](../docs/BUILDING.md) — source revisions, toolchain, configuration, DLL repair, and test results.
- [Third-party notices and license texts](../THIRD_PARTY_NOTICES.md) — pinned dependency revisions, license texts, MPL source locations, OpenSSL, and Microsoft runtime redistribution reference.

### Licensing and redistribution

The published wheel contains the component notices and license texts under `.dist-info/licenses/`. Its Core Metadata is version 2.4 and includes 12 `License-File` entries. The PEP 639 paths match the archive layout.

Validation performed on this repackaged candidate:

- ZIP CRC test passed.
- All 12 declared `License-File` paths exist.
- All 26 wheel file entries are represented in `RECORD` with matching SHA-256 and size values.
- The two bundled `msvcp140.dll` copies are byte-identical and match the recorded Redistributable SHA-256.

The native extension and DLL payloads were copied unchanged from the original wheel. The repackaged wheel was subsequently installed and imported on Windows CPython 3.15, and its session smoke tests and `pip check` passed.

For MPL 2.0 components, recipients must be told how to obtain the corresponding source code form by reasonable means in a timely manner. The exact libdatachannel and libjuice source commits are linked in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md). The build record does not document local modifications; any such modifications must also be made available.

The wheel contains an unmodified `msvcp140.dll` copied from the Visual Studio 2022 x64 Redistributable folder. Microsoft's redistribution permission is subject to a valid Visual Studio license and its terms. Confirm that the publisher's specific license covers this distribution scenario.

**Publication status:** GitHub reports this release as published (not draft) and marked as a **pre-release**. Its uploaded wheel asset has the expected size (9,122,142 bytes) and SHA-256 (`715DB20488464477EB55E2429A11259E41F74E2E4EE6186751A3412E0B388ABC`).
---

**Final verification checklist**

- [x] License notices and texts embedded under `.dist-info/licenses/`.
- [x] PEP 639 metadata contains 12 `License-File` entries and all referenced paths exist.
- [x] ZIP CRC and all 26 `RECORD` hashes/sizes validated.
- [x] Repackaged wheel installed/imported on Windows CPython 3.15; session smoke tests and `pip check` passed.
- [x] Uploaded release asset filename, size, and SHA-256 match the locally verified wheel.
- [x] Upstream default B2 test set completed: 116 test targets passed, 0 test errors, exit code 0.
- [x] Focused WebSocket tracker, RTC, WebTorrent transfer, and UPnP test targets passed (UPnP used a temporary test-only interface-selection adjustment; original source restored).
- [ ] Confirm the publisher's Visual Studio license permits redistribution of the unmodified `msvcp140.dll` in this distribution scenario.
- [ ] Test public-Internet RTC connectivity across additional NAT/firewall environments if that coverage is required.
