# fastuuid 0.14.0 — CPython 3.15 Windows x64

**Status:** CI build and test completed successfully. The tested wheel is available as a GitHub Actions artifact; it has not been published to PyPI or attached to a public GitHub Release. This is a community compatibility build, not an upstream fastuuid release.

## Package and provenance

- Upstream: [fastuuid/fastuuid](https://github.com/fastuuid/fastuuid)
- Upstream version/tag: `0.14.0`
- Upstream source commit: `0abe2ffab8add1114f74ae8122b21512495e179e`
- Upstream license: BSD 3-Clause; see [the preserved license text](../licenses/BSD-3-Clause-fastuuid.txt).
- Target: CPython 3.15 standard GIL ABI (`cp315`), Windows x86-64 (`win_amd64`).
- Free-threaded ABI (`cp315t`), other operating systems, and other architectures are not covered by this build.
- The upstream release does not declare official Python 3.15 support. This record documents a downstream adaptation only.

## Compatibility changes

The CI workflow checks out the immutable upstream tag `0.14.0` and applies guarded source edits before building:

- PyO3 dependency: `0.26` → `0.29.3`.
- UUID crate API: `Context` → `ContextV1`.
- PyO3 class declaration: add `from_py_object`.
- PyO3 bound API: six `.downcast::<PyInt>()` calls → `.cast::<PyInt>()`.
- Correct the UUID `version` getter to return `None` for non-RFC variants, matching Python's standard-library `uuid.UUID.version` behavior.
- Normalize one source comment and run `cargo fmt`.

The workflow guards expected source patterns and occurrence counts so an unexpected upstream source change fails rather than silently applying a partial patch. The upstream repository is not modified.

## Verified CI build

| Property | Result |
|---|---|
| GitHub Actions run | [#49240972592](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49240972592) |
| Workflow source commit | [`82849462ae312c5250350dcea754d42b143b4400`](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/commit/82849462ae312c5250350dcea754d42b143b4400) |
| Job result | Success |
| Test suite | **96 passed in 40.90s** |
| Wheel | `fastuuid-0.14.0-cp315-cp315-win_amd64.whl` |
| Wheel size | 166,207 bytes |
| SHA-256 | `7fe5e1af99cef62f28d6f75a1cadbc2c5071883cccc5d85fcd6ba6398781b537` |

The CI run also passed the dedicated NCS UUID version regression test, wheel archive integrity validation, and artifact upload step.

### Download

[Download the tested wheel and SHA256SUMS.txt from the GitHub Actions artifact](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49240972592/artifacts/16729636401).

**Artifact retention:** GitHub Actions currently lists this artifact as expiring on 13 January 2027. It is a temporary CI artifact, not a permanent release asset. Verify the wheel against the SHA-256 above after downloading.

PowerShell verification:

```powershell
Get-FileHash .\fastuuid-0.14.0-cp315-cp315-win_amd64.whl -Algorithm SHA256
```

Install on a matching 64-bit Windows CPython 3.15 environment:

```powershell
py -3.15 -m pip install .\fastuuid-0.14.0-cp315-cp315-win_amd64.whl
```

## Local verification record

A separate local Windows x64 build was installed and tested during development. Its full test run reported **98 passed**. That local result is distinct from the GitHub Actions result above; the CI figure is the authoritative result for the downloadable artifact documented here.

## Scope and limitations

- Verified target is CPython 3.15 standard ABI on Windows x86-64 only.
- No `cp315t`, Linux, macOS, Windows ARM64, or Windows x86 claim is made.
- A successful test suite does not guarantee every API, workload, or environment.
- No PyPI publication has been performed.
- No public GitHub Release has been published for this adapted wheel.

## Licensing note

The upstream fastuuid `0.14.0` source declares BSD 3-Clause. Preserve its copyright notice, license text, and disclaimer when redistributing the wheel. The package-level license record is not a complete independent audit of every transitive Rust dependency or bundled component; consult the upstream lockfile and generated SBOM before making broader compliance claims.

This is a technical build record, not a warranty, security audit, or legal opinion.
