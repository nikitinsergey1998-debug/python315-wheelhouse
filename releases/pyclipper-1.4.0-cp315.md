# PyClipper 1.4.0 — CPython 3.15 wheels

## Package and source

- Upstream: [fonttools/pyclipper](https://github.com/fonttools/pyclipper)
- PyPI: [pyclipper 1.4.0](https://pypi.org/project/pyclipper/1.4.0/)
- Version: `1.4.0`
- Source ref: upstream `1.4.0`
- Python targets: CPython 3.15 standard ABI (`cp315`) and free-threaded ABI (`cp315t`)
- Build workflow: [pyclipper-cp315-wheels.yml](../.github/workflows/pyclipper-cp315-wheels.yml)

PyClipper provides Python bindings for the Clipper polygon clipping and offsetting library. It supports polygon intersection, union, difference, XOR, offsetting, and related geometry operations.

## Build result

GitHub Actions run [#49157523102](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49157523102) completed with conclusion **success** on 2026-12-13.

The workflow produced seven downloadable Actions artifacts:

| Artifact | Platform / contents | GitHub artifact ID | SHA-256 of artifact ZIP |
|---|---|---:|---|
| `pyclipper-wheels-windows-x64-x86` | Windows x64 and x86 | 16694666038 | `921ce67a9b2c986b0e57cb1055d2393fd8cc33c22fe29473eac4ee57e974cf3f` |
| `pyclipper-wheels-windows-arm64` | Windows ARM64 | 16694512092 | `24efabcc2f0d2f19b9e5b969da6de84c12540b8fd96f22198460a5fa8c9b8b98` |
| `pyclipper-wheels-linux-x86_64` | Linux x86-64 | 16694487282 | `8cbf0565b085a628c3d6de422ff0d59b9e96a17dd646caa33801e9273440a75f` |
| `pyclipper-wheels-linux-i686` | Linux i686 | 16694558080 | `c6142829f885e6f150a2413dfb2459682a2c6fc6a803ee0ff4d7eca3fd9c8ad` |
| `pyclipper-wheels-linux-aarch64` | Linux ARM64 | 16694816037 | `8d83f6d5ad7998b4f03f4b122ff71bcc33b681ccb7892bf8b2cd1afc18000141` |
| `pyclipper-wheels-macos-intel` | macOS Intel | 16693718528 | `b8bf626d81a584de0524150a46f3f73e584021356ee458bfa0827f8ac777a132` |
| `pyclipper-wheels-macos-arm64` | macOS Apple Silicon | 16694916176 | `84679745808faed61a6a809ab1f45ded76aeda42b4a39118b95eff64f6414a77` |
| `pyclipper-sdist` | Source distribution | 16694317801 | `42f58c4d75cb78d2e2d29eb1eeb872c247897f2c63cd0b30fdd8981eb47a60e5` |

These SHA-256 values are GitHub's artifact ZIP digests, not checksums of individual wheel files. The artifact ZIPs are temporary Actions downloads and are scheduled to expire on 2027-01-12. They are not yet permanent GitHub Release assets.

## Windows x64 installation

For a normal 64-bit CPython 3.15 installation, download the [Windows x64/x86 artifact](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49157523102/artifacts/16694666038), extract it, and install the standard-ABI x64 wheel:

```powershell
py -3.15 -m pip install .\pyclipper-1.4.0-cp315-cp315-win_amd64.whl
```

Do not install a `cp315t` wheel into a standard GIL-enabled interpreter. Select the wheel whose ABI and architecture match your Python installation.

## Local verification

The standard Windows x64 wheel was installed on Windows 11 x64 using CPython 3.15. The installation completed successfully:

```text
Successfully installed pyclipper-1.4.0
```

The import/version check returned:

```text
PyClipper: 1.4.0
```

A real polygon intersection operation was then executed. Two overlapping 100×100 squares were intersected; the returned polygon represented the expected 50×50 overlap:

```powershell
py -3.15 -c "import pyclipper; p=pyclipper.Pyclipper(); p.AddPath([(0,0),(100,0),(100,100),(0,100)],pyclipper.PT_SUBJECT,True); p.AddPath([(50,50),(150,50),(150,150),(50,150)],pyclipper.PT_CLIP,True); r=p.Execute(pyclipper.CT_INTERSECTION); print('Пересечение:',r); print('ТЕСТ ПРОЙДЕН' if r else 'ОШИБКА')"
```

Observed result:

```text
Пересечение: [[[100, 100], [50, 100], [50, 50], [100, 50]]]
ТЕСТ ПРОЙДЕН
```

**Confirmed locally:** installation, import, version, and polygon-intersection operation for `pyclipper-1.4.0-cp315-cp315-win_amd64.whl`.

The workflow also runs a geometry smoke test inside cibuildwheel for supported build targets. Linux i686's container test is explicitly skipped because its isolated container cannot reach PyPI to bootstrap the test environment; the wheel build itself completed. The local Windows x64 test does not prove every platform/ABI artifact has been installed and tested independently.

## Reproducibility and release

The workflow builds from the upstream source tag and uploads wheels for each configured platform/architecture. To create permanent release assets, push a version tag such as `v1.4.0-cp315.1`; the workflow's release job will gather the artifacts, calculate per-file SHA-256 checksums, and publish them.

Until that tagged release is created, use the Actions artifact links above. Do not treat temporary artifact ZIP digests as individual wheel checksums.

## Provenance and licensing

The wheels are community builds from the upstream PyClipper source. This repository is not an official upstream release. Review the upstream project license and notices before redistribution.
