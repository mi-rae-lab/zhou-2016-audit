# Could the plotted SRT bars come from averaging six reversals twice?

**The literal averaging rule imposes a useful check.** On [p. 6 of Zhou (2016)](https://doi.org/10.1371/journal.pone.0165476) the starting SNR is +20 dB, the step is 2 dB, and the last six reversal SNRs determine each run’s speech reception threshold (SRT). Two runs were taken per map. If the plotted score is their unweighted arithmetic mean, every reversal is an even number of dB, every run is a multiple of 1/3 dB, and the plotted score must be a multiple of 1/6 dB. The mean improvement over 12 ears then lies on a 1/72 dB grid. These are necessary conditions under those assumptions. Individual tracks could impose more constraints.

This is an **exploratory check added after inspecting Figure 6**. It asks about the three noise F statistics on pp. 10–11 and the reported mean gain. It does not use any assumed quiet score, any imputed random-map score or the displayed p values.

## Results

| Candidate grid | Bars within 1 pixel, out of 30 | Mean absolute error in pixels | Mean gain in dB | Omnibus F | Clinical vs targeted F | Clinical vs random F |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Published | | | 4.01 | 7.02 | 10.76 | 0.943 |
| Nearest sixth | 18 | 0.843 | 4.04167 | 7.03070 | 10.79643 | 0.95799 |
| Nearest seventh | 30 | 0.233 | 4.01190 | 7.02887 | 10.76954 | 0.94308 |

**Sixths.** Allowing each of the 18 complete-case bars to move independently by up to four pixels (1/6 dB) gives 262,144 possible matrices. Each F can be matched separately. Zero matrices match all three, even allowing each statistic independently to round or truncate to its printed value. Of 1,610,612,736 full tables including the other six ears, 212,053,376 can match the mean. None can match all four numbers. This also rules out smaller pixel boxes for this model.

**Sevenths.** At ±1 pixel exactly one full table exists on this grid. Its mean gain is 337/84 dB. The F ratios are 7303/1039, 13225/1228 and 845/896. Truncation reproduces all four displays. Nearest rounding yields 4.01, 7.03, 10.77 and 0.943. The grid of sevenths was selected after seeing the data. A scan of denominators 2 through 12 also puts all bars within one pixel on twelfths. Many finer grids can fit bars, and all multiples of seven as denominators can contain the same witness. **This does not establish a reversal count, an actual scoring procedure or a historical rounding rule.** Original run logs, scoring code and the ear-by-map analysis file could settle the issue.

The conditional failure on sixths could also reflect different averaging, further adjustments, an alternative analysis subset or error term, or errors exceeding the pixel envelope. A fit obtained by moving bars continuously need not be attainable under a discrete scoring rule. Counts of candidate tables have no sampling-probability interpretation.

## Reproduction and scope

Run `python analysis/grid.py` from the repository root after Figure 6 digitization. The input is [the pixel record](results/fig6_pixels.csv) at 24 pixels/dB with zero at 1005.4 pixels. The targeted S1R score is centered at zero as in the digitizer. Tolerances are inclusive perturbations about those fixed estimates. The six complete ears supply the within-ear three-map ANOVA and both paired contrasts. The 12-ear mean uses clinical minus targeted. Neither bilateral dependence nor the reliability of a score can be assessed by this arithmetic check.

For each candidate matrix of grid indices, let G be its grand sum, Cⱼ its column sums, Rᵢ its row sums and Q the sum of squared entries. The scaled map and error sums of squares are M = 3∑ Cⱼ² − G² and E = 18Q − 6∑ Rᵢ² − M. The omnibus statistic is 5M/E. A paired contrast with index differences dᵢ gives 5(∑dᵢ)² / [6∑dᵢ² − (∑dᵢ)²]. The common grid step cancels. The other six ears enter through the exact frequency distribution of their summed clinical-minus-targeted indices.

All grid limits and comparisons use rational or integer arithmetic. For a printed value v and last-place unit h, nearest uses the closed interval [v − h/2, v + h/2] to include either tie convention. Truncation uses [v, v + h). The union permits either rule separately for each number.

- [Nearest grid points](results/grid_cells.csv) give rational bar estimates and signed displacement in pixels, positive toward higher dB.
- [Denominator scan](results/grid_snap.csv) records exact ratios and decimal summaries for the nearest points, breaking any half ties toward even.
- [Exhaustive counts](results/grid_search.csv) separate counts of 18-cell matrices in the common six from counts of 30-cell tables covering all 12 ears. The search uses ±1 through ±4 pixels on sixths and ±1 through ±3 on sevenths, where a witness already exists at ±1.
