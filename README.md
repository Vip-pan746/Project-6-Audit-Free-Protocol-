# auditpairs-protocol

Code, data snapshot and results for the paper **"A Leakage-Audited Walk-Forward Protocol for Pairs Trading: Pricing Look-Ahead Bias and the Power of the Comparison on 346 NSE Stocks"**.

The paper is a protocol paper. It makes **no claim of a profitable strategy**: the selector's Sharpe ratio (0.58) is not distinguishable from the other methods (smallest Holm-adjusted *p* = 0.400; minimum detectable difference 1.11–1.59 Sharpe units).

## Layout

| Path | Content |
|---|---|
| `auditpairs/` | Python package (walk-forward folds, share-based engine, FSCB / FSCB-WF, seven baselines, leak injectors, audits, inference) |
| `notebooks/Pairs_AB_merged_colab_RUNME_v2.ipynb` | Single notebook that writes the package and runs the whole pipeline; `..._executed.ipynb` is the run reported in the paper |
| `data/` | Price snapshot used for every result: `adj.parquet`, `close.parquet`, `volume.parquet` (3,929 trading days x 346 stocks, 2010-01-04 to 2025-12-31), constituent lists, Step-0 data-quality audit |
| `results/tables/` | 29 CSV tables produced by the reported run |
| `results/figures/` | 31 PNG figures from the reported run |
| `results/logs/` | data manifest, protocol lock (sealed 2026 holdout), pytest report, MLflow store (52 runs) |
| `results/legacy/` | 2025 holdout files from the earlier THCSN-PT run (see note 3) |
| `scripts/` | `verify_numbers.py`, `make_paper_tables.py`, `make_paper_figures.py`, `run_pipeline.sh`, `compare_rerun.py` |
| `tests/` | 9 pytest tests |

## Quick start (a few minutes, no re-computation)

```bash
pip install -r requirements.txt
python -m pytest tests -q               # 9 tests
python analysis.py                       # every number quoted in the paper, traced to a CSV
python make_figures.py                   # tables and figures -> results/paper_assets/
```

`analysis.py` exits with status 0 only if all checks pass.

## Full re-run of the pipeline

```bash
python run_ablation.py                                      # FAST profile, as reported; compares with results/tables
PAIRS_PROFILE=FULL sh scripts/run_pipeline.sh               # 2000 resamples, 100 placebos, all folds audited
```

The run is headless and reads `data/` (no network). Expect roughly 30-60 minutes on two CPU cores for the FAST profile; the FULL profile takes longer.

## Notes

1. **Profile.** The reported run used `PROFILE="FAST"`: 1,000 bootstrap resamples, 30 placebo portfolios (smallest attainable placebo *p* = 1/31 = 0.032), selection and negative-control audits on folds 1, 3 and 6 (alignment audits on all six). This is stated in the paper (Setup, Limitations).
2. **Data.** `data/` is a fixed Yahoo Finance snapshot (downloaded 2026-10-08, four tickers failed and are excluded). Constituents are current index members, so the universe has survivorship bias and absolute returns are overstated; the paper's claims are comparative.
3. **2025 holdout.** `results/legacy/s12_holdout_performance.csv` comes from the earlier THCSN-PT run (FSCB-WF Sharpe -1.42, 14 trades), not from this pipeline.
4. **Sealed 2026 test.** `results/logs/protocol_lock_2026.json` records the code hash and data end date at lock. The 2026 forward test has not been run.
5. **Reproducibility check.** A full FAST re-run from `data/` on a clean machine reproduced 25 of 29 tables to within 1e-6 and the last tables (the B4 classifier-arm tables, not used in the paper) to within 0.013 (Sharpe differences <= 0.004), consistent with non-deterministic classifier training. `final_audit.csv` differs only in run-time strings; all 64 checks pass. `compare_rerun.py` encodes these tolerances.

## Citation

See `CITATION.cff`. Licence: MIT.
