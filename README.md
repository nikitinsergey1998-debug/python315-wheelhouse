<p align="center"><img src="assets/wheelhouse-banner.svg" alt="Python 3.15 Wheelhouse — reproducible builds and verifiable releases" width="100%"></p>

# Python 3.15 Wheelhouse

<p align="center">
  <strong>CPython 3.15 wheels. Reproducible builds. Verifiable releases.</strong><br />
  A community-maintained collection of Python wheels, build workflows, checksums, and compatibility evidence.
</p>

<p align="center">
  <a href="https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases"><img src="https://img.shields.io/github/v/release/nikitinsergey1998-debug/python315-wheelhouse?display_name=tag&label=latest%20release" alt="Latest release"></a>
  <a href="https://img.shields.io/badge/Python-3.15-blue"><img src="https://img.shields.io/badge/Python-3.15-blue" alt="Python 3.15"></a>
  <a href="https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions"><img src="https://img.shields.io/badge/builds-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white" alt="GitHub Actions"></a>
  <a href="https://github.com/nikitinsergey1998-debug/python315-wheelhouse/issues"><img src="https://img.shields.io/badge/contributions-welcome-brightgreen" alt="Contributions welcome"></a>
</p>

---

## The project

Python moves forward. Native packages need time to catch up.

**Python 3.15 Wheelhouse** helps bridge that gap by building, collecting, and documenting wheels for selected packages that do not yet provide suitable CPython 3.15 distributions upstream.

We focus on more than producing a wheel file: each package should have a traceable source, a clear platform and ABI target, installation checks, and honest notes about what was—and was not—tested.

## At a glance

| | Current collection |
|---|---:|
| Package distributions | **13** |
| Published wheel files | **38** |
| GitHub Releases | **4** |
| Target interpreter | **CPython 3.15** |
| Build and release records | **Included** |

<sub>Snapshot: 14 December 2026. The catalog tracks 13 distributions; 38 wheel files across four GitHub Releases remain published. The fastuuid Windows x64 wheel has passed CPython 3.15 CI tests and is published as a dedicated GitHub Release.</sub>

## Get a wheel

**[Browse all downloadable releases →](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases)**

1. Open Releases and select the package you need.
2. Match the wheel to your Python version, ABI, operating system, and architecture.
3. Download the .whl file and verify its SHA-256 checksum when a manifest is provided.
4. Install the downloaded file:

~~~powershell
py -3.15 -m pip install ./package-version-cp315-cp315-win_amd64.whl
~~~

### Understand wheel tags

| Tag | Meaning |
|---|---|
| **cp315** | Standard CPython 3.15 (GIL build) |
| **cp315t** | Free-threaded CPython 3.15 |
| **win_amd64** | 64-bit Windows x86-64 |
| **win_arm64** | Windows ARM64 |
| **py3-none-any** | Pure-Python, platform-independent wheel |

**Important:** cp315 and cp315t target different ABIs and are not interchangeable. Always check the complete wheel filename.

## Package collection

| Package | Version | Download / build |
|---|---:|---|
| [libtorrent](https://github.com/arvidn/libtorrent) | 2.1.3 | [Windows x64 release](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/libtorrent-2.1.3-cp315-win_amd64) |
| [LZ4](https://github.com/python-lz4/python-lz4) | 4.4.5 | [Windows x86, x64, ARM64 · cp315 / cp315t](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/lz4-4.4.5-cp315-windows) |
| [PyClipper](https://github.com/fonttools/pyclipper) | 1.4.0 | [Multi-platform Actions artifacts](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49157523102) |
| [fastuuid](https://github.com/fastuuid/fastuuid) | 0.14.0 | [CPython 3.15 Windows x64 Release](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/fastuuid-0.14.0-cp315-win64) · [CI build](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49240972592) · [build record](releases/fastuuid-0.14.0-cp315-windows.md) · [SHA256 manifest](releases/fastuuid-0.14.0-cp315-windows-SHA256SUMS.txt) |
| chess | 1.11.2 | [Release assets](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/python315-wheelhouse-2026.12.13) |
| diskcache | 5.6.3 | [Release assets](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/python315-wheelhouse-2026.12.13) |
| feedgen | 1.0.0 | [Release assets](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/python315-wheelhouse-2026.12.13) |
| holehe | 1.61 | [Release assets](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/python315-wheelhouse-2026.12.13) |
| inflate64 | 1.0.4 | [Release assets](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/python315-wheelhouse-2026.12.13) |
| llama-cpp-python | 0.3.38 | [Release assets](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/python315-wheelhouse-2026.12.13) |
| outlines-core | 0.2.14 | [Release assets](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/python315-wheelhouse-2026.12.13) |
| pybcj | 1.0.8 | [Release assets](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/python315-wheelhouse-2026.12.13) |
| sgmllib3k | 1.0.0 | [Release assets](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/python315-wheelhouse-2026.12.13) |

This index is not a blanket compatibility guarantee. Some artifacts are locally tested, some are CI-produced, and some are upstream binaries mirrored without modification. Detailed records distinguish these cases.

## ONNX Runtime — CPython 3.15 compatibility work

[ONNX Runtime](https://github.com/microsoft/onnxruntime) is being evaluated as a multi-platform native build for the standard CPython 3.15 ABI (`cp315`). This is an independent community compatibility effort; it is not an official Microsoft build and does not imply upstream support.

### Planned build matrix

| Platform | Architecture | Intended wheel platform tag | Status |
|---|---|---|---|
| Windows | x86-64 | `win_amd64` | CI validation |
| Windows | ARM64 | `win_arm64` | CI validation |
| Linux | x86-64 | `manylinux_2_28_x86_64` | CI validation + auditwheel repair |
| Linux | ARM64 | `manylinux_2_28_aarch64` | CI validation + auditwheel repair |
| macOS | Intel x86-64 | `macosx_*_x86_64` | CI validation |
| macOS | Apple Silicon ARM64 | `macosx_*_arm64` | CI validation |

The workflow targets the CPU execution provider only. CUDA, DirectML, ROCm, training packages, free-threaded CPython (`cp315t`), and other optional execution providers are outside this initial build matrix.

### Build workflow and evidence

- Workflow: [onnxruntime-cp315.yml](.github/workflows/onnxruntime-cp315.yml)
- Working branch: [onnxruntime-cp315-ci](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/tree/onnxruntime-cp315-ci)
- Upstream source: [microsoft/onnxruntime](https://github.com/microsoft/onnxruntime), default tag `v1.32.0`; the selected tag can be changed with the manual workflow input.
- Build method: upstream `tools/ci_build/build.py`, CMake, and platform-native toolchains.
- Validation: install the produced wheel, import `onnxruntime`, and confirm `CPUExecutionProvider` is available.
- Linux wheels are passed through `auditwheel repair` for the declared manylinux 2.28 policy before artifact upload.
- Successful jobs upload separate, temporary GitHub Actions artifacts. No ONNX Runtime wheel is considered released until its artifact, wheel tags, checksum, installation, and runtime checks have been reviewed.

The first matrix attempt ([run #2](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/runs/49251423100)) failed before compilation because the workflow omitted the required `--build_dir` argument. That workflow defect has been corrected. The failed attempt is not evidence of an upstream Python 3.15 incompatibility. Current status and subsequent attempts are available in [GitHub Actions](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions/workflows/onnxruntime-cp315.yml).

## Quality and verification

We aim to publish useful evidence alongside every build:

- **Build context** — upstream version, source revision, toolchain, and configuration.
- **Compatibility** — Python ABI, operating system, and CPU architecture.
- **Integrity** — SHA-256 checksums for published artifacts where available.
- **Installation** — clean-environment installation and import checks.
- **Functionality** — package-specific smoke tests and documented limitations.

A successful import or smoke test does not mean every API or environment has been exhaustively tested. Read the relevant package record before production use.

## Project documentation

| Resource | Details |
|---|---|
| [License (MIT)](LICENSE) | Applies to original project materials authored for this repository; see scope note below |
| [Full project and package notes](PROJECT_DETAILS.md) | Detailed package descriptions, build records, commands, and verification history |
| [Test results](docs/TEST_RESULTS.md) | Libtorrent test scope and results |
| [Wheelhouse catalog](docs/WHEELHOUSE_CPYTHON315_WIN_AMD64.md) | Artifact details, checksums, and licensing notes |
| [Contribution guide](CONTRIBUTING.md) | How to report issues and contribute |
| [Third-party notices](THIRD_PARTY_NOTICES.md) | Upstream components, licenses, and notices |
| [License audit](docs/LICENSE_AUDIT.md) | Package-by-package license review and open compliance checks |
| [GitHub Actions](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/actions) | Build workflows and CI artifacts |
| [Releases](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases) | Published wheels and release notes |

## Help improve compatibility

Found a wheel that fails to install? Know a package that needs CPython 3.15 support? Contributions are welcome.

- [Report a wheel compatibility issue](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/issues/new?template=wheel-compatibility.yml)
- [Read the contribution guidelines](CONTRIBUTING.md)

Include the exact wheel filename, Python version, ABI, operating system, architecture, SHA-256 (if available), and complete error output when reporting a problem.

## License scope, project status, and disclaimer

The repository's MIT license applies only to original project materials that are authored for this repository and that the project maintainer has the right to license, such as original documentation, build scripts, and workflow/configuration files, unless a file states otherwise.

**The MIT license does not automatically apply to third-party packages, upstream source code, wheel contents, bundled libraries, or runtime components.** Those materials remain subject to their own licenses, copyright notices, and redistribution conditions. Consult [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and the relevant package records before redistributing artifacts. The notices file currently documents specific components and should not be treated as a complete license audit of every distribution in the collection.

This is an independent community project. It is not an official CPython release channel and is not affiliated with or endorsed by upstream package maintainers. Artifacts are provided "as is", without warranty.

---

<p align="center"><sub>Built in the open · Tested where possible · Documented honestly</sub></p>
