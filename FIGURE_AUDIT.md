# Reading the six figures

The original figures were examined at full resolution and as page images. All coordinates are zero-based, origin at upper left. The [digitizer](analysis/digitize.py) uses fixed, documented seed locations and local image measurements. It never targets published means, F statistics or correlations when reading scores. Independent readers compared the labels and map markers. They did not independently digitize every pixel.

| Original | Measurements | Finding |
|---|---|---|
| [1](data/fig1.jpg) | [Six thresholds for 24 sites](results/sites.csv), dB re 1 mA | Strong correspondence to Figure 4 ordinates. Some point assignments overlap. |
| [2](data/fig2.jpg) | [Raw elevations](results/masking_points.csv), dB | 141 observations, with incomplete flanks at boundaries. Negative masking values are retained. |
| [3](data/fig3.jpg) | [Normalized elevations](results/masking_joint.csv) | Supports division by the on-site value even when the maximum lies elsewhere. |
| [4](data/fig4.jpg) | [Six repeated abscissae and thresholds per probe](results/fig14_pixels.csv) | Plotted slopes in normalized units/mm, matched to sites using ear and threshold profiles. The two positive high-rate adjusted labels also appear in Table 3. |
| [5](data/fig5.jpg) | [260 measured sites](results/array.csv), gray circles and outlined squares | Both readers and the image detector agree on all 60 high and 30 random marks, including the two neighboring squares. |
| [6](data/fig6.jpg) | [60 individual bars and six means](results/fig6_pixels.csv) | Both endpoints have 12 clinical, 12 high and six random scores. Rebuilt means and SEs match the group graphics closely. |

## Thresholds and slopes

[Seeds](data/markers.csv) list electrode identity in circle, square and triangle order within each Figure 1 panel, six y readings and an approximate Figure 4 x column. Figure 1 left edges are 212, 1068, 1918 and 2768 px. Each category is one seventh of a 712 px frame apart. Top lines at 77.5, 1052.5 and 2020.5 px correspond to −5 dB, with 31.78 px per dB. For isolated symbols refine the seed from the center ink run, allowing for triangular geometry. Otherwise retain the seed. Thresholds increase upwards.

For Figure 4 use the ear-specific marker in the legend as a template, with x origins 374.5 and 2062 at slope −1, 875 px per slope unit and 48.45 px/dB. Scan ±20 columns and ±34 rows around predictions with a penalty on vertical departure. Use the median x conversion across six panels. This partially assisted comparison is a check on location and identity. Since the same Figure 1 y seeds guide matching, ordinate agreement is not independent validation. Mean absolute y difference was 0.067 dB, largest 0.248. The symbol-to-site assignment in three-site ears used the whole profile, including HR2. The two small LR2 ordering reversals depend on those assignments. Regressions using Figure 4 ordinates are a sensitivity check.

[Masking reconstruction](MASKING.md) details all 282 raw and normalized readings. [Spacing analysis](SPACING.md) checks one published device layout in mm. The raw abscissae in Figures 2–3 label counts of contacts. Do not treat these counts as millimetres. [Alternative models](results/slope_models.csv) vary raw ratios versus plotted normalization, flank coverage and spacing together.

## Electrode choices

Figure 5 has separate y scales. Each panel's tick triplet in the code records the first labeled y coordinate, absolute value of its negative label and pixels/dB. A disk filter gives weight to a dark ring and penalizes ink outside it. Exclude the lower legend in S4L. Gray centers identify targeted selection. Horizontal borders near ±29 px identify random selection. The missing positions are visually identified, not automatically classified as high or low. The panel at S7R shows two overlapping square outlines. They are centered separately at contacts 1 and 2. Confirming which program actually ran would require exports.

[Map reconstruction](analysis/maps.py) ranks eligible electrodes from the highest threshold, skips immediate physical neighbors of previous choices, and stops at five. The reference tie break prefers the smaller number. The paper gives no tie rule. Six of twelve observed sets follow that exact rule on estimated centers. As a deliberate test of compatibility, move each gray position 2 px upward and all others 2 px downward. [This favorable perturbation](results/map_witness.csv) recovers every published set, while using the answer to resolve close ranks. It cannot independently verify selection. Uniform enumeration over all legal quintuples is a comparator for overlap, not the stated random generator. A greedy rule need not maximize total threshold. [Exhaustive comparisons](results/maps.csv) use estimated sums in dB.

## Speech

In Figure 6 bar groups are 236.55 px apart with starts at x = 409.5 and offsets of ±52.6. Median ink over nine columns left of center avoids error bars. For black bars use the edge plus an inward half-stroke of 3 px. For gray and white bars use the center of the terminal outline. S1L has negative SRTs. S1R targeted SRT is indistinguishable from zero and is set to zero. Use (1005.4 − y)/24 dB and (2683 − y) × 105/1200 percentage points. Cap the S1L targeted result at 100. Missing random bars stay blank. Six group SEs use distances to upper caps. The [mean check](results/group_check.csv) shows maximum mean discrepancies below 0.023 in native units and SE discrepancies below 0.027.

The [1, 3 and 6 px scenarios](results/bar_bounds.csv) are analyst choices. Three pixels are approximately half a stroke, 0.125 dB or 0.2625 points per bar. Allow twice that much movement for paired differences. These boxes do not quantify systematic calibration error, unknown software preprocessing, list reliability or sampling uncertainty. The [grid audit](GRID.md) separately asks whether continuous readings are representable under the published track description.
