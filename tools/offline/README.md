# Offline Python wheels

These are the pinned wheels from `repro-bundle/requirements.lock`, for
**CPython 3.13 on x86_64 Linux** (manylinux). They are shipped so the
README reproduction path can run with the network off.

Install from the package root, after copying `repro-bundle` to a work
directory (see the top-level README):

```bash
python3 -m venv .venv
.venv/bin/pip install --no-index --find-links /path/to/this/wheelhouse \
  --require-hashes -r /path/to/repro-bundle/requirements.lock
```

On another platform or Python version, do not use these wheels. Build
your own directory of pins instead (needs network once):

```bash
pip download --only-binary=:all: --require-hashes \
  -r repro-bundle/requirements.lock -d /path/to/wheelhouse
```

Then install with `--no-index --find-links` as above. `SHA256SUMS` in
this folder must match the hashes already recorded in
`repro-bundle/requirements.lock`.

The wheels are redistributed unmodified under their own licences (see
`NOTICE`). Most are MIT, BSD, or Apache 2.0; the numpy wheel also
bundles OpenBLAS and libgfortran (GPL-3.0-or-later with the GCC Runtime
Library Exception) in `numpy.libs/`. They are not covered by this
package's MIT licence.

## Offline PDF rebuild (tectonic cache)

`build_pdf_offline.sh` rebuilds the public `paper/PAPER.pdf` with the
network off (`tectonic -X compile --only-cached`), from a hashed
tectonic cache archive that is kept outside this repository (TeX Live
files under several licences, mostly LPPL; not inventoried here).
`TECTONIC_CACHE_FILES.sha256` lists its 117 files. See the top-level
README, “Public PDF (optional)”, for the command and the expected sha.
