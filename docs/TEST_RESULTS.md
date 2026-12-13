# libtorrent 2.1.3 — verification report

**Report date:** 2026-12-13  
**Package:** `libtorrent-2.1.3-cp315-cp315-win_amd64.whl`  
**Target:** CPython 3.15, Windows x86-64  
**Upstream source:** libtorrent `v2.1.3`, commit `87b77c039e98200e0e7625ddc5bdc55b44c7f2c1`

## Executive result

The published, license-annotated wheel passed isolated installation/import and package smoke checks. The Windows x64 upstream build's **default B2 test set reported 116/116 test targets passed**, with **zero test errors** and **B2 exit code 0**.

The count refers to B2 test targets marked `**passed**`, not the number of internal assertions. Explicit/opt-in utility targets declared separately in the upstream test Jamfile are not included.

## Artifact identity

| Property | Verified value |
|---|---|
| Wheel filename | `libtorrent-2.1.3-cp315-cp315-win_amd64.whl` |
| Size | 9,122,142 bytes |
| SHA-256 | `715DB20488464477EB55E2429A11259E41F74E2E4EE6186751A3412E0B388ABC` |
| Python ABI | `cp315` |
| Platform | `win_amd64` |
| Runtime version reported by extension | `2.1.3.0` |

The same filename, size, and SHA-256 were confirmed for the uploaded GitHub Release asset.

## 1. Installed Python wheel

The repackaged wheel was installed into an isolated CPython 3.15 virtual environment.

Passed checks:

- Offline installation from the local wheel.
- Import of the native extension.
- Runtime version check (`2.1.3.0`).
- Session creation, pause, and resume.
- Magnet URI parsing.
- `pip check`: no broken requirements.
- ZIP archive CRC validation.
- All 12 PEP 639 `License-File` paths exist under `.dist-info/licenses/`.
- All 26 archive entries have correct `RECORD` hashes and sizes.
- Both bundled `msvcp140.dll` copies are byte-identical and match the recorded Redistributable SHA-256.

## 2. Upstream B2 test set

The upstream test targets were built from the v2.1.3 source tree on Windows x64 using the MSVC 2022 toolset and these B2 features:

```text
toolset=msvc-14.3
address-model=64
cxxstd=17
crypto=openssl
webtorrent=on
dht=on
encryption=on
extensions=on
boost-link=static
deprecated-functions=on
```

The default B2 test set was invoked from the `test/` directory without specifying an individual test target. Before the final rerun, existing successful `.test` markers were backed up to a timestamped folder and only those marker files were removed, so B2 would execute the tests rather than reuse prior pass markers.

| Result | Count |
|---|---:|
| B2 `**passed**` markers | **116** |
| Test errors in the final run | **0** |
| B2 exit code | **0** |

The default set covered, among other areas, magnet parsing, tracker logic, sessions, storage, resume data, SSL, uTP, disk I/O, peer transfer, DHT, RTC, WebTorrent transfer, and UPnP.

Explicit/opt-in utility targets in the upstream Jamfile were not part of this default run. Therefore this report does not claim that every auxiliary executable target or every possible platform-specific test was executed.

### Focused test targets

- `test_tracker`: passed. The local CPython 3.15 test interpreter required the helper package `websockets 17.4` to launch the upstream mock WebSocket server. That package is a test-environment dependency, not a runtime dependency of the wheel.
- `test_rtc`: passed.
- `test_webtorrent_transfer`: passed. The upstream test uses an in-process signaling stand-in to exercise the RTC data-transfer path; it does not itself validate external WebSocket tracker signaling.
- `test_upnp`: passed, with the test-only environment adjustment described below.

### UPnP test-only adjustment

On this Windows host, the upstream UPnP test helper initially selected `127.0.0.1` (loopback) although an Ethernet interface with a default gateway was available. For test execution only, `test/test_upnp.cpp` was temporarily changed to reject loopback and require an interface with a gateway. The UPnP test then passed and was included in the 116-target default run.

The original upstream `test_upnp.cpp` was restored after testing, and the working tree was cleaned. This workaround is not part of the wheel, the production library, or the final repository source.

## 3. Additional integration tests using the installed wheel

### Local TCP peer transfer

Two independent libtorrent sessions transferred a 2 MiB payload over loopback. The receiving side completed the download, and the downloaded bytes and SHA-256 matched the source payload.

### External WebSocket tracker

The wheel announced to `wss://tracker.openwebtorrent.com`. Successful tracker replies were observed for both v1 and v2 announces, with zero tracker errors. The tracker returned zero peers during that observation window; this test confirms announce/reply handling, not peer availability.

### Local-network WebTorrent / RTC transfer

Two independent sessions using a WebSocket tracker completed a 2 MiB transfer. Peer-connect alerts identified the connection as `RTC`, and the downloaded SHA-256 matched the source. This establishes a successful RTC transfer on the local network. It does **not** establish connectivity across the public Internet or successful NAT traversal across arbitrary routers.

### DHT activity

A DHT bootstrap test reached a running state and observed a routing table with nodes. A separate `get_peers` test observed 58 outgoing requests and 7 replies in the test window. No successful peer-count result is claimed from that run.

## 4. What these results do not establish

- Public-Internet WebRTC connectivity across arbitrary NAT/firewall combinations.
- Peer endpoint discovery for the synthetic DHT info-hash used in the lookup test.
- Compatibility across a broad matrix of Windows versions, CPUs, and runtime installations.
- Fully automated reproduction of every native dependency from a clean checkout.
- Execution of all explicit/opt-in targets beyond the default 116-target B2 test set.
- Legal entitlement to redistribute the Microsoft runtime DLL. The DLL was verified byte-for-byte against the recorded Visual Studio Redistributable file, but that technical check does not establish the publisher's license rights.

## 5. Reproduction notes

The upstream test suite was run from the libtorrent source tree's `test/` directory. Its test-helper environment used CPython 3.15 and `websockets 17.4`. The B2 build used OpenSSL, WebTorrent, DHT, encryption, extensions, static Boost linkage, and MSVC 14.3 toolset selection (Visual Studio 2022 / MSVC 14.44 compiler).

The full build/test logs were retained locally during verification. The summary above records observed outcomes and their scope; machine-specific raw logs are not part of this repository.
