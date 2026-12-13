# Contributing

Thank you for helping improve the CPython 3.15 Wheelhouse.

We welcome reproducible compatibility reports, build fixes, documentation improvements, checksum corrections, and carefully researched package proposals.

## Before opening an issue

Please check the [package inventory](README.md#package-inventory), the relevant [release notes](https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases), and existing issues.

## Compatibility reports

Include as much of the following as possible:

- Exact Python version and implementation.
- ABI: standard CPython (`cp315`) or free-threaded CPython (`cp315t`).
- Operating system, version, and CPU architecture.
- Exact wheel filename and its SHA-256 digest.
- Installation command and complete error output.
- A minimal reproduction, expected result, and actual result.

Do not report a wheel as broken based only on a filename mismatch or an incompatible interpreter. Check the wheel tags first.

## Build and package contributions

For proposed build changes or new packages:

1. Identify the upstream project, exact version, source archive or commit, and license.
2. Explain why a CPython 3.15 wheel is useful or missing upstream.
3. Keep build inputs and toolchain versions explicit.
4. Preserve upstream source and behavior; document any patch.
5. Test the resulting wheel in a clean environment with the target interpreter and ABI.
6. Include relevant functional tests, not only an import check.
7. Record the wheel filename, platform tag, file size, and SHA-256.
8. State clearly which platforms and artifacts were actually tested and which were only produced by CI.

Do not claim that a platform or ABI is verified unless the corresponding artifact was installed and tested on that target or the exact CI test evidence is linked.

## Pull requests

Keep changes focused. Include:

- A short explanation of the problem and proposed fix.
- Links to upstream issues or documentation where relevant.
- Test commands and results.
- Updated package notes, inventory, and checksum manifests when artifacts change.

Please do not commit large wheel binaries to the Git source tree. Use GitHub Releases for distributable artifacts and keep reproducible build records in the repository.

## Licensing and attribution

Every package and bundled dependency remains subject to its upstream license and notice requirements. Include source links and required notices. Do not assume that the presence of a wheel in this repository grants additional rights to redistribute it.

## Scope and expectations

This is an independently maintained compatibility project, not an official CPython or upstream package release. Maintainer review and response times are best-effort.
