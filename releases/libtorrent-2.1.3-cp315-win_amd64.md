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
| File size | 9,437,858 bytes |
| SHA-256 | `04BAABDFA220421BFF1855AF9534FDA8A3A19526DA73E78B60820B6614097D55` |

### Included runtime dependencies

The wheel bundles the detected non-system DLL dependencies:

- OpenSSL crypto runtime.
- OpenSSL SSL runtime.
- Microsoft Visual C++ runtime (`msvcp140`).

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

### Build documentation

See [docs/BUILDING.md](../docs/BUILDING.md) for the recorded source revision, toolchain, build configuration, dependency handling, wheel repair process, and verification details.

### Licensing

This is an independently built binary distribution and is not an official upstream libtorrent release. The license terms and required notices for libtorrent and all bundled third-party runtime components must be reviewed before publishing the binary asset. Refer to the upstream projects and their included license/notice files.

---

**Publication checklist**

- [ ] Confirm the bundled dependency licenses and redistribution terms.
- [ ] Attach `libtorrent-2.1.3-cp315-cp315-win_amd64.whl` to the GitHub Release.
- [ ] Confirm the uploaded asset filename and size.
- [ ] Verify the uploaded asset SHA-256 matches the value above.
- [ ] Publish the release after the checks are complete.
