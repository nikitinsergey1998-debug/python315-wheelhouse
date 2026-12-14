# fastuuid 0.14.0 — CPython 3.15 Windows x64 adaptation

**Status:** locally built, installed, and tested; the GitHub Actions Windows x64 CPython 3.15 build and complete upstream test suite also passed. A GitHub Draft Release exists with the locally built Windows x64 wheel and SHA256 file attached; it has not been published as a public release and has not been uploaded to PyPI. It is a community adaptation, not an upstream fastuuid release.

## Package and provenance

- Upstream: [fastuuid/fastuuid](https://github.com/fastuuid/fastuuid)
- Upstream version/tag: `0.14.0`
- Source license: BSD 3-Clause; upstream notice is preserved in [BSD-3-Clause-fastuuid.txt](../licenses/BSD-3-Clause-fastuuid.txt).
- Python requirement declared upstream: `>=3.8`.
- Upstream Python classifiers stop at 3.14. This record documents a community build for CPython 3.15; it does not imply that upstream has declared official Python 3.15 support.
- Build target: CPython 3.15 standard GIL ABI (`cp315`), Windows x86-64 (`win_amd64`).
- Free-threaded ABI (`cp315t`) and other operating systems/architectures have not been built or tested in this record.
- Upstream source ref: `0.14.0`; local adaptation changes are described below.
- No upstream repository changes were made.

## Adaptation

The upstream release pins PyO3 `0.26`, which rejects Python 3.15 because its configured maximum supported interpreter version is 3.14. The local adaptation updated the PyO3 dependency to `0.29.3` and applied the API adjustments required by that version:

- Replaced UUID crate's deprecated `Context` with `ContextV1` (import and constructor).
- Added `from_py_object` to the cloned PyO3 `#[pyclass]` declaration as required by the newer PyO3 API.
- Replaced six `Bound<PyAny>::downcast::<PyInt>()` calls with `cast::<PyInt>()`.
- Applied Rust formatting and corrected one source comment to plain ASCII.

The changes are limited to `Cargo.toml` and `src/lib.rs`. The upstream Python API and package version remain `0.14.0`; no upstream release was created.

## Build environment and artifact

| Property | Verified value |
|---|---|
| Python | CPython 3.15.3, standard GIL build, Windows x64 |
| Rust/Cargo | 1.100.1 |
| PyO3 | 0.29.3 |
| maturin | 1.16.0 |
| Build mode | `maturin build --release --interpreter <Python 3.15 executable>` |
| Wheel | `fastuuid-0.14.0-cp315-cp315-win_amd64.whl` |
| Wheel size | 166,538 bytes |
| SHA-256 | `3384238AE4744A13220CD444B389762F9B412D7980B9C1DE97C7AB8D2EA48595` |

The wheel metadata reports `Tag: cp315-cp315-win_amd64`. It contains the native extension, Python package files and type stub, `py.typed`, the upstream license under `.dist-info/licenses/LICENSE`, and a CycloneDX SBOM. The wheel's `METADATA` does not populate the legacy `License:` field; the upstream `Cargo.toml` declares `BSD3`, and the actual license text is included in the wheel. Do not infer a more detailed dependency-license audit from the presence of the SBOM alone.

## Verification performed

### Installation and test suite

The wheel was installed into the local CPython 3.15 environment. The complete upstream pytest suite was run after the final source cleanup:

```text
98 passed in 53.73s
```

No test failures or skips were reported.

Additional checks performed:

- Import and version check returned `fastuuid 0.14.0`.
- Bulk UUID4 and UUID7 methods generated 1,000 values per method; uniqueness, types, and UUID7 version were checked.
- A multithreaded stress test generated 80,000 UUID4 values and 80,000 UUID7 values across eight threads; all values in each set were unique and had the expected type/version.
- Wheel ZIP integrity check: `py -3.15 -m zipfile -t` returned `Done testing`.
- The SHA-256 was independently re-read with PowerShell `Get-FileHash` and matched the value above.
- The wheel installed and imported successfully on the tested Windows x64 host.

These results establish the stated local test coverage only. They do not prove compatibility with every Windows build, Python implementation, architecture, ABI, or workload.

#### GitHub Actions CI verification

A manual GitHub Actions run completed successfully:

- Run: [49225233287](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49225233287)
- Workflow commit: `d9ef9bd788efea080f740e7d69d72e078cb8ef82`
- Runner: `windows-latest`; CPython 3.15 standard GIL x64.
- All workflow steps succeeded, including the guarded compatibility patch, Rust formatting, wheel build, wheel installation/import, full upstream tests, archive integrity check, SHA256 generation, and artifact upload.
- Upstream test suite: `96 passed in 56.71s`.
- CI wheel: `fastuuid-0.14.0-cp315-cp315-win_amd64.whl`, 166,105 bytes.
- CI wheel SHA-256: `7b83465c3f18238b639ffd593977bc5400f5eed835780f4b095fd461a609e7a0`.
- Uploaded Actions artifact: `fastuuid-0.14.0-cp315-windows-x64`; retention expires 2027-01-13.

The CI-built wheel is not byte-identical to the separately built local wheel documented above; the sizes and SHA-256 values differ. Both builds passed their respective test suites (96 tests in CI and 98 locally). The GitHub Draft Release still contains the local wheel and its matching checksum, not the CI artifact. These are separate build outputs and their checksums must not be interchanged.

## Performance observations

The repository's local benchmark run showed substantial improvements over the standard-library `uuid.UUID` operations in several measured cases. Representative observed mean ratios on the test machine included approximately 6.5× for UUID4 generation, 12.1× for UUID7 generation, 10.5× for UUID3 generation, and 6.8× for parsing bytes. Eight-thread UUID4/UUID7 bulk methods were approximately 6.4×/10.7× faster than the corresponding standard-library benchmark cases.

These are machine- and benchmark-specific observations, not portable performance guarantees. Benchmark output contained outliers; consult the raw local benchmark report before drawing fine-grained conclusions. Pickle performance was close to parity (approximately 1.14× in the measured comparison).

## Reproduction

From the adapted source checkout, with Rust/Cargo and CPython 3.15 installed:

```powershell
$Python = py -3.15 -c "import sys; print(sys.executable)"
$Scripts = py -3.15 -c "import sysconfig; print(sysconfig.get_path('scripts'))"
& "$Scripts\maturin.exe" build --release --interpreter $Python
```

Install and run tests:

```powershell
py -3.15 -m pip install .\target\wheels\fastuuid-0.14.0-cp315-cp315-win_amd64.whl
py -3.15 -m pytest -v
py -3.15 -m zipfile -t .\target\wheels\fastuuid-0.14.0-cp315-cp315-win_amd64.whl
Get-FileHash .\target\wheels\fastuuid-0.14.0-cp315-cp315-win_amd64.whl -Algorithm SHA256
```

The test environment used `pytest`, `hypothesis`, `uuid7` (which provides the `uuid_extensions` import package used by the benchmark tests), and `pytest-benchmark`. These are test/benchmark dependencies, not declared runtime dependencies of the wheel.

## Licensing and redistribution notes

The upstream fastuuid `0.14.0` source declares `BSD3` and includes a BSD 3-Clause license. The full upstream license text is copied into this repository at [licenses/BSD-3-Clause-fastuuid.txt](../licenses/BSD-3-Clause-fastuuid.txt). The wheel also contains the upstream license text in its `.dist-info/licenses/` directory.

The repository records the package-level license and notice only. The presence of a CycloneDX SBOM does not by itself establish that every transitive Rust crate and every component in the final binary has been independently license-audited. Review the exact build dependency lock/resolution and SBOM before making broader compliance claims. Preserve the BSD notice and disclaimer when redistributing the wheel.

## Release status and limitations

- Local Windows x64 CPython 3.15 standard-ABI wheel: built, installed, and tested.
- GitHub Actions CI: passed on Windows x64 / CPython 3.15; see the CI verification section above.
- GitHub Draft Release: contains the locally built wheel and its matching SHA256 asset; public publication has not been performed.
- PyPI publication: **not performed**.
- A manual GitHub Actions workflow for a reproducible Windows x64 CPython 3.15 build is merged into the wheelhouse repository; it has not yet run. Other platforms and ABIs are outside its current scope.
- `cp315t`, Linux, macOS, Windows ARM64, and Windows x86: **not tested**.
- Upstream official Python 3.15 support: **not claimed**.

This is a technical build and verification record, not a warranty, security audit, or legal opinion.
