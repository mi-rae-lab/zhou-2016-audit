# Mathematical arguments and their premises

[Formal status](PROOF_STATUS.md) · [All compiled statements](proof_status.json) · [Numerical checks](STATISTICAL_NOTES.md)

## Reference laws

For positive df m,n take the conventional central F reference law. If U,V are independent chi-square variables with m,n df, respectively, the transform to total U+V and fraction U/(U+V) has Jacobian equal to the total for the inverse map. Its joint density factors. The fraction has the Beta(m/2,n/2) density. Consequently the upper tail at x ≥ 0 is the lower regularized incomplete beta at n/(n+mx) with parameters n/2,m/2. This change of variables and the relevance of the reference law to the data are paper arguments. Lean starts from specified densities. [Arb calculations](results/arb.csv) use this complementary coordinate at exact rational inputs. For the absolute t statistic the two-sided tail under t(11) equals F(1,11) survival at the square.

### Two and ten degrees of freedom

The density on x > 0 is (5/(5+x))⁶. Differentiate 1 − (5/(5+x))⁵ and take its limit at infinity. The fundamental theorem for improper integrals gives survival (5/(5+x))⁵ and mass one. This function decreases. Its endpoints on [7.015,7.025] enclose every probability strictly between .01242 and .01249. Those on [6.215,6.225] give .01753 to .01762. The [display theorems](formal/Audit.lean) also cover truncation of F. A printed .01 can then describe either p under truncation, only the first under nearest rounding.

### One and five degrees of freedom

With u = √(x/5), the density in u is 16/[3π(1+u²)³] on the positive half-line. A primitive vanishing at zero is

$$
A(u)=\frac{2}{\pi}\left(\arctan u + \frac{u}{1+u^2}
               + \frac{2u}{3(1+u^2)^2}\right).
$$

Its limit is one. The tail 1−A(√(x/5)) is proved equal both to the integral over {u>0 and 5u²>x} and the integral above x of 8/[3π√(5x)(1+x/5)³] on the statistic axis. [Closed forms](formal/Five.lean)

The fifth-degree alternating polynomial u−u³/3+u⁵/5 bounds arctan from above for nonnegative u. Subtract u⁷/7 for a lower bound. Differentiate each error and compare at zero. For u ≥ 1 reduce first to π/4 + arctan((u−1)/(u+1)). Enclose square roots by rational squares, apply monotonicity of the **whole** primitive and use mathlib π bounds. [Rational classifications](formal/FiveBounds.lean) cover full nearest and truncation bins of all four printed F statistics. The conclusion concerns display compatibility. No theorem establishes the authors' formatting choices.

### One and twelve degrees of freedom

In coordinate w = √(x/(12+x)), the reference density on [0,1] is (693/256)(1−w²)⁵. Termwise integration gives

$$
A_{12}(w)=\frac{693}{256}\left(w-\frac53w^3+2w^5-\frac{10}7w^7+
\frac59w^9-\frac1{11}w^{11}\right).
$$

[Verified results](formal/Laws.lean) give the derivative, definite integral, mass, monotonicity and two rational survival bounds. The link to the standard F law uses the beta transform above. Survival at 32 exceeds .0001. At 2.5 it is below .1425.

## Nested models and a conditional contradiction

Let T, S and L be total, reduced-model residual and full-model residual sums of squares. For positive T and L write R = 1−L/T, B = 1−S/T. Adding one predictor with 12 error df yields F(1−R) = 12(R−B). The partial R² is (R−B)/(1−B). The residual-model identity requires a common outcome and sample. Ear effects automatically contribute to R. [Algebra](formal/Design.lean)

For LR2, p < .0001 implies F > 32. With R ≤ .7535 this forces B < .09617. For HR2, p ≥ .1425 implies F < 2.5. With R ≥ .3245 this forces B > .18377. A single B cannot satisfy both. [The exact contradiction](formal/Laws.lean) uses cross multiplication and full R² bins. No digitization or assumption about the signs of adjusted R² is needed. The tighter numerical inversions in [nested.csv](results/nested.csv) are separate.

## Paired and three-condition comparisons

For n pairs, sample mean difference m and positive sample SD s, the two-map repeated-measures sums of squares are nm²/2 for treatment and (n−1)s²/2 for error. Dividing their mean squares gives the paired t statistic squared. With S = Σd and Q = Σd² this equals (n−1)S²/(nQ−S²). Lean verifies the identities given the formulas for the sums of squares. With either improvement orientation the direct change equals the difference of changes versus clinical. Its variance includes a covariance term. The same marginal data can have different paired error depending on alignment. In one [finite witness](formal/Design.lean), reversing the pairing of (1,3) to (2,4) changes the sum of squared differences from 2 to 10.

For the three maps the sum of squared pair distances is three times the sum of squared deviations from their centroid. Apply this identity to column means and to each centered row. Let a and b denote the paired H vs C and R vs C mean gains. Let A,B,D denote their two F values and the H vs R F respectively, each with its own paired error. Let O be the conventional uncorrected omnibus F. Then

$$
O=\frac{a^2+b^2+(a-b)^2}{a^2/A+b^2/B+(a-b)^2/D}.
$$

With a > 0 > b take w = a/(a−b). Rearrangement gives 1/D = 1/O + (1/O−1/A)w² + (1/O−1/B)(1−w)². It increases with w for A > O > B > 0. Varying both means and all F inputs over boxes gives [outer bounds](results/implied_direct.csv). The endpoint logic uses a rectangle around the two mean gains, so it discards their shared clinical error. Lean verifies the centroid identity and selected algebra. This multi-step statistical application is a paper argument and numerical check.

## Reading-error bounds

A paired change can move by twice the individual bar tolerance. For a fixed positive threshold c, F ≥ c requires (n−1+c)S² ≥ cnQ. If the mean sign cannot change, this is equivalent to bounding the Euclidean norm by a nonnegative linear function. The feasible set is convex. If every vertex of a box passes, the whole box passes. This proves the minimum rule used in [bar_bounds.csv](results/bar_bounds.csv). The upper bound follows by subtracting at most √(n/(n−1)) times the change tolerance from the sample SD, using contraction of orthogonal centering. The feasible corner maximum alone need not be an upper bound.

For the six TIMIT H vs C differences the reconstructed centers in points are −.83125, 7.21875, 22.75, 9.5375, 10.5 and 17.5. Three pixels per bar permits ±.525 per difference. To prove the exclusion directly, bound S² from below by its tangent at 66.675, and each d² from above by its secant between endpoints l,h using (d−l)(h−d) ≥ 0. [quiet_box](formal/Design.lean) gives 9.185(6Q−S²) < 5S². [quiet_six](formal/Audit.lean) converts it into the paired statistic for positive variance. The true bar locations and choice of three pixels are external premises. A larger box has a [continuous witness](results/constructed.csv).

The independent sign-change statistic for five nonzero person summaries has 32 equiprobable signs under symmetry. A two-sided absolute statistic counts both the observed vector and its negative, so p ≥ 2/32 = .0625. The Lean result verifies the last inequality given the count. Neither exchangeability nor independence is implied by enumeration.

## Identification

Dividing masking by a common nonzero on-site reference removes a common multiplicative gain. It does not remove unequal current fields or reference noise. In two dimensions consider columns (1,0),(1,0) and (1,0),(0,1). Each total is one. The dot product is one or zero and the determinant is zero or one. Threshold totals alone therefore do not specify overlap or rank. Likewise the additive response c + g can be assigned entirely to a mediation term or entirely to remapping. These are deliberately simple mathematical examples. They do not purport to fit the entire psychophysical record. The study measured some spread proxies but no paired before-and-after neural fields under speech maps. Consequently neither a channel count nor a numerical reduction in interaction can be derived here.
