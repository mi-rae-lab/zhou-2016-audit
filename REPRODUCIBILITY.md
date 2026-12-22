# Reproduce the audit

## What was run

The [full run log](verification/clean-full.txt) comes from a local, non-hardlinked Git clone of the [computational revision](AUDIT_HISTORY.md) `b27535a6a2a3a5c1052a3fa8031e3fc7408007bf`. The repository had no uncommitted files after verification. A new Python environment, a freshly extracted base R package, a separate home directory and an empty inherited environment were used. The host was Ubuntu 26.04.1 LTS x86-64. The Python interpreter, operating system libraries, Lean binaries and imported mathlib cache were shared. Project Lean modules were built from source twice. There was no fresh operating system installation or remote CI job.

| Check | Observed result |
|---|---|
| [Input and output manifest](SHA256SUMS), dependency versions and local document links | Passed |
| [Pipeline](analysis/run.sh) starting with just analysis/ and data/ in a temporary directory | 54 CSV files and 3 PNGs matched byte for byte |
| [R model and test calculations](analysis/check.R) versus [Python](analysis/compare.py) | 179 named values agreed. Maximum absolute difference 4.72 × 10⁻¹⁰. Relative tolerance 2 × 10⁻⁹ and absolute tolerance 10⁻¹⁴. |
| Four deliberate changes in a disposable copy | Altered F transcription, missing R key, invalid map flag and changed constructed SRT value each rejected. Restored inputs passed. |
| Two empty Lean build directories | 68 statements and their axiom inventories agreed. Both rejected the false bound. Two byte-identical exports passed six checkers apiece. |

These checks reproduce the audit starting from published materials, analyst markings and recorded extractions. They cannot demonstrate faithful perception of every marker. The R and Python branches use the same digitized measurements. R independently fits ordinary linear models and recomputes correlations, speech tests and distribution tails. It does not redigitize the figures or duplicate every simulation. [Evidence boundaries](DATA.md) · [Proof scope](PROOF_STATUS.md)

## Numerical verification

Use Bash, coreutils, CPython 3.14.4 and base R 4.5.2 with `Rscript` on PATH. No CRAN packages are required. Keep dependency downloads outside the checkout. At the repository root, with uv installed, run the following.

```bash
sha256sum --check --quiet SHA256SUMS
WORK=$(mktemp -d)
uv venv --python 3.14.4 "$WORK/env"
source "$WORK/env/bin/activate"
uv pip install --python "$WORK/env/bin/python" -r requirements.txt
python -B verify.py --challenge
```

The [16 package pins](requirements.txt) include the release dependencies. For a prefilled wheel directory, set `WHEELS` to its absolute path. The following two lines check the [release wheel list](verification/wheels.sha256) and replace the online installation line above.

```bash
(cd "$WHEELS" && sha256sum -c -) < verification/wheels.sha256
uv --no-cache pip install --offline --no-index --find-links "$WHEELS" --python "$WORK/env/bin/python" -r requirements.txt
```

For the optional Ubuntu route, obtain `r-base-core_4.5.2-1ubuntu2_amd64.deb` and set `DEB` to its path. Run these lines before verification. The [helper](verification/prepare-r.sh) checks SHA-256, unpacks to a new absolute directory and provides a wrapper supporting the single script argument used here. It requires dpkg-deb and the host runtime libraries.

```bash
bash verification/prepare-r.sh "$DEB" "$WORK/r"
export PATH="$WORK/r/bin:$PATH"
```

The [verifier](verify.py) checks the full file set before and after the run. It skips Git internals, .venv, .lake, Python caches and the checksum list itself. Extra files, including local logs in the checkout, can fail the check. A digest list provides integrity relative to a trusted copy. It cannot authenticate itself. Keep assertions enabled. Strict bytes may vary with architecture, BLAS, fonts or optimizer versions. Compare the intermediate CSVs and diagnose a discrepancy before updating a reference file.

For development in a disposable copy, `bash analysis/run.sh` writes results and plots in place. The workflow digitizes sites and speech, recovers masking and distance alternatives, checks the printed statistics, fits models, compares maps, enumerates scoring grids, analyzes sensitivity, recalculates the later synthesis and plots results. R runs before the final validation. Scripts carry fixed seeds where sampling is used. [Source figure guide](FIGURE_AUDIT.md)

## Source cross-checks

Use the pinned external files described in [DATA](DATA.md). The first two checks were run. The third is a future intake check only. Do not put the files inside the release tree. The second command regenerates the two Lien CSVs, so use a disposable copy.

```bash
python -B verification/check_sources.py /path/to/paper.pdf
python -B analysis/meta.py /path/to/41598_2025_9610_MOESM1_ESM.xlsx
python -B analysis/workbook.py /path/to/PlosOne_raw_data_with_map2_results_V2.xlsx
```

The first command needs Poppler's pdfimages. It checks the PDF digest and all six embedded JPEG streams. The second requires agreement with 14 source rows from Lien's supplement. The third checks the Dryad inventory against bytes and inspects sheet structure. It does not rerun the study from a workbook.

## Fresh formal checks

The archived evidence alone can be checked with `python3 -B formal/replay.py --quick` using the Python standard library. The default numerical verification includes that check. To compile the proofs, use [Lean 4.37.1](https://github.com/leanprover/lean4/releases/tag/v4.37.1), [mathlib](https://github.com/leanprover-community/mathlib4/tree/58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf) and the dependencies pinned by [Lake](formal/lake-manifest.json). With Elan and a network connection, prepare the dependency cache first.

```bash
(cd formal && lake exe cache get)
python -B formal/replay.py --compile-only
python -B verify.py --challenge --full
```

The standalone compile command is optional before a full run. It requires Lean and leanchecker. The [replay script](formal/replay.py) compiles Design, Five, Laws, FiveBounds and Audit in that order in each temporary directory, inspects the theorem inventory and tests an intentionally false strict bound. Full mode additionally requires leanexport, leanchecker with export support, leanchecker-paranoid, lean4lean, con-ron, con-leche and nanoda_bin on PATH. It exports the proof closure twice, compares the export digests to one another and to the recorded value, and requires all twelve replay processes to succeed. Allow several GB of temporary disk space. The proof-only equivalent is `python -B formal/replay.py`. For the numerical checks plus fresh compilation without the exports, use `python -B verify.py --challenge --compile-only`.

The recorded run used the offline route. Set `AUDIT_LEAN_DEPS` to the absolute directory containing these paths.

```text
lean-4.37.1-linux/bin/
mathlib4-4.37.1/lake-manifest.json
mathlib4-4.37.1/.lake/build/lib/lean/
packages/<each locked dependency>/.lake/build/lib/lean/
```

The offline route checks the compiler revision and transitive manifest. It relies on precompiled imports. The [run record](formal/replay.json) includes executable hashes and a footprint of imported module files. Current runs compare the theorem inventory and proof export, without requiring the same binary hashes. The checker programs, dependencies, proof exports and Python wheels are external to this repository.

With the folders above provisioned and a clean clone as the working directory, the equivalent isolated invocation is

```bash
mkdir "$WORK/home"
env -i HOME="$WORK/home" LANG=C.UTF-8 \
  PATH="$WORK/r/bin:$WORK/env/bin:/usr/bin:/bin" \
  AUDIT_LEAN_DEPS="$AUDIT_LEAN_DEPS" \
  python -B verify.py --challenge --full
git status --porcelain
```

Maintainers can replace proof evidence with `python formal/replay.py --record` and rebuild the checksum list with `python verify.py --seal` after reviewing intentional changes. Neither command is part of user verification. Review the Git diff and rerun the verifier in a clean clone after any change.
