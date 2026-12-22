# Do high-threshold electrodes identify useful sites to turn off?

Independent post-publication scientific audit of Ning Zhou (2016), [*Monopolar Detection Thresholds Predict Spatial Selectivity of Neural Excitation in Cochlear Implants: Implications for Speech Recognition*](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0165476), PLOS ONE 11(10), e0165476. 22 December 2026.

## Abstract

**Objective.** We examined whether monopolar detection thresholds at 80 pulses per second (pps) predict spatial selectivity within an implanted ear and whether deactivating five high-threshold electrodes improves speech recognition.

**Methods.** Two AI readers independently extracted the published findings of Zhou (2016). We reconstructed measurements from the figures, compared six stimulus conditions and analyzed paired speech scores by ear and by listener. We checked the calculations in Python and R and verified selected mathematical implications in Lean 4.

**Results.** Across 24 sites in 11 ears, higher 80 pps thresholds were associated with shallower forward-masking slopes after centering within each ear (*r* = .84). Both 40 and 80 pps ranked 13 of 15 within-ear site pairs correctly. Across 12 ears in nine listeners, targeted deactivation lowered the mean speech reception threshold in noise by **4.01 dB** and increased word recognition in quiet by **11.16 percentage points** relative to clinical programming. The published gains were 4.01 dB and 11.14 points.

All six ears tested with both deactivation strategies favored targeted over random removal on both tasks. The mean advantages were 7.96 dB and 15.48 points. These ears belonged to five listeners. Exact two-sided sign-flip tests at the listener level gave *p* = .0625 for each outcome.

**Limitations.** The original workbook was unavailable. Figure readings are approximate, and the reported tests omit denominator degrees of freedom. Each control ear received only one random program.

**Conclusions.** The evidence supports a short-term average benefit over clinical programming. The advantage over random removal warrants replication. The results leave open whether 80 pps is optimal, whether neural interactions decreased and whether the number of independent information channels increased.

[Standalone abstract](ABSTRACT.md) · [Scientific review](REVIEW.md) · [Data provenance](DATA.md) · [Statistical checks](STATISTICAL_NOTES.md) · [Reproducibility](REPRODUCIBILITY.md)

## Four judgments

| Question | Evidence | Judgment |
|---|---|---|
| Does 80 pulses per second predict spatial selectivity? | Across 24 probes, r = .511 pooled and .837 after ear centering. Threshold adds .568 to R² beyond ear in a fitted model with total R² = .757. Both 40 and 80 pps agree with 13 of 15 within-ear pair orderings. | Strong association with a behavioral masking measure in these ears. Uniquely best rate, test–retest reliability and whole-array accuracy remain open. |
| Does switching off five selected sites beat the everyday map? | 10/12 ears improve in noise and 11/12 in quiet. Equal-person gains are 4.12 dB (95% CI 1.23–7.00) and 10.93 points (5.67–16.19). | Supported for the acute average effect of the tested program, including frequency reallocation. Individual benefit and the optimal number to remove remain uncertain. |
| Does selection beat five random removals? | All six directly paired ears favor selection on both tasks, by 7.96 dB and 15.48 points on average. The six ears represent five people. | Directionally strong for these maps. Person-level two-sided exact sign flips give p = .0625 for each outcome. One random program per ear provides limited evidence about the broader strategy. |
| Did neural interaction fall or independent channels increase? | No corresponding neural or map-specific overlap measurement was obtained. Several changes to stimulation and frequency allocation occur together. | Both mechanisms are possible. Neither follows from the speech gains. |

![Within-ear gains and direct program comparisons reconstructed from Figure 6](figures/speech.png)

A lower speech reception threshold is better. Gains are oriented toward the first map in each contrast. The clinical and selected group bars use twelve ears, while the random group bar uses six. Use [paired changes](results/per_ear.csv) for direct comparisons. Intervals here concern variation between sampled units under a paired t model. Graphical error is explored separately.

## Which statistical claims survive?

- **Table 3.** Under a 24-site, 11-ear fixed-intercept model, the two high-rate adjusted R² entries require negative signs. The printed 80 pps p < .0001 conflicts with the common ear-only baseline implied by the other rows. The reconstructed p is about .00019, still persuasive after six tests. The same four low-rate or short-duration conditions survive correction.
- **Speech tests.** The paper omits denominator degrees of freedom. With six complete ears and conventional F(2,10) and F(1,5) tests, three of six printed p values are incompatible with nearest rounding across their entire statistic bins. All six allow decimal truncation. The .05 decisions persist. Alternative fractional denominators also allow all six to round as printed. The analysis used historically is unresolved.
- **Recovering the fitted analyses.** Continuous noise scores fit the displayed tests very closely. A literal arithmetic average of two six-reversal runs creates a discrete constraint that fails the joint test under the stated tolerance. The quiet targeted-versus-clinical F also resists close reconstruction. Scoring, analysis files and denominator choices remain unresolved. [Detailed reconstruction](STATISTICAL_NOTES.md) · [Scoring constraints](GRID.md)

## Evidence and replication guide

| Start with | Continue with |
|---|---|
| [Scientific review](REVIEW.md) · [Best case for the paper](COUNTERREVIEW.md) | [Consequences for each claim and earlier audits](IMPACT_ASSESSMENT.md) · [Later studies, participant overlap and Lien 2025](FOLLOWUP.md) |
| [Original decision record](PROTOCOL.md) · [Sequence and six comparator repositories](AUDIT_HISTORY.md) | [Independent reading A](data/readers/A.md) · [Independent reading B](data/readers/B.md) · [All six figures](FIGURE_AUDIT.md) |
| [Masking and normalization](MASKING.md) · [Distance sensitivity](SPACING.md) | [GLMs](results/glm.csv) · [Correlations](results/pearson.csv) · [Holdouts](results/loo.csv) · [Selection algorithm](analysis/maps.py) · [Map checks](results/maps.csv) |
| [Speech contrasts](results/speech_summary.csv) · [Printed statistics](results/tails.csv) | [Statistical notes](STATISTICAL_NOTES.md) · [Analytic arguments](ANALYTIC_PROOFS.md) · [Formal proof status](PROOF_STATUS.md) |
| [Reproduction instructions](REPRODUCIBILITY.md) · [Release verification](RELEASE.md) · [Recorded run](verification/clean-full.txt) | [Python pipeline](analysis/run.sh) · [Base R checks](analysis/check.R) · [Lean replay](formal/replay.py) · [File hashes](SHA256SUMS) |

With [pinned Python packages](requirements.txt) and base R on PATH, run the following at the repository root.

```sh
python -B verify.py --challenge
```

The command rebuilds the numerical results and plots, compares 179 Python and R quantities, challenges four checks and checks the archived proof evidence. Add `--full` with the documented tools for two fresh Lean builds and six export checks per build. **The 68 theorems certify stated mathematical implications.** They do not verify any participant measurement or identify the historical analysis.

This is an AI-led review of public evidence, with two separate AI readings. No author confirmation or independent human peer review was obtained. It offers no individual programming advice and makes no allegation about intent.
