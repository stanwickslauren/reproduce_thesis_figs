"""Paths and shared settings for every notebook in this repo.

Edit the defaults below, or set the environment variables before starting Jupyter, e.g.
    export HELIOX_DATA_ROOT=/path/to/couple/data
    export HELIOX_WORK_ROOT=/path/to/a/folder/with/space
Every notebook runs `from config import *` in its first cell.
"""
import os
import sys

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))

# Raw recordings: one folder per bird/session/epoch holding bout_df.pkl and sf_dict.pkl.
DATA_ROOT = os.environ.get('HELIOX_DATA_ROOT', '/mnt/cube/tsmcpher/proj/couple/data')

# Everything the pipeline writes goes under WORK_ROOT.
WORK_ROOT = os.environ.get('HELIOX_WORK_ROOT', '/mnt/cube/lstanwic/mne_2026/couple_dataset')
INPUTS_ROOT = os.path.join(WORK_ROOT, 'mne_inputs')            # pipeline/01: spectrograms + binned spikes
RESULTS_ROOT = os.path.join(WORK_ROOT, 'mne_results')          # pipeline/02-04: fits, scored tables, caches
BEHAVIOR_ROOT = os.path.join(WORK_ROOT, 'behavior_affectedness')
BEHAVIOR_EXPORT = os.path.join(BEHAVIOR_ROOT, 'export_v2', 'couple_behavior_data.pkl')   # pipeline/05b
BEHAVIOR_TABLES = os.path.join(BEHAVIOR_ROOT, 'affectedness_stats')   # CSVs shared by the Fig 1.8 notebooks

# Folder holding within_song_data.pkl (tempo metrics per song), from the heliox behavior-paper repo.
# Only figures/fig1_8/1_affectedness_index_stats needs it.
BEHAVIOR_PAPER_DATA = os.environ.get('HELIOX_BEHAVIOR_PAPER_DATA', os.path.join(BEHAVIOR_ROOT, 'behavior_paper_data'))

# Where the figure notebooks save their panels (one subfolder per figure).
FIGS_ROOT = os.environ.get('HELIOX_FIGS_ROOT', os.path.join(WORK_ROOT, 'thesis_figures'))

# MNE fitting code (module oe_acute.MNE2, which also needs pyMNE).
MNE_CODE_DIR = os.environ.get('HELIOX_MNE_CODE', '/mnt/cube/lstanwic/code')
if MNE_CODE_DIR not in sys.path:
    sys.path.append(MNE_CODE_DIR)

# Bird 3 (6 sung bouts in heliox) is left out of every song-behavior analysis (Fig 1.8).
EXCLUDE_BEHAVIOR_BIRDS = ['s_b1361_25']


def notify(*args, **kwargs):
    """The working notebooks sent phone notifications here; the repo version does nothing."""
    pass
