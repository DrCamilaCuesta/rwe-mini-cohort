\
"""
RWE Mini Cohort utilities — Maria Camila Cuesta

This module simulates a small observational cohort, runs a logistic regression
with 95% confidence intervals using statsmodels, computes ROC AUC using
scikit-learn, and provides plotting helpers. Designed for clarity, reproducibility,
and professional readability.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Tuple

import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, roc_curve
import matplotlib.pyplot as plt
from pathlib import Path


@dataclass
class FitResult:
    """Container for model results to aid typing and clarity."""
    odds_ratios: pd.DataFrame  # columns: variable, OR, LCL, UCL, pvalue
    roc_auc: float


def generate_synthetic_patients(n: int = 800, seed: int = 42) -> pd.DataFrame:
    """
    Generate a synthetic patient cohort with simple but clinically plausible signals.

    Variables
    ---------
    - age: 20–85 years (integer)
    - sex: 'M'/'F'
    - comorbidity: 0/1 (e.g., chronic condition)
    - exposed: 0/1 (drug exposure)
    - outcome: 0/1 (e.g., hospitalization)

    Outcome mechanism (logit scale)
    -------------------------------
    logit(P(outcome=1)) = b0 + b1*exposed + b2*age + b3*comorbidity + b4*(exposed*comorbidity)

    Returns
    -------
    DataFrame with columns: age, sex, comorbidity, exposed, outcome
    """
    rng = np.random.default_rng(seed)
    age = rng.integers(20, 86, size=n)  # 20..85
    sex = rng.choice(["M", "F"], size=n, p=[0.48, 0.52])
    comorbidity = rng.binomial(1, 0.35, size=n)  # 35% with comorbidity
    exposed = rng.binomial(1, 0.5, size=n)      # 50% exposure

    # Coefficients: stronger risk with exposure & comorbidity, age effect
    b0 = -3.0
    b_exposed = 0.9
    b_age = 0.025
    b_comorb = 0.9
    b_inter = 0.5  # interaction: exposure effect higher if comorbidity=1

    logits = (
        b0
        + b_exposed * exposed
        + b_age * age
        + b_comorb * comorbidity
        + b_inter * (exposed * comorbidity)
    )
    prob = 1.0 / (1.0 + np.exp(-logits))
    outcome = rng.binomial(1, prob, size=n)

    df = pd.DataFrame(
        {
            "age": age,
            "sex": sex,
            "comorbidity": comorbidity,
            "exposed": exposed,
            "outcome": outcome,
        }
    )
    return df


def fit_logistic_or_ci(df: pd.DataFrame) -> FitResult:
    """
    Fit a logistic regression (statsmodels) and return Odds Ratios with 95% CIs.

    Model: outcome ~ age + comorbidity + exposed + exposed:comorbidity

    Returns
    -------
    FitResult:
        odds_ratros: DataFrame with columns [variable, OR, LCL, UCL, pvalue]
        roc_auc: AUC computed using scikit-learn on the same covariates
    """
    # Design matrix
    X = df[["age", "comorbidity", "exposed"]].copy()
    X["exposed_comorbidity"] = df["exposed"] * df["comorbidity"]
    X = sm.add_constant(X, has_constant="add")
    y = df["outcome"].astype(int)

    # statsmodels Logit for coefficients and CIs
    model = sm.Logit(y, X)
    res = model.fit(disp=False)
    params = res.params
    conf = res.conf_int()
    pvalues = res.pvalues

    # Exponentiate to get OR and CI
    or_table = pd.DataFrame(
        {
            "variable": params.index,
            "OR": np.exp(params.values),
            "LCL": np.exp(conf[0].values),
            "UCL": np.exp(conf[1].values),
            "pvalue": pvalues.values,
        }
    )

    # AUC via sklearn
    lr = LogisticRegression(max_iter=1000)
    lr.fit(X.drop(columns="const"), y)
    pred = lr.predict_proba(X.drop(columns="const"))[:, 1]
    auc = roc_auc_score(y, pred)

    return FitResult(odds_ratios=or_table, roc_auc=float(auc))


def plot_roc_curve(df: pd.DataFrame, save_path: Path) -> Path:
    """Plot and save ROC curve; returns path to the saved image."""
    X = df[["age", "comorbidity", "exposed"]].copy()
    X["exposed_comorbidity"] = df["exposed"] * df["comorbidity"]
    y = df["outcome"].astype(int)
    lr = LogisticRegression(max_iter=1000)
    lr.fit(X, y)
    proba = lr.predict_proba(X)[:, 1]
    fpr, tpr, _ = roc_curve(y, proba)

    plt.figure(figsize=(7, 5))
    plt.plot(fpr, tpr, label="ROC")
    plt.plot([0, 1], [0, 1], "--")
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("ROC Curve — RWE Mini Cohort")
    plt.legend()
    save_path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(save_path, dpi=160)
    plt.close()
    return save_path


def plot_or_bars(or_table: pd.DataFrame, save_path: Path) -> Path:
    """Bar plot of Odds Ratios with 95% CIs; returns path to image."""
    df_plot = or_table[or_table["variable"] != "const"].copy()
    x = np.arange(len(df_plot))
    y = df_plot["OR"].values
    yerr_low = y - df_plot["LCL"].values
    yerr_up = df_plot["UCL"].values - y
    yerr = np.vstack([yerr_low, yerr_up])

    plt.figure(figsize=(8, 5))
    plt.errorbar(x, y, yerr=yerr, fmt="o")
    plt.axhline(1.0, linestyle="--")
    plt.xticks(x, df_plot["variable"], rotation=30, ha="right")
    plt.ylabel("Odds Ratio (95% CI)")
    plt.title("Adjusted Odds Ratios — Logistic Regression")
    plt.tight_layout()
    save_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(save_path, dpi=160)
    plt.close()
    return save_path
