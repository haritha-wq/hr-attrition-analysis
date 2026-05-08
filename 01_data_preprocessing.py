"""
Script 01: Data Preprocessing & Feature Engineering
HR Attrition Analysis — IBM Dataset
======================================
Run this first before any analysis scripts.
"""

import pandas as pd
import numpy as np
import os

# ─── PATHS ────────────────────────────────────────────────────────────────────
DATA_PATH = "data/WA_Fn-UseC_-HR-Employee-Attrition.csv"
OUTPUT_PATH = "data/hr_attrition_clean.csv"

# ─── LOAD ─────────────────────────────────────────────────────────────────────
def load_data(path: str) -> pd.DataFrame:
    """Load raw IBM HR dataset."""
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"\n❌  Dataset not found at '{path}'\n"
            "   Please download from Kaggle:\n"
            "   https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset\n"
            f"   and save it as: {path}"
        )
    df = pd.read_csv(path)
    print(f"✅  Loaded dataset: {df.shape[0]} rows × {df.shape[1]} columns")
    return df


# ─── CLEAN ────────────────────────────────────────────────────────────────────
def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and validate the dataset.
    - Drop constant columns (no variance)
    - Encode binary target variable
    - Check for missing values
    """
    # Drop constant columns (IBM dataset has 3: EmployeeCount, Over18, StandardHours)
    constant_cols = [c for c in df.columns if df[c].nunique() == 1]
    df = df.drop(columns=constant_cols)
    print(f"🗑️   Dropped {len(constant_cols)} constant columns: {constant_cols}")

    # Drop EmployeeNumber — just an ID, not predictive
    if "EmployeeNumber" in df.columns:
        df = df.drop(columns=["EmployeeNumber"])

    # Encode target: Attrition → 0 / 1
    df["Attrition_Binary"] = (df["Attrition"] == "Yes").astype(int)
    print(f"✅  Target encoded — Attrition rate: {df['Attrition_Binary'].mean():.1%}")

    # Missing values check
    missing = df.isnull().sum().sum()
    print(f"✅  Missing values: {missing} (IBM dataset is complete by design)")

    return df


# ─── FEATURE ENGINEERING ──────────────────────────────────────────────────────
def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add derived features useful for HR storytelling.
    """
    # Income band (quartile buckets for visual analysis)
    df["IncomeBand"] = pd.qcut(
        df["MonthlyIncome"],
        q=4,
        labels=["Low (<Q1)", "Mid-Low (Q1–Q2)", "Mid-High (Q2–Q3)", "High (>Q3)"]
    )

    # Tenure band
    bins   = [0, 2, 5, 10, 20, 100]
    labels = ["0–2 yrs", "3–5 yrs", "6–10 yrs", "11–20 yrs", "20+ yrs"]
    df["TenureBand"] = pd.cut(df["YearsAtCompany"], bins=bins, labels=labels, right=True)

    # Age band
    df["AgeBand"] = pd.cut(
        df["Age"],
        bins=[17, 25, 35, 45, 100],
        labels=["18–25", "26–35", "36–45", "46+"]
    )

    # Satisfaction composite (average of 4 satisfaction scores)
    sat_cols = ["JobSatisfaction", "EnvironmentSatisfaction",
                "RelationshipSatisfaction", "WorkLifeBalance"]
    df["OverallSatisfaction"] = df[sat_cols].mean(axis=1).round(2)

    print("✅  Engineered features: IncomeBand, TenureBand, AgeBand, OverallSatisfaction")
    return df


# ─── SUMMARY ──────────────────────────────────────────────────────────────────
def print_summary(df: pd.DataFrame) -> None:
    """Print a quick summary of cleaned dataset."""
    print("\n" + "="*55)
    print("  DATASET SUMMARY — After Preprocessing")
    print("="*55)
    print(f"  Shape            : {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"  Attrition Count  : Yes={df['Attrition'].value_counts()['Yes']}  No={df['Attrition'].value_counts()['No']}")
    print(f"  Attrition Rate   : {df['Attrition_Binary'].mean():.1%}")
    print(f"  Avg Monthly Income: ₹{df['MonthlyIncome'].mean():,.0f}")
    print(f"  Avg Age           : {df['Age'].mean():.1f} years")
    print(f"  Overtime (Yes %) : {(df['OverTime']=='Yes').mean():.1%}")
    print("="*55)


# ─── MAIN ─────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n🚀  Starting Data Preprocessing...\n")

    df = load_data(DATA_PATH)
    df = clean_data(df)
    df = engineer_features(df)
    print_summary(df)

    df.to_csv(OUTPUT_PATH, index=False)
    print(f"\n💾  Clean dataset saved to: {OUTPUT_PATH}\n")
    print("✅  Script 01 complete — Run 02_eda_analysis.py next\n")
