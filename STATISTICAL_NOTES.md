# Statistical reconstruction and internal consistency

[Primary report](https://doi.org/10.1371/journal.pone.0165476) · [Independent extraction A](data/readers/A.csv) · [Extraction B](data/readers/B.csv) · [Mathematical scope](ANALYTIC_PROOFS.md)

**Reading rule.** The two readers worked in separate AI contexts without the brief. A used PDF text and images. B used the JATS and images. Both start from the same publication. The 41 rows agree on statistic, reported df field, value, p relation and p string. They cover the directional slope test, 18 GLM probabilities, 15 correlations under a shared p bound, the across-site variability test and six F tests. The six F values then matched the supplied list in order. The report prints only one df for each F. We treat it as numerator df. Missing df are never quoted as reported.

## Experiment 1

### Estimation

Fit an intercept for each of 11 ears and a common coefficient for one threshold at a time. With 24 observations the model has 12 coefficients, 11 model df excluding the grand mean and 12 residual df. Within-ear centering estimates the coefficient as Σxy/Σx² for centered x and y. R fits the full design by linear models. For the term labeled “between stimulation sites” use the one-df threshold test conditional on ear. Compare the full fit to threshold alone for the ten-df ear term. The latter tests residual ear differences conditional on threshold, an indirect test for the paper's between-subject interpretation. A regression of ear means on mean threshold would ask a different question.

| Stimulus, pps/ms | Threshold F(1,12) | p, print → estimate | p for ear, print → estimate | Overall p, print → estimate | R², print → estimate | Adjusted, print → estimate | Added R² |
|---|---:|---|---|---|---|---|---:|
| 40/250 | 14.62 | .002 → .00242 | .233 → .235 | .141 → .144 | .636 → .634 | .303 → .299 | .446 |
| 80/250 | 28.05 | <.0001 → .000190 | .077 → .072 | .025 → .023 | .753 → .757 | .526 → .534 | .568 |
| 640/15.625 | 13.46 | .003 → .00322 | .281 → .271 | .18 → .173 | .613 → .617 | .258 → .267 | .429 |
| 640/31.25 | 11.99 | .005 → .00469 | .35 → .345 | .221 → .217 | .592 → .594 | .218 → .222 | .406 |
| 640/250 | 4.84 | .05 → .0481 | .681 → .675 | .651 → .644 | .419 → .422 | .114 → −.108 | .233 |
| 900/500 | 2.58 | .143 → .134 | .847 → .837 | .852 → .840 | .325 → .332 | .293 → −.280 | .144 |

[Full GLMs](results/glm.csv) include coefficients, 95% intervals, separate omnibus and term F values, pooled correlations, partial R² and two Bonferroni families. These are new estimates from Figures 1 and 4. All six raw R² values differ by less than .008 from print. Every fixed-ear model includes the same ear-only R² of about .188. Raw incremental R² subtracts this common baseline. Partial R² divides the increment by the unexplained fraction of that baseline. Adjusted R² penalizes all fitted coefficients. It can be negative.

### Checks independent of pixel estimates

- From a printed raw R² interval, calculate adjusted R² = 1 − (1 − R²)23/12 and model F = (R²/11)/[(1 − R²)/12]. Intersect the entire raw bin with inverse adjusted and model-p bins. Rows 1–4 have simultaneous solutions. Row 5 forces adjusted R² in [−.114542, −.112625], row 6 in [−.294709, −.292792] to the shown precision. Both admit interior witnesses after reversing the printed sign. Only 24 observations and model df 11 match even one row jointly in the enumerated 13–40 observation, integer ordinary least squares grid. This grid does not identify the original software. [Intervals](results/table3.csv) · [Grid](results/glm_grid.csv)
- Let B be the common ear-only R² and R the full R². The partial statistic must equal 12(R−B)/(1−R). Inverting the reported site p intervals gives **B < .08740** from LR2, whereas HR2 requires approximately **.18583 to .18779**. Even allowing p truncation for HR2 does not close this gap. [All six intervals](results/nested.csv) use outward possibilities from the raw R² and p alone. A less sharp disjointness result is [proved in Lean](formal/Laws.lean). Under nearest rounding, each of LR1, SD1, SD2 and HR1 also excludes the baseline required by LR2. The other five intervals overlap. A different subset, error or test, a reporting slip or a nonliteral use of “<” could change the comparison. A display convention that merely truncates p does not make a larger probability strictly smaller than .0001.
- The common-ear assumption has empirical support from matching model df, matching conditions at each site and the close fits. Replacing ear by nine people pools bilateral intercepts and gives 14 error df, LR2 R² = .704, adjusted .514, p = .000172. This alternative changes the estimand and does not repair the table as a whole. Accounting for the fixed intercepts alone does not guarantee independent residuals.

### Multiplicity, stability and dependence

At .05/6 = .008333, also at the printed .008, the two low-rate and two short-duration predictors survive. LR2 gives Bonferroni p = .00114. Counting all 18 table p values as one family leaves LR1 and LR2 among the six site tests. The six overall-model p values do not survive Bonferroni across models. A prespecified single coefficient can be strongly associated despite a weak test of 11 coefficients together.

[Table 4 checks](results/pearson.csv) give all 15 recalculations. The maximum absolute discrepancy is under .009. Eight estimates fall directly within the respective printed rounding bins. The magnitudes and all ordinary decisions reproduce to graphical accuracy. At df 22 even the lowest printed r bin gives unadjusted p below .00086. From images, the largest raw p is .000693, adjusted .0104 under 15 tests. Thus all are below the authors' .003 **raw** threshold and pass .05/15. A claim that all adjusted p values themselves are below .003 would be too strong. These pairwise tests use 24 sites as independent and can reflect differences in overall threshold across ears. Their inferential precision is conditional on that convention.

[Validation](results/validation.csv) uses a common sign for each person's entire vector of centered cross-products under a joint block-symmetry null. Enumerate all 512 sign vectors, retaining both ears. The absolute correlations use fixed sum-of-squares denominators. Comparing each statistic with the maximum absolute correlation across six controls the family under the joint sign model. LR1, LR2, SD1, SD2 give .0313, .00391, .0391 and .0547. This is a sensitivity test of score symmetry. It is not a permutation of randomly assigned thresholds or a general guarantee under partial nulls. The 20,000 bootstrap samples resample nine people with replacement and combine their within-ear sufficient statistics. They reflect sampling from these observed clusters. The preferred predictor was selected from six correlated candidates using the masking outcome. The bootstrap fractions do not measure posterior odds of being optimal.

[Cross-validation](results/loo.csv) omits one person at a time and repeats the choice of largest squared within-ear correlation, equivalent to choosing the largest adjusted R² on a common design. Subtract the held-out ear's mean threshold at prediction. The held-out mean slope enters only when scoring the centered target. This contrast prediction needs at least two measured sites. It does not use a fitted intercept for the held-out ear. The additional position-adjusted LR2 partial r is .836. [Random coordinate perturbations](results/coordinate_sensitivity.csv) vary all extracted thresholds by up to .26 dB and slopes by .006/mm, independently and uniformly for 5,000 draws. LR2 leads in every draw. The LR2 p range crosses .0001, so this part alone cannot refute the strict print bound. The nested constraint above uses no pixel estimates.

## Experiment 2

### The across-site SD test

The reconstructed SDs across eligible electrodes range from .616 to 2.790 dB and average 1.674 dB. The reported range .6–2.8 and mean 1.67 agree. The paper gives t(11) = −2.9, p = .01 for the comparison to clinical 900 pps variability. Treating this as a paired two-sided t gives p = .014445 and implied signed standardized change −.837 in the test's subtraction order. Across |t| in [2.85, 2.95], p spans .013209–.015797. Part of the range rounds to .01 and all of it truncates there. Clinical threshold profiles are unavailable, so the t itself and its sign convention cannot be verified. Interpolation of clinical levels is a potential source of lower variation.

### Reference tails from the printed statistics

Use closed half-last-digit bins including both ties on the statistic. The p columns give ranges for that entire bin, rounded for readability. Nearest refers to intersection with the closed p bin. Truncation refers to [p,p+.01). The decision code uses 256-bit Arb balls at rational endpoints. [Numeric ledger](results/tails.csv) · [Arb enclosures](results/arb.csv) · [Denominators 1–100](results/df_grid.csv)

| Outcome and comparison | Printed F | Assumed df | Printed p | p range | Nearest | Truncation | Implied partial η² |
|---|---:|---|---:|---|---|---|---:|
| SRT, three maps | 7.02 | 2,10 | .01 | .012429–.012480 | Yes | Yes | .584 |
| Quiet, three maps | 6.22 | 2,10 | .01 | .017536–.017614 | No | Yes | .554 |
| SRT, H vs C | 10.76 | 1,5 | .02 | .021930–.021967 | Yes | Yes | .683 |
| SRT, R vs C | .943 | 1,5 | .37 | .375991–.376224 | No | Yes | .159 |
| Quiet, H vs C | 9.18 | 1,5 | .02 | .029059–.029114 | No | Yes | .647 |
| Quiet, R vs C | .733 | 1,5 | .43 | .430874–.431168 | Yes | Yes | .128 |

The six F tests do not print standardized effect sizes. Partial η² here assumes an ordinary univariate F with its own denominator and equals df₁F/(df₁F + df₂). [Lean](PROOF_STATUS.md) also handles truncation of F itself for these classifications. None of the three rounding discrepancies changes the nominal .05 decision. Bonferroni over two planned clinical comparisons per outcome at .025 would retain SRT H vs C and lose quiet H vs C **from the printed F**. The reconstructed quiet H vs C t test has a different statistic. Over all four planned comparisons the .0125 threshold retains neither targeted contrast from the printed F. The paper specifies planned tests without specifying such a family.

### Which denominator and which ears?

A complete three-condition univariate test on six ears gives df (2,10). A two-map contrast with its own paired error has (1,5). The t on all twelve clinical and targeted pairs instead has df 11. At that df the printed targeted F statistics imply .00733 and .01145. Neither matches the printed .02 by the two display rules. With a common denominator of six for the four one-df tests, the first three p values can round as printed, but .733 cannot. Over the integer grid, .733 requires five for nearest while .943 requires six. No shared integer denominator from 1 through 100 makes all four nearest-rounded p values agree. The corresponding common truncated solution is five. Both omnibus p values can truncate to .01 with residual df 10 or 11. Only 10 arises from six complete uncorrected blocks. More complicated mixed-model df remain possible.

A post hoc counterexample illustrates the limit of that grid. **Fractional** denominator df of 11.6 for the omnibus tests and 5.8 for the contrasts place every nearest-rounded F bin entirely inside the corresponding p display bin after the tail transformation. In print order the six center p values are .01005, .01460, .01767, .37024, .02410 and .42586. These df were chosen for numerical compatibility. They exceed the usual complete-block denominators and cannot come from a sphericity correction reducing those df. No specific fitted model or historical formatting choice has been established. The following check uses base R and the monotonicity of each tail.

```r
x <- c(7.02,6.22,10.76,.943,9.18,.733)
d <- c(2,2,1,1,1,1)
target <- c(.01,.01,.02,.37,.02,.43)
h <- ifelse(x < 1, .0005, .005)
p <- sapply(c(1,0,-1), function(i) pf(x+i*h,d,5.8*d,lower.tail=FALSE))
stopifnot(all(abs(p-target) < .005))
print(p)
```

Re-estimation from six complete ears gives the following [omnibus](results/omnibus.csv), [contrast](results/speech_summary.csv) and [alternative](results/alternatives.csv) results.

| Scale | Omnibus F | H vs C paired F | R vs C paired F |
|---|---:|---:|---:|
| SRT | 7.024 | 10.772 | .946 |
| Quiet percent | 6.381 | 10.996 | .695 |
| Quiet angular | 5.571 | 11.914 | .807 |
| Quiet logit | 4.509 | 12.695 | .888 |
| Quiet nearest integer | 6.432 | 10.140 | .811 |

Using a [shared residual variance](results/pooled.csv) gives H vs C F(1,10) = 6.35 and 6.18. For the complete untransformed scores the Greenhouse–Geisser epsilons are .827 and .817, giving .0193 and .0250 for the two omnibus tests. The lower-bound epsilon .5 gives .0454 and .0528. Using five equally weighted people gives uncorrected (2,8) p = .0197 and .0303. These alternatives affect inference. They do not alter the measured direction.

### What can graphical error explain?

The [continuous constructions](results/constructed.csv) solve for the three F centers and the full-sample mean gain simultaneously, independently per outcome. SLSQP minimizes the largest absolute change, allowing arbitrary continuous values in the outcome domain and checking the resulting residuals. A displacement of at most .062 pixel per SRT bar or 4.18 pixels per quiet bar suffices. These are feasible upper bounds on required movement. They are not recovered datasets, global optima or guarantees that the numbers can be scored from the original tasks.

Within three pixels per quiet bar, the [vertex minimum](results/bar_bounds.csv) for H vs C paired F is 9.539, above 9.185. A separate [exact proof](formal/Audit.lean) excludes the whole 9.18 rounding bin under these premises. At six pixels the discrepancy is no longer decisive. [The discrete SRT audit](GRID.md) shows why a precise-looking continuous match need not reproduce the stated track arithmetic.

As a further conditional check, using the two approximate mean differences and the three printed F values as a common paired model implies direct H vs R F near 13.06 and 10.91. The [variance reconstruction](results/implied_direct.csv) is internally feasible at the level of moments. Its quiet implication cannot simultaneously describe every individual bar to ±3 pixels. The [derivation](ANALYTIC_PROOFS.md) explains this distinction. None of these calculations corrects for nonrandom inclusion in the control subset or lack of blind scoring.
