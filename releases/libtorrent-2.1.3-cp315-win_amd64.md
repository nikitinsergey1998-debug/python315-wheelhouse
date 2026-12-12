# Release draft: libtorrent 2.1.3 for CPython 3.15 on Windows x64

**Suggested GitHub release title**

`libtorrent 2.1.3 — CPython 3.15 / Windows x64`

**Suggested tag**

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
| File size | 9,122,531 bytes |
| SHA-256 | `21BDB1D73624C7D9E3ADD612E349B01F0ABD3251FC3858BB8B496AAEA8A166F0` |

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

The repaired wheel was installed into a clean CPython 3.15 virtual environment and tested with the OpenSSL installation directory removed from `PATH`.

Verified checks include:

- Native extension import and runtime version check (`2.1.3.0`).
- Session creation, pause, and resume.
- Magnet URI parsing and generation.
- DHT enable/disable through session settings, accounting for asynchronous startup.
- Session state serialization and restoration.
- `pip check` reported no broken requirements.

These are targeted smoke tests, not a complete upstream test-suite run.

### Known limitations

- The complete upstream libtorrent test suite has not been run for this wheel.
- End-to-end torrent transfers between independent peers have not been verified.
- WebTorrent/WebRTC peer connectivity has not been verified.
- Compatibility has not been tested across a broad matrix of Windows installations.
- A clean-checkout, fully automated rebuild of every native dependency is not yet documented end to end.

### Build documentation and third-party notices

- [Build record](../docs/BUILDING.md) — source revisions, toolchain, configuration, DLL repair, and test results.
- [Third-party notices and license texts](../THIRD_PARTY_NOTICES.md) — pinned dependency revisions, license texts, MPL source locations, OpenSSL, and Microsoft runtime redistribution reference.

### Licensing and redistribution

The license-annotated candidate now contains the component notices and license texts under `.dist-info/licenses/`. Its Core Metadata is version 2.4 and includes 12 `License-File` entries. The PEP 639 paths match the archive layout.

Validation performed on this repackaged candidate:

- ZIP CRC test passed.
- All 12 declared `License-File` paths exist.
- All 26 wheel file entries are represented in `RECORD` with matching SHA-256 and size values.
- The two bundled `msvcp140.dll` copies are byte-identical and match the recorded Redistributable SHA-256.

The native extension and DLL payloads were copied unchanged from the original wheel. The earlier smoke tests were run on that original wheel; the repackaged candidate still needs a fresh installation/import smoke test on Windows CPython 3.15.

For MPL 2.0 components, recipients must be told how to obtain the corresponding source code form by reasonable means in a timely manner. The exact libdatachannel and libjuice source commits are linked in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md). The build record does not document local modifications; any such modifications must also be made available.

The wheel contains an unmodified `msvcp140.dll` copied from the Visual Studio 2022 x64 Redistributable folder. Microsoft's redistribution permission is subject to a valid Visual Studio license and its terms. Confirm that the publisher's specific license covers this distribution scenario.

**Important:** the GitHub draft release still has the old asset (SHA-256 `A885AD574215CF8F0F13B94A63C8DBDD769F19E49313180E280CD1F6EC1104DC`). Replace that asset with the new candidate before publishing.
---

**Publication checklist**

- [ ] Verify that the actual wheel contents still match the component inventory.
- [x] Embed the third-party notices and license texts in `.dist-info/licenses/` and regenerate `RECORD`.
- [ ] Verify that both MPL source links resolve to the exact pinned source revisions and that no local MPL modifications are omitted.
- [ ] Confirm the publisher holds the required Visual Studio license for redistributing the unmodified `msvcp140.dll`.
- [ ] Attach the final wheel and companion license archive to the GitHub Release.
- [x] Confirm the repackaged candidate filename, size, and SHA-256.
- [ ] Replace the old binary asset in the GitHub draft release and verify its uploaded SHA-256.
- [ ] Publish only after all checks above are complete.
