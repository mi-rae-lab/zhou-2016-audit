# Scientific review

**The strongest result is a short-term improvement over the everyday clinical program.** There is also substantial evidence of a within-ear association between low-rate thresholds and forward masking. The observed advantage over random removal is consistent across six ears but comes from only five people, with one random program per ear. Neural independence was never measured.

This assessment concerns [Zhou (2016)](https://doi.org/10.1371/journal.pone.0165476). The estimates below come from published figures. [Data status](DATA.md) explains why they cannot certify the Dryad workbook. [Independent reader A](data/readers/A.md) and [reader B](data/readers/B.md) cover the complete record. See the [strongest defense](COUNTERREVIEW.md) and [impact by claim](IMPACT_ASSESSMENT.md).

## 1. How useful is an 80 pps threshold?

The clinically relevant prediction is which of two sites in the **same ear** has a shallower masking pattern. A shallower, less negative slope means that masking falls less with distance. It is an indirect measure of spread. Positive slopes can arise when the largest elevation occurs away from the probe. Current level, masker loudness balancing, temporal recovery and electrode spacing can all influence the slope.

The paper used 900 pps maskers for 300 ms, a 10 ms gap and a 20 ms probe. The [raw and normalized curves](MASKING.md) support division by the on-site elevation. A linear slope compresses nonmonotone profiles and the two sides sometimes contain different numbers of points. [A published spacing sequence](SPACING.md) closely reproduces 22 of 24 plotted averages. The S1L discrepancy limits a claim of exact reconstruction. An unequal-variance side comparison is consistent with the reported nonsignificance. A paired comparison is sensitive to distance assumptions, edge rules and clustering. This leaves the appropriateness of averaging the sides unsettled.

![Centered threshold relation and bootstrap correlations](figures/thresholds.png)

### What predicts what?

At 24 sites in 11 ears from nine people, the reconstructed 80 pps threshold has pooled Pearson r = .511. After centering both variables in each ear, r = .837. A 1 dB higher threshold corresponds to a 0.069/mm shallower slope, conventional 95% interval 0.041 to 0.098. The ear-only model explains .188 of the total variance. Adding threshold gives R² = .757, an increase of .568. The partial R² is .700 of the variance left after ear centering. The adjusted full-model estimate is .534, close to the printed .526. None of these values is a stand-alone prediction accuracy for new listeners.

- **Rank.** Each low rate agrees with the slope ordering for 13 of 15 within-ear pairs. Both reverse S1R E13 versus E1 and S10R E1 versus E13. The threshold separations at 80 pps are only about 0.60 and 0.41 dB. These pairs qualify a literal reading of the discussion's universal ordering, especially given marker overlap and measurement variability. Nine of eleven ears show complete agreement. [All pairs](results/ordering.csv)
- **Stability.** 80 pps leads on adjusted R² in every leave-one-person-out fit and all 18 alternative masking reconstructions. Its coefficient ranges from .062 to .090 across omissions. It wins about 94.5% of 20,000 person bootstrap samples. The central 95% range for its partial R² advantage over 40 pps includes zero (−.010 to .401). The rank is relatively stable in this dataset. Unique superiority remains uncertain. [Validation](results/validation.csv) · [Alternative slopes](results/slope_models.csv)
- **Prediction.** With selection repeated in each training fold, the held-out root mean square error for centered slopes is .152/mm versus .236/mm for predicting no site deviation. This predicts contrasts after observing the test ear's thresholds. A pooled absolute regression has held-out RMSE .251/mm and cannot calibrate unseen ear intercepts. Neither exercise tests all contacts in a new array. [Predictions](results/predictions.csv)
- **Translation to the map.** The first experiment used a three-interval forced-choice track initialized by adjustment. The second relied on adjustment alone. On 22 common sites, the two 80 pps series correlate at .976 after ear centering. The adjustment values are on average .39 dB higher, SD of differences .92 dB. In each of nine ears with both removed and retained probes, the removed probes have a shallower average slope. Only 11 of 60 targeted sites have such a direct masking estimate. S12L has two retained probes. This is useful within-study convergence with substantial reuse, insufficient for test–retest reliability or whole-array validation. [Linked observations](results/bridge.csv) · [Selected and retained](results/probe_selection.csv)

The mechanism proposed in the introduction is coherent. Long interpulse intervals could reduce refractoriness and adaptation, making local conditions easier to observe. Matching pulse count still changes both timing and train duration. The data do not directly separate neural survival, distance, current field, central processing or recovery. The author explicitly leaves the difference between 40 and 80 pps unexplained.

## 2. What changed relative to clinical programming?

Five high-threshold sites were deactivated and their frequencies reassigned. Other processor settings were described as maintained. No volume increase was requested. Maps were presented in randomized order with participants blind and the tester aware. Testing was acute. CUNY used adaptive speech in 4 Hz amplitude-modulated noise at 55 dBA. TIMIT used difficult sentences in quiet at 65 dBA, scored by words. The paper acknowledges possible underestimation of SRT at low signal-to-noise ratios. Original responses, order, list assignment and word denominators were unavailable.

In the 12 ears, reconstructed clinical and targeted means are 11.48 and 7.47 dB SRT and 53.71% and 64.87% correct. This gives gains of **4.012 dB and 11.163 percentage points**, compared with 4.01 and 11.14 reported. The differences from the report fit inside a one-pixel-per-bar tolerance. Ten ears improved in noise and eleven in quiet. S7R and S9L worsened slightly in noise, S4L slightly in quiet. Individual point changes lack validated reliable-change classifications. [Individual results](results/per_ear.csv) · [Group SE check](results/group_check.csv)

### Paired changes

C is clinical, H is targeted high-threshold removal and R is random removal. Each row favors the first named program when positive. Intervals use two-sided paired t inference on the indicated unit. Ear-level calculations treat bilateral ears as independent. Person rows first average each person's ears. These are different weightings. Exact sign flips assume independent units and symmetric paired differences under the null. The reported randomization concerns program order. It does not establish these assumptions.

| Contrast | Unit | SRT gain, dB [95% CI] | TIMIT gain, points [95% CI] |
|---|---|---:|---:|
| H vs C, all | 12 ears | 4.01 [1.86, 6.16] | 11.16 [7.25, 15.08] |
| H vs C, all | 9 people | 4.12 [1.23, 7.00] | 10.93 [5.67, 16.19] |
| H vs C, complete | 6 ears | 5.48 [1.19, 9.76] | 11.11 [2.50, 19.73] |
| H vs C, complete | 5 people | 5.46 [−0.10, 11.02] | 11.33 [−0.03, 22.69] |
| R vs C | 6 ears | −2.48 [−9.04, 4.08] | −4.37 [−17.84, 9.10] |
| R vs C | 5 people | −3.18 [−10.69, 4.34] | −5.84 [−22.92, 11.24] |
| H vs R | 6 ears | 7.96 [2.29, 13.63] | 15.48 [3.64, 27.32] |
| H vs R | 5 people | 8.64 [1.96, 15.32] | 17.17 [2.67, 31.68] |

[All estimates, paired standardized changes and test probabilities](results/speech_summary.csv) · [Leave-one-out checks](results/omit_one.csv)

For H vs C over all ears, paired standardized changes (mean difference divided by its SD) are 1.18 and 1.81. Equal-person t p values are .0110 and .00137. Person sign-flip probabilities are .0156 and .0078. Removing any one person leaves gains of 3.28–4.78 dB and 9.45–12.40 points. A direction-only sign test is weaker, p = .180 and .039 at person level. Clinical benefit as an acute group observation survives several reasonable checks. Without list reliability, longer exposure and broader recruitment the expected benefit for an individual remains uncertain.

## 3. Does targeting matter?

![Reported high and random removals](figures/maps.png)

Six ears had a random condition. Their baseline means were 18.13 dB and 40.18%, substantially poorer than the overall clinical means. The six other ears gained only 2.55 dB on average versus 5.48 dB in the complete set. The figure's three group bars mix denominators. A comparison using those pooled bars would overstate the direct effect. A sensitivity correlation of baseline SRT with improvement is .777 across ears, with mathematical coupling because baseline enters the gain. The correlation with the pair average is .689. These descriptive observations cannot determine why the control group was chosen.

The [paired comparisons](results/speech_summary.csv) directly contrast H with R on the same six ears. **All six favor H on both tasks.** Paired t p values are .0154 and .0201 with standardized changes 1.47 and 1.37. Both survive Bonferroni for two endpoints under this test. Exact two-sided ear sign flips give .03125 each, or .0625 after doubling. At five-person level, paired t p values are .0230 and .0303 and the exact two-sided sign-flip values are both .0625 before adjustment. These different conclusions reflect limited information about the change distribution. The paper gives no direct test.

Three of the random maps have at least one targeted contact in common, four shared positions out of 30. The two neighboring random marks in S7R conflict with the stated constraint. Excluding that person gives 9.29 dB and 19.10 points among four people, t p = .0528 and .0555. Across all five leave-one-person-out fits the direction persists, while p varies. A single realized random map per ear gives no distribution over repeated random maps. The study supports a promising advantage against these comparators. It cannot establish the expected margin against every fair random policy or a detrimental effect of random removal.

## 4. Does improvement identify neural interaction or channel count?

No before-and-after neural overlap matrix, independent-channel measure, or masking measurement under each speech program is reported. Fewer enabled contacts change spacing, which tissue is stimulated, bandwidth and assignment of frequencies. The authors discuss possible distortion from multiple pulse trains and temporal adaptation. Improvement can arise from avoiding problematic regions, removing poorly encoded cues or changing frequency assignments. Even identical threshold totals can coexist with very different spatial overlap. [Formal examples](ANALYTIC_PROOFS.md) illustrate what remains unidentified.

The discussion's suggestion that apical versus basal placement made little difference is also uncertain. In an additional exploratory screen, mean removed contact number correlates with SRT gain at Spearman ρ = −.67 (nominal p = .017 across 12 ears, −.65 and p = .058 after averaging by person). The count above contact 11 gives −.75 and −.62 respectively. Quiet associations go the other way and are inconclusive. [These choices](results/geography.csv) are post hoc, use asymptotic tests with ties, and confound baseline performance and site condition with geometry. They cannot isolate a causal location effect.

[Follow-up evidence](FOLLOWUP.md) supports persistence of a noise benefit within the laboratory, with substantial apparent participant overlap and no repeat of the random arm. A credible mechanism test would measure excitation before and after each program, control remapping, compare several matched random sets, balance exposure and use blind scoring in new participants. Five was the tested dose. No dose–response curve established that five is optimal.
