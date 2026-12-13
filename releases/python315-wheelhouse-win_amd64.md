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

The nine wheels passed ZIP CRC and RECORD hash/size checks. Their tags were accepted by CPython 3.15.3 Windows x64. A dependency-resolution dry run completed successfully; all nine wheels installed in a temporary environment, all nine imports passed, and nine basic functional smoke tests passed. `pip check` reported no broken requirements.

The llama-cpp-python Vulkan DLL loaded, and the backend detected the host's NVIDIA GeForce RTX 3050 with GPU offload support. No LLM model inference was performed. These checks do not establish broad Windows compatibility or substitute for each project's full upstream test suite.

The full inventory, SHA-256 manifest, licensing notes, and limitations are documented here:
https://github.com/nikitinsergey1998-debug/python315-wheelhouse/blob/main/docs/WHEELHOUSE_CPYTHON315_WIN_AMD64.md

Standalone checksum file: https://github.com/nikitinsergey1998-debug/python315-wheelhouse/blob/main/releases/SHA256SUMS-python315-win_amd64.txt

## Important licensing notes

- holehe 1.61 is identified as GPL-3.0 by PyPI and its upstream repository. The wheel omits a license file; the corresponding GPL-3.0 text is provided in the repository.
- sgmllib3k 1.0.0 has inconsistent metadata: PyPI says BSD, while Debian's source copyright record identifies PSF-2 for the package files. The repository includes the PSF-2 notice at `licenses/PSF-2.0-sgmllib3k.txt`; see the catalog note.
- All packages remain under their respective upstream licenses. This project does not relicense them.
