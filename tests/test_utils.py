\
import pandas as pd
from src.utils import generate_synthetic_patients, fit_logistic_or_ci, plot_roc_curve, plot_or_bars
from pathlib import Path

def test_generation_shape_ranges(tmp_path):
    df = generate_synthetic_patients(n=200, seed=123)
    assert df.shape == (200, 5)
    assert df["age"].between(20, 85).all()
    assert set(df["sex"].unique()).issubset({"M","F"})
    assert set(df["comorbidity"].unique()).issubset({0,1})
    assert set(df["exposed"].unique()).issubset({0,1})
    assert set(df["outcome"].unique()).issubset({0,1})

def test_fit_or_and_auc():
    df = generate_synthetic_patients(n=600, seed=7)
    res = fit_logistic_or_ci(df)
    # exposure should generally increase odds in this synthetic design
    or_row = res.odds_ratios[res.odds_ratios["variable"]=="exposed"].iloc[0]
    assert or_row["OR"] > 1.0
    assert 0.5 < res.roc_auc <= 1.0

def test_plots_saved(tmp_path):
    df = generate_synthetic_patients(n=300, seed=9)
    roc_path = tmp_path / "roc.png"
    out = fit_logistic_or_ci(df)
    bar_path = tmp_path / "or_bars.png"
    assert plot_roc_curve(df, roc_path).exists()
    assert plot_or_bars(out.odds_ratios, bar_path).exists()
