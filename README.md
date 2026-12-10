# Ground-Robot Motion Forecasting

Companion materials for the manuscript *Empirical Calibration and Directional Geometry of Trajectory Uncertainty Regions for Ground-Robot Motion Evaluation* (V56).

This archive contains the offline coverage-sensitivity evaluation on archived development recordings, with 24 recording folds, nine seeds and four nominal coverage levels. It is a partial research-results release, not a complete reproduction of every experiment in the manuscript.

## Contents
- `results/coverage_sensitivity_records.csv`: 2,592 fold/seed/shape/coverage-level evaluations.
- `results/coverage_sensitivity_summary.csv`: 12 group summaries, using the arithmetic mean across fold/seed evaluations.
- `docs/replay_validation.txt`: archived experiment completion and replay check.
- `DATA.md`: original dataset references.
- `summarize.py`: verifies the published summary against the supplied records using Python 3 standard library.

Run `python summarize.py` from the repository directory. Raw sensor recordings and simulator implementation are not included. The development recordings are repeatedly evaluated; this release does not represent an independent test.

## Citation
Please cite the associated manuscript when it becomes available. No publication DOI is assigned in this package.
