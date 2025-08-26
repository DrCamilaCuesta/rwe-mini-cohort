# RWE Mini Cohort — Observational Analysis

**Author:** Maria Camila Cuesta  
**Focus Areas:** Real-World Evidence (RWE) • Logistic Regression • Odds Ratios • ROC AUC • Reproducibility • Scientific Communication

---

## Overview

This repository showcases a professional workflow simulating an **observational cohort study** in the context of Real-World Evidence (RWE). The purpose is to demonstrate how data science and clinical research principles can be combined to analyze treatment effects, interpret outcomes, and communicate findings in a transparent and reproducible way.  

The project leverages **synthetic patient data** to replicate real-world challenges: adjusting for confounding factors, quantifying associations, and evaluating predictive performance. The emphasis is on clarity, reproducibility, and professional standards, making it a strong portfolio artifact for positions in **HEOR, RWE, and pharmacovigilance analytics**.

---

## What the Project Does

1. **Simulate a Cohort**  
   - Patients are synthetically generated with characteristics such as age, sex, comorbidities, and exposure to a drug.  
   - Outcomes (e.g., hospitalization events) are probabilistically assigned using clinically-inspired risk models.

2. **Fit Logistic Regression**  
   - A multivariable logistic regression is performed, including main effects and interaction terms.  
   - Results are expressed as **Odds Ratios (ORs) with 95% Confidence Intervals**, providing interpretable measures of association.

3. **Evaluate Model Performance**  
   - **ROC AUC** is calculated to quantify the ability of the model to discriminate between outcomes.  
   - Curves and visualizations are generated for clear communication.

4. **Generate Outputs**  
   - Publication-ready tables and figures, including adjusted ORs with confidence intervals and ROC curves.  
   - Exported CSV and JSON files to ensure full reproducibility of results.  

5. **Test and Validate**  
   - The project includes **unit tests** with pytest to verify data generation, model fitting, and plotting utilities, ensuring robustness and reliability.

---

## Repository Structure

- **`notebooks/rwe_mini_cohort.ipynb`** — End-to-end analysis workflow, from data generation and exploratory data analysis to modeling and visualization.  
- **`src/utils.py`** — Reusable functions for generating cohorts, fitting models, and plotting results, written with type hints and docstrings.  
- **`tests/`** — Automated tests validating correctness and reproducibility.  
- **`docs/wiki/`** — Scientific documentation including methodology, dataset ethics, reproduction guide, and interpretation notes.  
- **`data/`, `outputs/`, `figures/`** — Generated artifacts; ignored by Git to maintain a clean repo.  

---

## Expected Outputs

- `outputs/odds_ratios.csv` — Odds Ratios with 95% Confidence Intervals.  
- `outputs/fit_summary.json` — Model performance metrics (e.g., ROC AUC).  
- `figures/roc_curve.png` — ROC curve for model discrimination.  
- `figures/or_bars.png` — Bar plot of adjusted Odds Ratios with confidence intervals.  

---

## Why This Project Matters

This project replicates common analytical steps performed in **real-world data studies**:

- **Traceability:** Clear lineage from raw data generation to published figures.  
- **Statistical Rigor:** Adjusted models, confidence intervals, and discriminative metrics.  
- **Engineering Quality:** Modular code, reproducibility, automated testing, and comprehensive documentation.  
- **Communication:** Outputs are not just technical but are also interpretable and publication-ready.  

Such skills are directly aligned with the expectations in **pharmaceutical industry analytics, HEOR (Health Economics and Outcomes Research), and Drug Safety teams**.

---

## Documentation

A full scientific and technical breakdown is provided in the **Wiki**:

- **Methodology:** How the cohort and models are built, including formulas and rationale.  
- **Dataset & Ethics:** Why synthetic data is used and its limitations.  
- **Reproduction Guide:** How to replicate all outputs step by step.  
- **Interpretation & Limits:** Guidance on reading ORs, CIs, and AUC values, and understanding the boundaries of synthetic simulation.

👉 Refer to the `docs/wiki/` folder in this repository for detailed explanations.

---

## License

MIT License © 2025 — Maria Camila Cuesta.  
This project is for educational and portfolio purposes only. No real patient data is used.
