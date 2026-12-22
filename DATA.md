# Data, permissions and limits

**No Zhou workbook cells were available for this audit.** All individual 2016 estimates in this repository come from published figures. The two experiments belong to a single study. Do not treat the figure-based estimates as an independent sample or substitute them for the author's measurements.

## Source chain

| Material | What was checked | What remains open |
|---|---|---|
| [Zhou, PLOS ONE 11, e0165476, 31 October 2016](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0165476) | Read all sections, captions, Tables 1–4, Figures 1–6 and end matter. [Publisher JATS](data/article.xml), [reader A](data/readers/A.md), [reader B](data/readers/B.md). | Original software, syntax and trial logs |
| [Zhou, Dryad, 19 October 2017](https://doi.org/10.5061/dryad.v466m) | [Public API inventory](https://datadryad.org/api/v2/versions/16993/files) and [frozen metadata](data/dryad_files.json), version 16993, file 58090. The page reports CC0. | File contents, correspondence to print and provenance of any changes before deposit |
| [Lien et al. 2025, Supplement 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12310961.1/41598_2025_9610_MOESM1_ESM.xlsx) | [14-row numerical extract](data/lien.csv) checked against Sheet1. [Code](analysis/meta.py) and [interpretation](FOLLOWUP.md). | Underlying individual observations for the review, dependence across studies |

The requested file is `PlosOne_raw_data_with_map2_results_V2.xlsx`. Dryad reports 17,559 bytes and MD5 `fd220e8f0d4c5f18922e6bd4057b49fb`. This is an inventory identifier, not a locally calculated digest. On 22 December 2026 the dataset page required login, the anonymous file request was forbidden and the API required a bearer token. [Dryad explains the access change](https://blog.datadryad.org/2026/12/18/bots-force-dryad-to-require-log-in-to-download-open-data/). Neither the [ECU metadata record](https://thescholarship.ecu.edu/entities/datarecord/f74f812d-a5fd-44fc-987c-091e8265357b/full) nor the DataONE index provided a verified independent copy. No credentials were used. No outside party was contacted.

The metadata describes Sheet 1 as sites, masking slopes and thresholds. It describes Sheet 2 as array thresholds and speech results for clinical, targeted and random programs. It does not establish the presence of trial-level masking, exact spacing, clinical 900 pps thresholds, programmed contact IDs, word counts, run-by-run SRTs, frequency-band files or a random seed. None of these omissions can be attributed to the workbook without opening it. [Optional intake](analysis/workbook.py) checks the supplied file against metadata and inventories both sheets, formulas, caches and error cells. It cannot assign scientific meaning to unseen columns. **Neither sheet has passed a cell audit.**

To upgrade the evidence, preserve the supplied file and digest, compare every observed ear/site against [sites](results/sites.csv) and [array](results/array.csv), resolve units and coding before any join, and retain zero separately from missing. Compare the sign and units of slopes, check source formulas, and replace only the appropriate data inputs in an explicitly versioned rerun. Compare [speech](results/speech.csv) to run or map means with the exact score denominators. An extracted final slope still cannot verify every upstream reversal.

## Source integrity and license

The [article PDF](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0165476&type=printable) has SHA-256 `a481e581dde57da5d721dbd9b2de7af99154f983357fa025b4a09c023645fbad`. The [publisher XML](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0165476&type=manuscript) has SHA-256 `93231613990a40dcbcb4816e3b6ff1ee3a6dd88cc9bb8a4194359091f9ffe700`. The six original JPEGs extracted without rescaling and the XML are © Ning Zhou 2016, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The plots in figures/ and readings in results/ are new interpretations. [Check source JPEGs](verification/check_sources.py) against a matching PDF. Lien supplement SHA-256 is `10140aadaaa25b307f3ec4ad3fa1482f3de7d2c95c952af6c679be9f30bb0900`. Attribution and links to the supplement and notebook are in [FOLLOWUP](FOLLOWUP.md).

Only study codes already in the publications are used. Do not attempt reidentification. This is a local AI audit, without author access or external human review. It has no clinical programming purpose.

## Units and linkages

| Set | People | Ears | Repeated observations |
|---|---:|---:|---|
| Table 1 union | 10 | 13 | S1, S2 and S10 contribute bilateral records somewhere in the study |
| Experiment 1 | 9 | 11 | S1 and S2 bilateral. 24 probes, two per ear except three for S1R and S10R. Six threshold conditions on the same probes. |
| Experiment 2 | 9 | 12 | S1, S2 and S10 bilateral. Two SRT runs and two 20-sentence TIMIT lists per tested map described. |
| Both experiments | 8 | 10 | S8R left testing after zero recognition. S4L and S10L entered only Experiment 2. |
| All maps | 5 | 6 | S4L, S6R, S7R, S10L, S10R, S12L. No random-map outcome for the other ears. |

S10L adds an ear to Experiment 2, not a new person relative to S10R. The trial, electrode, ear and person answer different questions. Speech inference is based on one plotted score per ear and map. Replicate trials and sentence lists do not add people. Missing random conditions are structurally absent. No imputation is made.

## Table and figure checks

1. The two readers agree on the full roster, devices, ages and durations in [Table 1](data/readers/A.md). The extraction script checks experiment membership against the XML. Device suffixes are preserved as printed. The Methods and roster take precedence over casual references to all electrodes being active and to six people in the control condition.
2. Table 2 gives 40/250, 80/250, 640/15.625, 640/31.25, 640/250 and 900/500 in pps/ms. Their pulse counts are 10, 20, 10, 20, 160 and 450. LR1/SD1 and LR2/SD2 match pulse count. Rate and duration still vary jointly.
3. [Table 3](results/table3.csv) and [Table 4](results/pearson.csv) were checked against both readers and re-estimated using published coordinates. See [statistical notes](STATISTICAL_NOTES.md).
4. [Figure audit](FIGURE_AUDIT.md) links each panel to its source and executable readings. All files called “constructed”, “witness”, “snap” or “grid” record mathematical possibilities. They contain no recovered participant measurements.
