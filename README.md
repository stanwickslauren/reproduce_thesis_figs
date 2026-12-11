# Heliox MNE analysis: HVC and NCM during singing and playback

Code for the chapter *Neural reweighting of song prediction and auditory feedback in the European starling*
(Stanwicks, McPherson and Gentner; UC San Diego dissertation, 2026). It covers everything from inspecting the
raw recordings to every data figure and table. Figure numbers follow the chapter (Figures 1.1 to 1.8,
Tables 1.1 to 1.6).

For each unit we fit second-order maximum noise entropy (MNE) models that relate spiking to the song after each
spike (**future** model, `FORWARD` in the code) or before it (**past** model, `REVERSE`). We fit them separately in
regular air and in heliox, during singing (`sung`) and playback (`stim`). Most results are about past minus
future held-out prediction accuracy (distance from the diagonal).

## Layout

```
config.py                 paths and shared settings (edit this first)
environment_mne.yml       environment for the pipeline and figures 1.1 to 1.8 D
environment_behavior.yml  environment for the song export and the behavior notebooks (Fig 1.8)
pipeline/                 run once, in order
figures/fig1_X/           one folder per figure; each notebook names the panels it makes
```

## Setup

1. **Data.** The raw recordings (`bout_df.pkl` and `sf_dict.pkl` per session, 18 to 40 GB each) are not in this
   repository. They are available from the authors on request. Point `DATA_ROOT` in `config.py` at them.
   Only steps 00, 01, 02c, 04 and 05b read `bout_df.pkl` (see "Rerunning from existing results" below).
2. **MNE code.** The fitting functions come from the `oe_acute.MNE2` module, which also needs `pyMNE`. Put the
   folder that holds `oe_acute` at `MNE_CODE_DIR` in `config.py`.
3. **Environments.** `conda env create -f environment_mne.yml` and `conda env create -f environment_behavior.yml`.
   The behavior environment needs `soundsig`, `avgn` and `vocalseg` (see that file).
4. **Paths.** Set `WORK_ROOT` (everything the pipeline writes) and, for Fig 1.8 A, `BEHAVIOR_PAPER_DATA`
   (the folder holding `within_song_data.pkl` from the heliox behavior-paper repository).

Every notebook finds `config.py` by itself, so you can open them from any folder inside the repo.

## Pipeline (run in order)

| Step | Notebook | What it does | Time |
|---|---|---|---|
| 00 | `pipeline/00_inspect_data` | Lists every session, counts units, song and playback; caches the data-volume table | minutes per session |
| 01 | `pipeline/01_import_and_balance` | Drops calls, balances regular air and heliox bouts (seed 0), builds spectrograms and binned spikes | about 1 h |
| 02a | `pipeline/02a_fit_singing` | Future and past MNE fits, singing, real and shuffled spike times | 5 to 85 min per fit |
| 02b | `pipeline/02b_fit_playback` | The same for playback, all stimuli pooled | 1.5 to 6 h per fit |
| 02c | `pipeline/02c_fit_stimclasses` | Inputs and fits per playback stimulus (CON, BOS air, BOS heliox) | hours |
| 03a | `pipeline/03a_score_and_gate` | Held-out accuracy, coefficient-shuffle null, BH-corrected quality gate; writes `merged_{bird}_{sess}.pkl` | under 1 h |
| 03b | `pipeline/03b_score_and_gate_stimclasses` | The same per stimulus; writes `merged_stimclass_*.pkl` | under 1 h |
| 04 | `pipeline/04_time_effects` | Per-bout accuracy, time-course LMEs, half-block RF refits (drift) | hours |
| 05a | `pipeline/05a_behavior_functions` | Library of segmentation and feature functions (loaded by 05b; no need to run it) |  |
| 05b | `pipeline/05b_behavior_export` | Syllables, BioSound features and spectrograms from every session; writes `couple_behavior_data.pkl` | hours |

02a to 02c, 03 and 04 use `N_JOBS = 20`. Steps 05a and 05b run in the behavior environment. Most steps skip work
that is already on disk (`SKIP_EXISTING`, `REBUILD_*` flags), so a crash can be resumed by rerunning.

## Rerunning from existing results

With the pipeline's outputs in place under `WORK_ROOT`, every figure notebook runs without the raw recordings:

- **Skip 00, 01 and 05b.** They only rebuild inputs that are already on disk (the data-volume cache, the MNE
  inputs and `couple_behavior_data.pkl`), and they need `bout_df.pkl`.
- **02a to 03b** skip every fit and score that already exists, so rerunning them only checks the outputs.
- **04** loads its cached LMEs. It fits only what the figures use: the RF-similarity drift model is off
  (`FIT_RF_SIMILARITY_LME = False`), and the notebook stops before section 8 (heliox exposure epochs), which no
  figure uses. Set `RUN_SECTION_8 = True` in the stop cell to run it.
- **Fig 1.8 step 1** (`1_affectedness_index_stats`): the separability cell runs its 100 shuffle refits in parallel
  (`AUC_N_JOBS = 20`) and caches the results to `affectedness_separability.pkl` in `BEHAVIOR_TABLES`; set
  `REBUILD_SEP = True` to recompute. Results do not depend on the number of workers.
- **Fig 1.8 E, F** (`5_EF_bout_level`) links each fitted bout to its syllables and caches the links to
  `bout_links.csv` in its `OUT_DIR`. A session whose clocks do not line up is linked through its `bout_df.pkl`; if
  that file is gone, the session's links are read from `bouts_accuracy_behavior.csv`, saved by an earlier full run.

## Figures

Each figure notebook only reads what the pipeline wrote, apart from a few per-notebook caches it builds the first
time. Figures save to `FIGS_ROOT/fig1_X/`, except the two Fig 1.8 notebooks noted below.

| Figure | Panels | Notebook | Needs |
|---|---|---|---|
| 1.1 | E, F, Table 1.1 | `fig1_1/fig1_1_EF_data_volume` | 00 |
| 1.2 | D, E, F | `fig1_2/fig1_2_DEF_example_prediction` | 02a, 03a |
| 1.2 | G, H (and the single vs multi-unit numbers in 1.2.4) | `fig1_2/fig1_2_GH_sua_vs_mua` | 03a |
| 1.3 | A, B | `fig1_3/fig1_3_AB_past_vs_future_scatter` | 03a |
| 1.3 | C, D, Table 1.2 | `fig1_3/fig1_3_CD_lme_table1_2` | 03a |
| 1.3 | E | `fig1_3/fig1_3_E_cross_prediction` | 02a, 02b, 03a |
| 1.4 | A, B, G | `fig1_4/fig1_4_ABG_past_vs_future_scatter` | 03a |
| 1.4 | C, H, I, Table 1.3 | `fig1_4/fig1_4_CHI_lme_table1_3` | 03a |
| 1.4 | D | `fig1_4/fig1_4_D_shift_vs_accuracy` | 03a |
| 1.4 | E, F | `fig1_4/fig1_4_EF_temporal_profiles` | 02a, 02b, 03a |
| 1.5 | A to D, F to I, Tables 1.4, 1.5 | `fig1_5/fig1_5_time_course` | 04 |
| 1.5 | E | `fig1_5/fig1_5_E_centroid_by_session` | 02a, 02b, 03a |
| 1.6 | A to C, Table 1.6 | `fig1_6/fig1_6_stimulus_classes` | 02c, 03b |
| 1.7 | A to F | `fig1_7/fig1_7_AF_rf_stability` | 02a, 02b, 03a |
| 1.7 | G | `fig1_7/fig1_7_G_rf_drift` | 04 |
| 1.8 | (tables for A) | `fig1_8/1_affectedness_index_stats` | 05b |
| 1.8 | A | `fig1_8/2_A_separability` | step 1 above |
| 1.8 | B, C | `fig1_8/3_BC_song_features` | 05b |
| 1.8 | D | `fig1_8/4_D_shift_vs_song_change` | 03a, 05b |
| 1.8 | E, F | `fig1_8/5_EF_bout_level` | 02a, 03a, 05b |

Not generated here: Fig 1.1 A to D (schematics, setup photo and an example raster) and Fig 1.2 A to C (model
schematic and example features).

Notes:
- In Fig 1.8, notebooks 1 to 3 run in the behavior environment and 4 and 5 in the MNE environment (they read the
  fits and the behavior export; the classifier needs scikit-learn 1.0 or newer). `4_D` and `5_EF` save figures to
  their own `OUT_DIR` under `RESULTS_ROOT/mnefigs/`; `1_affectedness_index_stats` and `2_A_separability` save to
  `BEHAVIOR_TABLES`.
- Bird 3 (`s_b1361_25`, 6 sung bouts in heliox) is excluded from every behavior analysis (`EXCLUDE_BEHAVIOR_BIRDS`
  in `config.py`, `EXCLUDE_SUNG` in the two Fig 1.8 notebooks that read the fits).
- Bird and session names in the chapter: Bird 1 = `s_b1580_24`, Bird 2 = `s_b1349_23`, Bird 3 = `s_b1361_25`,
  Bird 4 = `s_b1542_25`; sessions are numbered by date within each bird.
- LMEs are fit once and cached (`RESULTS_ROOT/lme_cache`, `RESULTS_ROOT/time_effects/lme_cache`); set the
  notebook's `REFIT` or `REBUILD` flag to refit.

## Running the analysis on other data

The companion repository [`mne_pipeline_example`](https://github.com/stanwickslauren/mne_pipeline_example) has the same pipeline and analyses organized by question rather
than by figure. Every dataset-specific setting (sessions, birds, example session, exclusions) is in its
`config.py`, and it includes a description of the input format and a synthetic dataset for testing.

## Citation

Stanwicks L. L., McPherson T. S., Gentner T. Q. Neural reweighting of song prediction and auditory feedback in
the European starling. In: *Singing Through Altered Feedback*, PhD dissertation, University of California San
Diego, 2026.
