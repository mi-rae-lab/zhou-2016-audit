# Formal verification record

**68 named Lean theorems passed.** Lean 4.37.1 (commit `6be762c4573d467cf3159beda61a8e74cc269a36`) and mathlib v4.37.1 ([locked revision](formal/lake-manifest.json)) were used. [Statements and dependencies](proof_status.json) come from compiled terms, with file, line, type, direct constant names and transitive axioms. [Two runs](formal/replay.json) record the tools, negative controls, binary hashes, imported library fingerprints and export digest.

| Source | Roots | What passed | Boundary |
|---|---:|---|---|
| [Five](formal/Five.lean) | 17 | F(1,5) positive coordinate, mass, original density integral, decreasing closed tail | Specified densities |
| [FiveBounds](formal/FiveBounds.lean) | 13 | Rational arctan bounds and four full display classifications | Given statistics, reference law and precision |
| [Laws](formal/Laws.lean) | 15 | F(2,10) density and tail, F(1,12) transformed kernel, two certified cuts and nested inconsistency | Beta-coordinate derivation and original model use are external |
| [Design](formal/Design.lean) | 20 | Adjusted signs, partial and incremental identities, paired comparisons, quiet-score inequality, examples | Formula inputs, dimensions and selected exact inequalities |
| [Audit](formal/Audit.lean) | 3 | Both omnibus display classifications and conversion of the quiet box to a paired-F exclusion | Assumed bins, six paired differences and positive variance |

The root count excludes imported lemmas. Sixty-seven roots use only the standard trio `propext`, `Classical.choice` and `Quot.sound`. One uses no axioms. [The compiler inventory](formal/Inventory.lean) checks compiled names in the Zhou namespace against the source list. No proof placeholders, additional axioms or native decision procedures were used. The negative control changes .01753 to .01853 at the quiet lower bound and requires proof failure.

[The verifier](formal/replay.py) compiles every module twice with warnings as errors in separate empty directories. It performs module checking and exports the dependency closure with leanexport. Both exports were 290,241,251 bytes with SHA-256 `63c4aae7c069d35840dbecb19e22f1e858d1fabc71ad8c3c483ea2808a705f33`. Each was accepted by leanchecker, leanchecker-paranoid, lean4lean, con-ron, con-leche and nanoda_bin. The executables share mathematical input and some infrastructure. Six accepting programs are not six human reviews. The release rerun used a fresh local clone and shared precompiled mathlib. [Execution details](REPRODUCIBILITY.md)

**Outside the guarantee** are source access, all measurement values and calibration, the assumed study models, test selection, the t(11) tail evaluation, bootstrap, lattice enumeration, the general F derivation, numerical optimization, literature review, claims of independence and medical interpretation. Read [analytic arguments](ANALYTIC_PROOFS.md) for the distinction between theorem, paper derivation and calculation. Passing the archived evidence check alone does not rerun Lean.
