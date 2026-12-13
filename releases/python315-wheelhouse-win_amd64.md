# CPython 3.15 Wheelhouse — Windows x64 (additional wheels)

This release is intended to collect additional Python packages for CPython 3.15 on 64-bit Windows.

It contains nine additional wheel files:

- chess 1.11.2
- diskcache 5.6.3
- feedgen 1.0.0
- holehe 1.61
- inflate64 1.0.4
- llama_cpp_python 0.3.38 (upstream Vulkan-enabled Windows wheel)
- outlines_core 0.2.14
- pybcj 1.0.8
- sgmllib3k 1.0.0

The libtorrent 2.1.3 wheel is published separately:
https://github.com/nikitinsergey1998-debug/python315-wheelhouse/releases/tag/libtorrent-2.1.3-cp315-win_amd64

## Verification status

The archives passed ZIP CRC checks, and all files matched their wheel RECORD entries for size and SHA-256. The wheel tags were accepted by a CPython 3.15 Windows x64 environment.

This is archive-level verification only. It does not claim clean-environment dependency resolution, installation/import success, runtime testing of all packages, or broad Windows compatibility.

The full inventory, SHA-256 manifest, licensing notes, and limitations are documented here:
https://github.com/nikitinsergey1998-debug/python315-wheelhouse/blob/main/docs/WHEELHOUSE_CPYTHON315_WIN_AMD64.md

## Important licensing notes

- holehe 1.61 is identified as GPL-3.0 by PyPI and its upstream repository. The wheel omits a license file; the corresponding GPL-3.0 text is provided in the repository.
- sgmllib3k 1.0.0 is identified as BSD by PyPI metadata, but its wheel contains no license text and downstream package records do not agree on the license identifier. See the catalog note.
- All packages remain under their respective upstream licenses. This project does not relicense them.
