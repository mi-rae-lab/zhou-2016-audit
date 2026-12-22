# Zhou 2016 audit | Verification of the original audit

22 December 2026 · [Open the audit](README.md) · [Replication instructions](REPRODUCIBILITY.md)

This record covers the [verified audit snapshot](https://github.com/mi-rae-lab/zhou-2016-audit/commit/dbfae56945116d1e9dd762b4b6d1196571221fc0) that preceded the GitHub transfer. The four original commits begin with the [pre-analysis decision record](PROTOCOL.md). The hashes below identify the original local archives. GitHub generates its own archives with different packaging. Subsequent documentation commits add this record and the [abstract](ABSTRACT.md) and update navigation and repository history. All study inputs, code, results and proofs are unchanged.

| Object | Identifier |
|---|---|
| Main commit | `dbfae56945116d1e9dd762b4b6d1196571221fc0` |
| Git tree | `f3701ddade3cd1cbed2a14232219b0e654608363` |
| SHA-256 of SHA256SUMS | `6f58a087bc9da8fe02f9c81bb9ea7251f174d06595e9ac0d67177d8514323324` |
| SHA-256 of ZIP | `1a5e385c777abbacca4030831237bbd11c2e424065aa5b8a1f43445d529a7031` |
| SHA-256 of Git bundle | `119ef7b17d63ead7bb1cbfd8d9f13ecf4bdaef8dac136cf8711320e0bb220bb6` |

All 127 tracked files matched their ZIP entries byte for byte. The ZIP also passed extraction and checksum verification. A local clone of the Git bundle returned the release commit. The original repository, bundle clone and final verification clone passed Git object checks and the file manifest. All three working trees were clean. The six source JPEGs were checked against the pinned PDF. A separate check of the Lien supplement regenerated the same result files. The Zhou workbook remains unavailable.

## Verification of the four-commit snapshot

The transcript below is from a second fresh local clone with another empty home directory, the isolated Python and R installations and the shared Lean dependency cache described in the repository. The command was `python -B verify.py --challenge --full`. The output matches the [earlier computational run](verification/clean-full.txt) after allowing for parallel job order.

```text
File inventory, local links and package versions match.
Archived Lean evidence: 68 theorems, 2 builds and 6 replays each
F(1,12) 32 [0.0001061220135667724128 +/- 2.42e-24]
F(1,12) 5/2 [0.1398311000527183806 +/- 4.97e-20]
Recorded 179 base R checks.
Source checks and numerical controls passed.
Python and R agree on 179 keys. Largest absolute error 4.72e-10.
54 results files identical byte for byte.
3 figures files identical byte for byte.
Source checks and numerical controls passed.
Python and R agree on 179 keys. Largest absolute error 4.72e-10.
Four changed records rejected. Restored controls passed.
B Design OK
A Design OK
A Five OK
B Five OK
A Laws OK
B Laws OK
A FiveBounds OK
B FiveBounds OK
B Audit OK
A Audit OK
B six export replays passed
A six export replays passed
Archived Lean evidence: 68 theorems, 2 builds and 6 replays each
File inventory, local links and package versions match.
All requested checks passed.
```

## Verify this GitHub repository

With access to the repository, run the following commands. Use the [environment instructions](REPRODUCIBILITY.md) for the Python, R and Lean checks.

```bash
git clone https://github.com/mi-rae-lab/zhou-2016-audit.git
cd zhou-2016-audit
git fsck --full
sha256sum --check --quiet SHA256SUMS
git diff --exit-code dbfae56945116d1e9dd762b4b6d1196571221fc0 HEAD -- analysis data figures formal results verification verify.py requirements.txt proof_status.json PROTOCOL.md
```
