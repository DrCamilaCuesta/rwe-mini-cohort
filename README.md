# RWE Mini Cohort — Observational Analysis (Portfolio-Grade)

**Author:** Maria Camila Cuesta  
**Focus:** Real-World Evidence (RWE) • Logistic Regression • Odds Ratios • ROC AUC • Reproducibility

This repository demonstrates a compact, professional workflow for **observational analysis**:
1) **Simulate** a cohort (synthetic) with exposure, outcome, and covariates.  
2) **Fit** a multivariable **logistic regression** and report **ORs with 95% CIs**.  
3) **Evaluate** discrimination with **ROC AUC** and publish figures.  
4) **Test** core logic with **pytest** for reliability.

---

## Project Structure
- `notebooks/rwe_mini_cohort.ipynb` — End-to-end workflow (EDA → model → outputs).
- `src/utils.py` — Clean utilities with docstrings & type hints (ORs+CI via statsmodels).
- `tests/` — Unit tests for data generation, fitting and plotting.
- `docs/wiki/` — Scientific documentation (methodology, dataset & ethics, reproduction, interpretation).
- `data/`, `outputs/`, `figures/` — Generated artifacts (ignored by git via `.gitignore`).

---

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q
jupyter notebook notebooks/rwe_mini_cohort.ipynb
```

**Expected outputs**
- `outputs/odds_ratios.csv` — ORs & 95% CIs
- `outputs/fit_summary.json` — model AUC and metadata
- `figures/roc_curve.png` — ROC curve
- `figures/or_bars.png` — OR bar plot with CIs

---

## Why this matters
This project mirrors day‑to‑day tasks in **RWE / HEOR / Drug Safety analytics**:
- Builds a **traceable** pipeline from data → model → figures.
- Communicates results with **clear documentation** and **tests**.
- Balances **statistical rigor** (CIs, AUC) with **engineering quality** (structure, reproducibility).

MIT Licensed. Synthetic data only.
