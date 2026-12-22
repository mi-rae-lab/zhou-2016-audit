# Reader A | Independent extraction of the published article

**Source and scope.** Ning Zhou, [Monopolar Detection Thresholds Predict Spatial Selectivity of Neural Excitation in Cochlear Implants: Implications for Speech Recognition](https://doi.org/10.1371/journal.pone.0165476), *PLOS ONE* 11(10), e0165476 (31 October 2016). I read the 18-page PDF alone using layout-preserving text and rendered tables and figures. Page numbers are those printed in the article. This record distinguishes the article's statements from visual readings and simple counts of labels. It contains no reanalysis of underlying observations.

**Test register.** [A.csv](A.csv) lists 41 distinct numerical tests, including 18 GLM p entries, 15 Pearson pairs, two t tests and six F tests. Blanks denote omissions. Each F row preserves the one printed df. The Pearson rows repeat the one bound stated collectively on p. 8. The GLM rows have no printed test statistic or df. The model fit coefficients appear in their descriptions. Thresholds below use pulses per second (pps) and milliseconds (ms).

## Question, study population and setup

On pp. 1–3, the author argues that overlapping excitation can impair frequency coding. Spatial spread may vary by local nerve survival, distance or impedance. A short interval between pulses may introduce refractoriness or subthreshold adaptation, and prolonged stimulation may add spike-rate adaptation. Broad excitation might also recruit extra responsive fibers as rate increases. The proposed predictions are that low-rate monopolar detection thresholds best distinguish sites with broad versus narrow forward masking, and that omitting presumed broad sites improves speech in quiet and noise.

The article reports 10 postlingually deafened adults with Nucleus devices, some sequentially implanted bilaterally, written consent and East Carolina University review board approval (p. 3). The ear labels in Table 1 identify 13 ears from 10 people. Experiment 1 used 11 ears from nine IDs. S8R scored zero in quiet and noise and did not continue. S4L and S10L entered for Experiment 2, giving 12 ears from nine IDs. S1, S2 and S10 have two sides in Table 1.

### Table 1 (p. 4)

Times are in years. The last column adds the sites read from Figures 1–3 (pp. 7–9) in circle, square, triangle order. The 11 plotted ears have 24 site labels.

|Ear|Gender|Age|Implant use|Deafness|Device|Experiment|Fig. 1–3 sites|
|---|---|---:|---:|---:|---|---|---|
|S1L|M|75.3|12.2|0.1|CI24R(CS)|1, 2|11, 22|
|S1R|M|75.3|6.2|6.0|CI24RE (CA)|1, 2|8, 13, 1|
|S2L|F|48.4|2.0|41.5|CI24RE (CA)|1, 2|1, 5|
|S2R|F|48.4|1.9|41.5|CI24RE (CA)|1, 2|18, 5|
|S4L|F|54.8|2.4|0.4|CI24RE (CS)|2|—|
|S5L|F|79.8|4.3|3.5|CI512|1, 2|8, 19|
|S6R|F|82.3|2.1|65.2|CI24RE (CS)|1, 2|6, 22|
|S7R|F|68.5|3.2|27.9|CI24RE (CS)|1, 2|22, 3|
|S8R|M|78.9|3.2|26.0|CI24RE (CS)|1|12, 5|
|S9L|M|70.2|4.2|1.0|CI24RE (CS)|1, 2|14, 21|
|S10L|F|64.2|13.2|0.8|CI24R (CS)|2|—|
|S10R|F|64.2|1.5|12.4|CI24RE (CS)|1, 2|1, 13, 22|
|S12L|M|81.2|2.3|3.0|CI24RE (CS)|1, 2|11, 22|

All tests used MP 1+2 biphasic pulses with 25 µs phases and an 8 µs interval. Psychophysics used a Freedom processor and MATLAB with NIC II. Speech testing used a laboratory processor matching the everyday model, a loudspeaker 1 m ahead at 0° and a double-walled booth (pp. 3–4).

## Experiment 1

### Table 2 (p. 4) with Figure 1 codes (p. 7)

|Code|Stimulus class|Rate (pps)|Duration (ms)|Pulses|
|---|---|---:|---:|---:|
|LR1|Low rate|40|250|10|
|LR2|Low rate|80|250|20|
|SD1|Short, high rate|640|15.625|10|
|SD2|Short, high rate|640|31.25|20|
|HR1|Long, high rate|640|250|160|
|HR2|Long, high rate|900|500|450|

**Threshold protocol (p. 4).** Two or three arbitrarily selected electrodes per ear were tested with all six stimuli. LR and SD conditions matched in pulse count by index. HR2 represented common clinical testing. Participants bracketed the audible level using the method of adjustment (MOA) in 25, 5 or 1 clinical level units (CLU). A three-interval forced-choice staircase began 20 CLU higher, using two-down, one-up, with steps 10, 5, 2 and then 1 CLU. The text refers to seven reversals and takes the mean of the last six.

**Spatial measure (pp. 5–7).** A fixed 20 ms probe followed a 300 ms masker after a 10 ms gap, both at 900 pps. Seven masker positions were used where possible, one on site and three per side. MOA and a loudness rating of 9/10 set dynamic range (DR). Maskers started at 50% DR, with on-site loudness balanced across probes, off-site loudness matched to the corresponding on-site masker and sweeps in both directions to refine levels. The author cautions that the resulting currents may excite the probe region unequally.

Probe thresholds were obtained first alone and then with maskers. The probe began at 50% DR with a two-down, one-up rule and one random masker-plus-probe interval among three. The dB elevation at each separation was divided by the on-site elevation. Straight lines were fitted separately on the two sides against actual separation in mm, allowing for nonuniform spacing. A steeper negative slope denotes more rapid decay. The author notes nonlinearity, arbitrary sampling distances and frequent off-site peaks, especially for shallow curves. An unequal-size, unequal-variance t test of basal versus apical slopes gave **p > 0.05** (p. 7, statistic and df unreported). Slopes were averaged when both sides were available.

### Visual record of Figures 1–4

- **Figure 1 (p. 7)** plots thresholds in dB relative to 1 mA across the six conditions in Table 2 order. S2L and S2R show pronounced LR separation. Some site differences narrow at high rate, e.g. S9L. For S8R the E5 marker is below E12 at LR1/LR2 and above it at HR1.
- **Figure 2 (p. 8)** plots raw masking in dB by electrode steps, with basal offsets on the left, 0 at center and up to three steps each way. Array ends truncate some curves. S8R E5 reaches about 8 dB on site and falls close to zero either side. S7R E3 reaches roughly −2 dB at the far right. S2L E1 peaks off site.
- **Figure 3 (p. 9)** uses the same offsets and divides each curve by the on-site value. All curves meet 1 at zero. S2L E1 rises to nearly 2 at the first apical step. S7R E3 drops below zero. S8R E12 retains substantial off-site masking while E5 approaches zero.
- **Figure 4 (p. 10)** places slope (normalized masking/mm, axes −1 to 0.5) horizontally and threshold (dB relative to 1 mA, −25 to −5) vertically. The six panels are LR1/LR2, SD1/SD2 and HR1/HR2. Eleven ear symbols identify observations, with slopes on both sides of zero. Labels use lowercase r². Each matches the adjusted R² printed below, including positive 0.114 and 0.293. The caption attributes the adjustment to modeling both sources of variation.

### Table 3 (p. 9) and model claims (pp. 7–8)

Separate univariate general linear models (GLMs) used masking slope as response, subject as fixed factor and the specified threshold as covariate. The text associates the threshold test with between-site variation. The author describes R² as total variance explained, with adjustment for degrees of freedom. Bold marks the four underlined site entries identified by footnote a at Bonferroni **p < 0.008**. The corrected-model column is reproduced separately.

|Stimulus|Site p|Subject p|Corrected model p|R²|Adjusted R²|
|---|---:|---:|---:|---:|---:|
|LR1|**0.002**|0.233|0.141|0.636|0.303|
|LR2|**< 0.0001**|0.077|0.025|0.753|0.526|
|SD1|**0.003**|0.281|0.18|0.613|0.258|
|SD2|**0.005**|0.35|0.221|0.592|0.218|
|HR1|0.05|0.681|0.651|0.419|0.114|
|HR2|0.143|0.847|0.852|0.325|0.293|

The author reports a general decline in predictive strength from LR through SD to HR, with LR2 strongest, and interprets association within ears as the basis for site selection. No separate numerical test of differences in predictive strength appears.

### Table 4 (p. 11) and Pearson claims (p. 8)

All 15 pairwise Pearson correlations of thresholds are described as significant with family-wise Bonferroni control, all **p < 0.003**. No pair-specific p or df is printed.

|Stimulus|LR1|LR2|SD1|SD2|HR1|HR2|
|---|---:|---:|---:|---:|---:|---:|
|LR1|1|0.94|0.91|0.83|0.72|0.64|
|LR2||1|0.97|0.91|0.83|0.72|
|SD1|||1|0.95|0.9|0.79|
|SD2||||1|0.91|0.79|
|HR1|||||1|0.9|
|HR2||||||1|

## Experiment 2

**Selection and controls (pp. 5–6, 8–10).** After choosing LR2 from Experiment 1, the author measured 80 pps, 250 ms MOA thresholds across clinically active sites. Map 1 turned off five high-threshold electrodes, proceeding down the rankings without replacement and skipping immediate neighbors of prior selections. Map 2 turned off five random, also stated to be nonadjacent, electrodes. Overlap between maps was allowed. The text describes automatic frequency redistribution, otherwise unchanged clinical settings and retention of any deactivations for impedance or discomfort. The abstract and p. 15 use the shorthand of all sites active clinically. No volume increase was required. Ordering was randomized, with the participant blind to the order and the experimenter aware. Testing was acute, without acclimatization (p. 15).

**Speech measures (p. 6).** CUNY speech reception threshold (SRT) was measured twice per map in 55 dB(A) white noise with 4 Hz, 100% modulation and raised-cosine ramps. Noise extended 1.5 s before and 0.5 s after speech. Sentences began 20 dB above noise and changed in 2 dB steps, one-down, one-up, targeting 50% correct. Four lists per SRT yielded 12 reversals. The last six signal-to-noise ratios were averaged. The author notes possible underestimation at low signal-to-noise ratio. In quiet, two different 20-sentence TIMIT lists per condition were presented at 65 dB(A) with equalized root mean square levels. The score was percentage of words correctly repeated.

**Threshold dispersion (pp. 8–9).** The across-site SDs at 80 pps ranged from 0.6 to 2.8 dB, averaging 1.67 dB. The author reports greater variation than with clinical 900 pps, 500 ms thresholds, **t(11) = −2.9, p = 0.01**.

### Figures 5 and 6 (pp. 11–12)

Figure 5 plots the 80 pps thresholds in dB relative to 1 mA at sites 1–22 with different vertical scales. The table below reads grey circles and outlined squares from the rendered graphic. Gaps appear at S9L 1 and 15 and S10L 9 and 10. The S7R square outlines appear centered on both 1 and 2 despite the stated spacing rule. Methods (p. 6) describes six ears for map 2, Results (p. 10) six subjects. The six marked ears represent five person IDs.

Figure 6 displays clinical, map 1 and map 2 as black, grey and white bars, respectively, with standard errors on the group means. Values below are **approximate visual readings** in that order, rounded to about one unit, including an apparent zero-height S1R grey SRT bar. An em dash indicates no map 2 symbols or bars for that ear. Lower SRT and higher TIMIT are better.

|Ear|Fig. 5 grey sites|Fig. 5 square sites|Fig. 6 SRT, dB|Fig. 6 TIMIT, %|
|---|---|---|---|---|
|S1L|11,13,15,17,20|—|−2 / −3 / —|81 / 100 / —|
|S1R|1,13,16,19,22|—|4 / 0 / —|86 / 98 / —|
|S2L|1,12,14,16,18|—|8 / 4 / —|66 / 76 / —|
|S2R|14,16,18,20,22|—|6 / 4 / —|68 / 77 / —|
|S4L|1,3,6,14,16|3,9,13,18,20|13 / 8 / 17|64 / 63 / 47|
|S5L|4,6,8,11,22|—|8 / 3 / —|42 / 49 / —|
|S6R|6,8,14,18,20|5,10,13,15,19|31 / 20 / 26|39 / 46 / 29|
|S7R|6,16,18,20,22|1,2,10,16,18|7 / 8 / 14|37 / 60 / 50|
|S9L|10,12,14,16,19|—|5 / 6 / —|62 / 71 / —|
|S10L|3,6,12,20,22|2,4,8,14,16|25 / 21 / 28|16 / 25 / 20|
|S10R|1,11,13,17,21|6,9,12,15,19|15 / 8 / 10|60 / 70 / 61|
|S12L|1,3,10,12,16|9,13,16,19,22|18 / 10 / 28|26 / 44 / 7|
|Group mean bars|||12 / 8 / 21|54 / 65 / 36|

### Speech tests (pp. 10–12)

|Reported analysis|CUNY SRT|TIMIT quiet|
|---|---|---|
|Repeated-measures ANOVA across maps, p. 10|F(2) = 7.02, p = 0.01|F(2) = 6.22, p = 0.01|
|Planned map 1 vs clinical, p. 11|F(1) = 10.76, p = 0.02|F(1) = 9.18, p = 0.02|
|Planned map 2 vs clinical, p. 11|F(1) = 0.943, p = 0.37|F(1) = 0.733, p = 0.43|

The author calls both map effects and both map 1 improvements significant. Reported mean improvements are **4.01 dB SRT** and **11.14 percentage points TIMIT**. The random map is described as worse on average with neither difference significant. Denominator df, the handling of missing map 2 observations, a multiplicity adjustment for speech tests and a direct map 1 versus map 2 test are unspecified.

## Interpretations and disclosures

- **Pages 12–14.** The author states broader masking consistently accompanied higher low-rate thresholds within subjects, and cites S1L for similar patterns, S5L/S6R/S7R/S9L for narrowing threshold contrasts and S1L/S8R for reversals. Reduced temporal inhibition and reduced opportunity for extra neural recruitment at low rates are proposed explanations. Why 80 pps appeared stronger than 40 pps remains open. The author discusses focused stimulation as untested in this low-rate comparison and clinical interpolation as another possible reason for less clinical variation.
- **Pages 14–16.** The author describes gains for most participants, no apparent difference by apical versus basal concentration of omissions (no numerical test), mixed random responses, and possible small-sample limitations. Broader remaining frequency bands, reduced multi-electrode interaction and altered neural adaptation are considered. Absolute thresholds are described as insufficient to set an individual electrode count because the observed association was between sites rather than between subjects. Longer experience, cognition, spatial sampling and relationships to CT or modulation-based selection remain open. These mechanisms are discussion hypotheses.
- **Pages 1, 16–18.** The article declares raw files at [Dryad](https://doi.org/10.5061/dryad.v466m), support from Hearing Health Foundation and NIH NIDCD R03 DC014771-01A1, no funder role and no competing interests. It credits NZ across listed contributions, acknowledges data collection help and lists 40 references.
