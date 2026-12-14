# fastuuid 0.14.0 — CPython 3.15 Windows x64

**Status:** The CPython 3.15 Windows x64 wheel was built and tested successfully in GitHub Actions and published as a public GitHub Release. The exact CI-tested wheel and its SHA-256 manifest are attached to that release. No PyPI publication has been made. This is a downstream community compatibility build, not an upstream fastuuid release.

## Package and provenance

- Upstream: [fastuuid/fastuuid](https://github.com/fastuuid/fastuuid)
- Upstream version/tag: `0.14.0`
- Immutable upstream source commit: `0abe2ffab8add1114f74ae8122b21512495e179e`
- Upstream license: BSD 3-Clause; see [the preserved license text](../licenses/BSD-3-Clause-fastuuid.txt).
- Target: CPython 3.15 standard GIL ABI (`cp315`), Windows x86-64 (`win_amd64`).
- Free-threaded ABI (`cp315t`), other operating systems, and other architectures are outside the verified scope.
- The upstream release does not declare official Python 3.15 support. This record documents a downstream adaptation only.

## Compatibility changes

The workflow checks out the immutable upstream tag `0.14.0` and applies guarded source edits before building:

- PyO3 dependency: `0.26` → `0.29.3`.
- UUID crate API: `Context` → `ContextV1`.
- PyO3 class declaration: add `from_py_object`.
- PyO3 bound API: six `.downcast::<PyInt>()` calls → `.cast::<PyInt>()`.
- Correct the UUID `version` getter to return `None` for non-RFC variants, matching Python's standard-library `uuid.UUID.version` behavior.
- Normalize one source comment and format the Rust source.

The workflow checks the expected source patterns and occurrence counts. An unexpected upstream source change therefore fails the patch step instead of silently applying an incomplete adaptation. No changes were made to the upstream repository.

## Verified CI build

| Property | Verified result |
|---|---|
| GitHub Actions run | [#49240972592](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49240972592) |
| Workflow source commit | [`82849462ae312c5250350dcea754d42b143b4400`](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/commit/82849462ae312c5250350dcea754d42b143b4400) |
| Runner / target | `windows-latest` / CPython 3.15 x64 |
| Job result | **Success** |
| Complete upstream test suite | **96 passed in 40.90s** |
| Dedicated NCS UUID regression test | **Passed** |
| Wheel archive integrity check | **Passed** |
| Wheel | `fastuuid-0.14.0-cp315-cp315-win_amd64.whl` |
| Wheel size | **166,207 bytes** |
| SHA-256 | `7fe5e1af99cef62f28d6f75a1cadbc2c5071883cccc5d85fcd6ba6398781b537` |

The CI run also completed the artifact upload step. The downloadable repository wheel is the canonical file for this record; the Actions artifact is retained as a secondary build output and is temporary.

## Download and verify

- [Published GitHub Release and downloadable assets](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/fastuuid-0.14.0-cp315-win64)
- [Wheel in this repository](../fastuuid-0.14.0-cp315-cp315-win_amd64.whl)
- [SHA256 manifest](fastuuid-0.14.0-cp315-windows-SHA256SUMS.txt)
- [GitHub Actions artifact](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49240972592/artifacts/16729636401)

The Actions artifact is temporary and is listed by GitHub as expiring on 13 January 2027. The wheel committed to this repository and the manifest are the durable project copies. Always verify the downloaded file against the manifest.

PowerShell verification:

```powershell
Get-FileHash .\fastuuid-0.14.0-cp315-cp315-win_amd64.whl -Algorithm SHA256
```

Install on a matching 64-bit Windows CPython 3.15 environment:

```powershell
py -3.15 -m pip install .\fastuuid-0.14.0-cp315-cp315-win_amd64.whl
```

## Separate local development verification

A separate local Windows x64 build was installed and tested during development:

- Complete local test suite: **98 passed**.
- UUID4 and UUID7 bulk generation, value types, versions, and uniqueness were checked.
- Multithreaded UUID4 and UUID7 generation was exercised across eight threads.
- The local wheel archive and SHA-256 were checked independently.

These checks concern a separate local build, not the CI wheel above. The CI result of 96 passed is the authoritative test result associated with the repository wheel. The local and CI wheels are different build outputs; their checksums must never be interchanged.

## Scope and limitations

- Verified target: CPython 3.15 standard ABI on Windows x86-64 only.
- No compatibility claim is made for `cp315t`, Linux, macOS, Windows ARM64, or Windows x86.
- A successful test suite does not guarantee every API, workload, or environment.
- No PyPI publication has been performed.
- The adapted wheel is published as a GitHub Release asset; it has not been published to PyPI.

## Licensing note

The upstream fastuuid `0.14.0` source declares BSD 3-Clause. Preserve its copyright notice, license text, and disclaimer when redistributing the wheel. The package-level license record is not a complete independent audit of every transitive Rust dependency or bundled component; consult the upstream lockfile and generated SBOM before making broader compliance claims.

This is a technical build record, not a warranty, security audit, or legal opinion.
