# Main Factors Affecting Football Players' Market Value in Big-5 European Leagues

**Authors:** Mukhamedzhan Kadir, Yerkanat Manapuly (School of Digital Technologies, Narxoz University)

**Version:** v2.0.0 (revised after peer review; replaces the v1.0.0 synthetic-data pipeline)

Econometric analysis (log-quadratic OLS with club-clustered standard errors) and machine-learning
benchmark (Ridge, Random Forest, XGBoost, LightGBM) of the market value of **1,288 outfield players**
(≥ 900 minutes, season 2020/21) in the English Premier League, La Liga, Serie A, Bundesliga and Ligue 1.

---

## 1. Data

| Item | Value |
| --- | --- |
| Source | Kaggle: *European Football Players Market Value* by mubarak2000 — <https://www.kaggle.com/datasets/mubarak2000/european-football-players-market-value> (Version 1, 2023-11-16) |
| Original providers | Market values: Transfermarkt; performance statistics: FBref |
| Season | Performance 2020/21, market value snapshot of summer 2021 |
| Raw file | `data/raw/PlayerValueData.csv` (2,075 players × 548 columns) |
| Licence | Not declared by the Kaggle uploader. The file is included here only for non-commercial academic reproducibility. If you prefer, download it from the link above and save it under the same name. |

### Sample selection (`reports/sample_flow.csv`)

| Step | Rows left |
| --- | ---: |
| Raw Kaggle file | 2,075 |
| Drop players with ambiguous (shared) names* | 2,055 |
| Drop goalkeepers | 1,858 |
| Drop players with no 2020/21 minutes | 1,726 |
| Keep players with ≥ 900 minutes | 1,315 |
| Drop players with missing contract length (`fail` in source) | **1,288** |

\* In the source file six names (e.g. two different "Ben Davies") received identical performance statistics, so they are removed.

Final sample: **511 Defenders, 423 Midfielders, 354 Forwards, 98 clubs.**

---

## 2. Key results

**RQ1 – Positional premiums** (Model 2, club-clustered SE): Forwards **+69.8 %** and Midfielders **+42.0 %**
over Defenders (joint Wald χ²(2) = 155.3, p < 0.001). With club fixed effects: +66.6 % and +32.1 %.

**RQ2 – Age** : concave profile with an interior peak at **21.6 years** (Midfielders, 95 % cluster-bootstrap CI 16.8–23.9)
and **22.1 years** (Defenders, CI 18.0–23.9); for Forwards value declines with age over the observed range.
Age × position interaction: χ²(4) = 14.6, p = 0.006. Age-bin model: −42 % at 30–31 and −70 % at ≥ 32 relative to 24–25.

**RQ3 – Position-specific per-90 metrics** (estimated within each position, blocks of metrics, joint Wald tests):
significant in every position (p < 0.001); ΔAdj R² = +0.26 (FW), +0.18 (MF), +0.11 (DF).
Largest effects per +1 SD: xG/90 for Forwards (+62.7 %), progressive passes/90 for Midfielders (+44.4 %) and Defenders (+42.6 %).

**Benchmark** (repeated 10 × 5 CV, 50 folds, identical features and folds, Duan smearing):

| Model | CV R² (log) | MAE (€M) |
| --- | :---: | :---: |
| XGBoost + per-90 | 0.587 | 7.29 ± 0.46 |
| LightGBM + per-90 | 0.571 | 7.37 ± 0.51 |
| Random Forest + per-90 | 0.552 | 7.58 ± 0.45 |
| OLS Model 2 + per-90 | 0.582 | 8.07 ± 0.59 |
| Ridge + per-90 | 0.581 | 8.07 ± 0.59 |
| OLS Model 2 (no per-90) | 0.403 | 9.95 ± 0.53 |
| Baseline (position + league) | 0.099 | 11.27 ± 0.59 |

On the log scale OLS and XGBoost are statistically indistinguishable (corrected paired t-test p = 0.69);
on the euro scale XGBoost has a lower MAE (−€0.78M, p = 0.004).

---

## 3. Repository structure

    ├── data/
    │   ├── raw/PlayerValueData.csv            # Kaggle file (input)
    │   └── processed/cleaned_players_data.csv # created by notebook 01
    ├── notebooks/
    │   ├── 01_data_cleaning.ipynb             # sample selection, variables  -> sample_flow.csv
    │   ├── 02_models.ipynb                    # Table II, RQ1–RQ3, VIF, Breusch–Pagan
    │   └── 03_benchmarks_figures.ipynb        # Table III (10×5 CV), Figures 2–6
    ├── reports/
    │   ├── sample_flow.csv                    # selection flow (rows left per step)
    │   ├── tables/                            # every number reported in the paper
    │   └── figures/                           # PNG (300 dpi) + PDF
    ├── run_all.py                             # runs the three notebooks in order
    ├── requirements.txt / environment.yml / Dockerfile
    └── LICENSE                                # MIT (code only)

| Paper element | File |
| --- | --- |
| Table II (descriptives) | `reports/tables/table2_descriptives.csv` |
| Table III (benchmark) | `reports/tables/table3_cv_benchmarks.csv`, `table3_paired_tests.csv` |
| Table IV (RQ1–RQ3) | `rq1_model2_clustered.csv`, `rq2_age_vertices.csv`, `rq3_joint_tests.csv`, `rq3_coefficients.csv`, `model_fit.csv` |
| Figures | `reports/figures/fig2_…fig6_*.png` |

---

## 4. How to reproduce

**Option A – one command**

```bash
pip install -r requirements.txt
python run_all.py
```

**Option B – Jupyter:** open the `notebooks/` folder and run `01`, `02`, `03` in order (*Run All*).

**Option C – Docker**

```bash
docker build -t big5-valuation .
docker run --rm -v "$(pwd)/reports:/app/reports" big5-valuation
```

All random procedures use `seed = 42` (repeated K-fold splits, cluster bootstrap, tree models).
Runtime on a laptop: about 3 minutes. Tested with Python 3.10–3.13.

---

## 5. Limitations

Single-season cross-section; crowdsourced Transfermarkt values (in this file about 10 % below the published
Transfermarkt figures, which only shifts the intercept of the log model); no club-tier or injury data;
tree-model hyper-parameters fixed a priori (not tuned).

## 6. Citation

```bibtex
@misc{kadir2026big5,
  author = {Kadir, Mukhamedzhan and Manapuly, Yerkanat},
  title  = {Main Factors Affecting Football Players' Market Value in Big-5 European Leagues},
  year   = {2026},
  url    = {https://github.com/muhamed434/big5-player-valuation-econometrics}
}
```
