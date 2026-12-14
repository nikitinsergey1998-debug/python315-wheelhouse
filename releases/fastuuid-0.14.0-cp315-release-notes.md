# fastuuid 0.14.0 — CPython 3.15 Windows x64

**Published:** Community compatibility build. This is not an upstream fastuuid release and has not been published to PyPI.

## Verified artifact

- **Wheel:** `fastuuid-0.14.0-cp315-cp315-win_amd64.whl`
- **Platform:** Windows x86-64
- **Python ABI:** CPython 3.15 standard GIL ABI (`cp315`)
- **Size:** 166,207 bytes
- **SHA-256:** `7fe5e1af99cef62f28d6f75a1cadbc2c5071883cccc5d85fcd6ba6398781b537`
- **CI:** [GitHub Actions run #49240972592](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49240972592)
- **Result:** 96 tests passed in 40.90 seconds; NCS UUID regression test and wheel integrity validation passed.

## Source and adaptation

- Upstream project: [fastuuid/fastuuid](https://github.com/fastuuid/fastuuid)
- Upstream version: `0.14.0`
- Upstream source commit: `0abe2ffab8add1114f74ae8122b21512495e179e`
- Upstream license: BSD 3-Clause.
- Adaptation includes PyO3 0.29.3 compatibility updates, UUID crate API updates, and correction of UUID version handling for non-RFC variants.

The build workflow checks out the immutable upstream tag and applies guarded patches. The upstream repository was not modified.

## Scope

Verified only for CPython 3.15 standard ABI on Windows x86-64. No compatibility claim is made for free-threaded `cp315t`, Linux, macOS, Windows ARM64, or Windows x86.

## Verification and documentation

Download the wheel and the accompanying SHA-256 manifest from the release assets below. Verify the file before installation:

```powershell
Get-FileHash .\fastuuid-0.14.0-cp315-cp315-win_amd64.whl -Algorithm SHA256
```

See the [complete build and compatibility record](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/blob/main/releases/fastuuid-0.14.0-cp315-windows.md) and [repository README](https://github.com/nikitinsergey1998-debug/python315-wheelhouse#package-collection).

This is a technical build record, not a warranty, security audit, or legal opinion.
