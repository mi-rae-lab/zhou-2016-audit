# Sensitivity to the conversion from electrodes to millimetres

**One published contact layout closely recovers 22 of 24 Figure 4 slopes.** Applying the same layout to all 24 sites leaves the two S1L sites as exceptions, particularly E22. Figure 4 contains the site averages, so agreement of these averages cannot establish individual basal and apical slopes. The original distance file and fitted side-specific slopes remain necessary for exact verification.

## Evidence for the distance scale

- [Zhou (2016), Table 1 and pp. 5–7](https://doi.org/10.1371/journal.pone.0165476) lists CI24R(CS) for S1L, CI24RE(CA) for S1R/S2L/S2R, CI512 for S5L and CI24RE(CS) for the remaining Experiment 1 ears. It specifies distances in mm and flags nonuniform spacing for CI24RE and CI512. [Cochlear's Custom Sound Pro guide, p. 16](https://assets.cochlear.com/api/public/content/7c4e45e11ccd4c5f9b94398efab71934?v=7c70936d#page=16) distinguishes Contour (CS) from Contour Advance (CA).
- [Peters et al. (2019), Table 2, p. 41](https://karger.com/aud/article-pdf/24/1/38/2247774/000499154.pdf#page=4) gives all 22 center positions for the CI512 Contour Advance, from basal E1 at 0 to apical E22 at 11.70 mm. Adjacent distances run from 0.81 to 0.39 mm. [The table is also available in HTML](https://pmc.ncbi.nlm.nih.gov/articles/PMC6549524/). These coordinates specify a nominal layout. The authors allowed for stretch in their own imaging analysis.
- [A separate study of electrode-to-distance conversion, Methods](https://link.springer.com/article/10.1007/s10162-025-00975-4) uses a similar 0.4–0.81 mm range for CI24R, CI24RE and CI512. [Another study, Tables VI–VII](https://pmc.ncbi.nlm.nih.gov/articles/PMC6713556/) gives selected multi-contact spans consistent with these coordinates, e.g. E14 to E12 = 1.04 mm and E14 to E16 = 0.97 mm. I did not find a verified contact-by-contact sequence specific to every device reported in Zhou. Applying the CI512 sequence to other devices is a **proxy**.
- [Psychophysical Metrics and Speech Recognition in Cochlear Implant Users, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC1472183/) reports mean spacing around 0.64 mm for CI24R(CS) and 0.75 mm for CI24M. The latter interval is used below solely as a post hoc constant-spacing diagnostic. It does **not** establish a uniform CI24R(CS) design or imply that S1L had a different device.

## Conditional reconstruction

Run `python analysis/spacing.py` after the [masking extraction](MASKING.md) and generation of [Figure 4 site readings](results/sites.csv). The script checks both published rows of CI512 distances. Each distance is the absolute difference between cumulative contact positions. For each side, fit a line with a free intercept including the on-site observation at 1 and all available off-site observations. Average the two slopes at a site if both exist. The [site results](results/spacing_slopes.csv) report fitted minus plotted slope in normalized masking per mm. [Summaries](results/spacing_summary.csv) cover both the Figure 3 readings and the independently reconstructed Figure 2 ratios.

|Layout assumption, Figure 3, all available sides|Sites|Mean absolute difference|Largest absolute difference|Correlation with Figure 4|
|---|---:|---:|---:|---:|
|CI512 proxy for every ear|24|0.01225|0.21892|0.98625|
|CI512 proxy excluding S1L|22|0.00232|0.00717|0.99995|
|CI512 proxy except 0.75 mm constant for S1L|24|0.00248|0.00717|0.99994|

S1L E11 and E22 read approximately −0.0886 and −0.2386/mm in Figure 4. The CI512 proxy gives −0.1126 and −0.4575/mm. The illustrative 0.75 mm spacing gives −0.0834 and −0.2420/mm. These alternatives explore the exception after observing it. Neither the author's calculation nor any device misidentification can be inferred from these two points. For the other 22 sites, using Figure 2 ratios instead of Figure 3 gives a maximum absolute difference of 0.00986/mm. The agreement checks consistency across figures derived from the same study.

## Basal versus apical slopes

The [two-sided test grid](results/spacing_tests.csv) varies the distance assumption, normalization source and minimum number of off-site points on each included side. Paired rows require both sides at a site. Ear and person rows average matched sites within each ear or person before testing, as in [the step-based analysis](MASKING.md). Differences are basal minus apical. All intervals and p values are exploratory, with no multiplicity correction or allowance for reading error.

|Using Figure 3 and the CI512 proxy throughout|N|Mean difference per mm|95% t interval|p|
|---|---:|---:|---|---:|
|Welch, all available sides|21, 19|0.0323|−0.1467 to 0.2113|0.716|
|Paired by site|16|0.0871|0.0040 to 0.1701|0.041|
|Paired by ear|11|0.0864|0.0022 to 0.1705|0.045|
|Paired by person|9|0.0918|−0.0043 to 0.1880|0.059|

The Welch result agrees in direction of statistical decision with the article's p > 0.05 but treats shared sites as independent. In the 0.75 mm S1L scenario, Welch, site, ear and person p values are 0.632, 0.041, 0.046 and 0.059. With the CI512 proxy throughout, using Figure 2 ratios gives 0.724, 0.044, 0.0502 and 0.067. Requiring at least two off-site points on each side removes the short apical fit at S9L E21 and changes the Figure 3 site-paired p to 0.065. Requiring three also removes the basal fit at S7R E3, leaving 14 paired sites (p = 0.119) in eight people (person-paired p = 0.015). The sensitivity to geometry, sample composition and unit of analysis limits claims about asymmetry or equivalence.
