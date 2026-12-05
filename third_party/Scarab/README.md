# Scarab backend with the Jonaex load-order fix

Scarab by **FiendishDrWu** is distributed under the [MIT license](LICENSE.txt).
Jonaex LTD maintains a small patched build, **v1.9.8-jonaex.1**, based on upstream
v1.9.8 at commit `d230c158a0ddedc573f1a4fd894778b2299ffca9`.
The build fixes [Scarab issue #7](https://github.com/FiendishDrWu/Scarab/issues/7).
It is a Jonaex derivative, not an official FiendishDrWu release, and does not
carry the upstream executable's signature. Original author/license notices
are retained. The executable identifies itself as a Jonaex patched build.

The included [source snapshot](source/) contains the locked upstream dependency
graph and minimal changes described in [PATCHES.md](PATCHES.md). It includes
the icon required by upstream's Windows build; upstream release automation and
unneeded artwork are omitted. No separate Scarab checkout is required.

Run `python tools/bundle_scarab.py` to run Rust tests and build the release EXE.
Rustup stable, its `rust-docs` component and Windows C++ build tools are required.
The build includes upstream's dependency notices and the exact compiler's Rust
standard-library notices. `BUILD-INFO.json` records source hashes, compiler
version and output hashes. Backend digests are generated into an editor module
before Nuitka compilation, so runtime verification uses digests embedded in the
editor EXE. The app does not fetch executables or source at runtime.

- Source: https://github.com/FiendishDrWu/Scarab/tree/v1.9.8
- Release: https://github.com/FiendishDrWu/Scarab/releases/tag/v1.9.8

Bundled generation runs a verified copy from
`%LOCALAPPDATA%/MW5SaveEditor/Scarab/v1.9.8-jonaex.1/` so output works even when the editor
is installed in a folder that cannot be written to. Custom Scarab paths and
existing external catalog folders still work. Generation is explicitly started
from **Catalogs → Generate with Scarab** and reads the game/mod installation.

If a saved custom-executable setting points to the exact unpatched official
v1.9.8 binary, the editor selects the fixed bundle instead. Other custom
executables and explicit manual selections remain supported.

`python tools/test_scarab_backend.py` tests actual CLI generation with synthetic
manual/Workshop metadata and the editor's real generation wrapper. It also
checks catalog preservation after invalid input and integer/decimal equivalence.
