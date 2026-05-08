"""
Script 03: Statistical Tests — Chi-Square & Correlation
HR Attrition Analysis — IBM Dataset
======================================
Validates findings with statistical rigour.
Run after 02_eda_analysis.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.stats import chi2_contingency, pointbiserialr
import os

# ─── CONFIG ───────────────────────────────────────────────────────────────────
DATA_PATH  = "data/hr_attrition_clean.csv"
OUTPUT_DIR = "outputs/figures"
STATS_DIR  = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

sns.set_theme(style="whitegrid", font_scale=1.1)
plt.rcParams["figure.dpi"] = 130


# ─── LOAD ─────────────────────────────────────────────────────────────────────
def load() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    print(f"✅  Loaded: {df.shape}")
    return df


# ─── CHI-SQUARE TESTS ─────────────────────────────────────────────────────────
def run_chi_square_tests(df: pd.DataFrame) -> pd.DataFrame:
    """
    Run chi-square test for independence between each categorical
    variable and Attrition (Yes/No).

    Returns a DataFrame sorted by p-value.
    """
    cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
    cat_cols = [c for c in cat_cols if c != "Attrition"]

    results = []
    for col in cat_cols:
        ct = pd.crosstab(df[col], df["Attrition"])
        chi2, p, dof, _ = chi2_contingency(ct)

        # Cramér's V — effect size
        n = ct.values.sum()
        r, k = ct.shape
        cramers_v = np.sqrt(chi2 / (n * (min(r, k) - 1)))

        results.append({
            "Feature"    : col,
            "Chi2"       : round(chi2, 3),
            "p_value"    : round(p, 6),
            "Degrees_of_Freedom": dof,
            "CramersV"   : round(cramers_v, 4),
            "Significant": "✅ Yes" if p < 0.05 else "❌ No"
        })

    results_df = pd.DataFrame(results).sort_values("p_value")
    print("\n" + "="*60)
    print("  CHI-SQUARE TEST RESULTS (Categorical vs Attrition)")
    print("="*60)
    print(results_df.to_string(index=False))
    return results_df


# ─── POINT-BISERIAL CORRELATION ───────────────────────────────────────────────
def run_correlation_tests(df: pd.DataFrame) -> pd.DataFrame:
    """
    Point-biserial correlation between numerical features and binary Attrition.
    """
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    exclude  = ["Attrition_Binary"]
    num_cols = [c for c in num_cols if c not in exclude]

    results = []
    for col in num_cols:
        corr, p = pointbiserialr(df["Attrition_Binary"], df[col])
        results.append({
            "Feature"    : col,
            "Correlation": round(corr, 4),
            "p_value"    : round(p, 6),
            "Direction"  : "↑ Higher = More Attrition" if corr > 0 else "↓ Lower = More Attrition",
            "Significant": "✅ Yes" if p < 0.05 else "❌ No"
        })

    results_df = pd.DataFrame(results)
    results_df["AbsCorr"] = results_df["Correlation"].abs()
    results_df = results_df.sort_values("AbsCorr", ascending=False).drop("AbsCorr", axis=1)

    print("\n" + "="*60)
    print("  POINT-BISERIAL CORRELATION (Numerical vs Attrition)")
    print("="*60)
    print(results_df.to_string(index=False))
    return results_df


# ─── CHART: Chi-Square Significance Plot ──────────────────────────────────────
def plot_chi_square_results(results_df: pd.DataFrame) -> None:
    sig = results_df[results_df["Significant"] == "✅ Yes"].copy()
    sig = sig.sort_values("CramersV", ascending=True)

    fig, ax = plt.subplots(figsize=(9, 6))
    colors = ["#EF4444" if v > 0.2 else "#F59E0B" if v > 0.1 else "#2563EB"
              for v in sig["CramersV"]]
    bars = ax.barh(sig["Feature"], sig["CramersV"], color=colors)
    for bar, val in zip(bars, sig["CramersV"]):
        ax.text(bar.get_width() + 0.003, bar.get_y() + bar.get_height()/2,
                f"{val:.3f}", va="center", fontsize=10)
    ax.axvline(0.1, color="gray", linestyle="--", linewidth=1, label="Small effect (0.1)")
    ax.axvline(0.2, color="orange", linestyle="--", linewidth=1, label="Medium effect (0.2)")
    ax.set_xlabel("Cramér's V (Effect Size)", fontsize=12)
    ax.set_title("Significant Categorical Predictors of Attrition\n(Chi-Square, p < 0.05)",
                 fontsize=14, fontweight="bold")
    ax.legend(fontsize=9)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/09_chi_square_effect_sizes.png")
    plt.close()
    print("  📊 Chart 9: Chi-square effect sizes saved")


# ─── CHART: Correlation Heatmap ───────────────────────────────────────────────
def plot_correlation_heatmap(df: pd.DataFrame) -> None:
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    # Keep only features with meaningful variance
    num_cols = [c for c in num_cols if df[c].std() > 0]
    corr_matrix = df[num_cols].corr()

    fig, ax = plt.subplots(figsize=(14, 11))
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
    sns.heatmap(corr_matrix, mask=mask, annot=True, fmt=".2f",
                cmap="RdBu_r", center=0, linewidths=0.5,
                vmin=-1, vmax=1, ax=ax, annot_kws={"size": 8})
    ax.set_title("Correlation Matrix — Numerical Features", fontsize=15, fontweight="bold")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/10_correlation_heatmap.png")
    plt.close()
    print("  📊 Chart 10: Correlation heatmap saved")


# ─── CHART: Top Numerical Correlations with Attrition ────────────────────────
def plot_top_correlations(corr_df: pd.DataFrame) -> None:
    top = corr_df[corr_df["Significant"] == "✅ Yes"].head(15).copy()
    top = top.sort_values("Correlation")

    colors = ["#EF4444" if c > 0 else "#2563EB" for c in top["Correlation"]]
    fig, ax = plt.subplots(figsize=(9, 6))
    bars = ax.barh(top["Feature"], top["Correlation"], color=colors)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_xlabel("Point-Biserial Correlation with Attrition", fontsize=12)
    ax.set_title("Numerical Feature Correlation with Attrition\n(Significant only, p < 0.05)",
                 fontsize=14, fontweight="bold")
    pos_patch = plt.matplotlib.patches.Patch(color="#EF4444", label="Positive (↑ = more attrition)")
    neg_patch = plt.matplotlib.patches.Patch(color="#2563EB", label="Negative (↓ = more attrition)")
    ax.legend(handles=[pos_patch, neg_patch], fontsize=10)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/11_top_numerical_correlations.png")
    plt.close()
    print("  📊 Chart 11: Top numerical correlations saved")


# ─── SAVE STATS REPORT ────────────────────────────────────────────────────────
def save_stats_report(chi_df: pd.DataFrame, corr_df: pd.DataFrame) -> None:
    with open(f"{STATS_DIR}/statistical_findings.txt", "w") as f:
        f.write("="*65 + "\n")
        f.write("  HR ATTRITION ANALYSIS — STATISTICAL FINDINGS REPORT\n")
        f.write("="*65 + "\n\n")
        f.write("CHI-SQUARE TEST RESULTS (Categorical Variables)\n")
        f.write("-"*65 + "\n")
        f.write(chi_df.to_string(index=False))
        f.write("\n\n")
        f.write("POINT-BISERIAL CORRELATION (Numerical Variables)\n")
        f.write("-"*65 + "\n")
        f.write(corr_df.to_string(index=False))
        f.write("\n\n")
        f.write("INTERPRETATION GUIDE\n")
        f.write("-"*65 + "\n")
        f.write("Cramér's V: 0.0–0.1 = Negligible, 0.1–0.2 = Small,\n")
        f.write("            0.2–0.3 = Medium, 0.3+ = Large effect\n")
        f.write("Correlation: Positive = higher value → more attrition\n")
        f.write("             Negative = lower value → more attrition\n")
    print(f"\n💾  Statistical report saved to: {STATS_DIR}/statistical_findings.txt")


# ─── MAIN ─────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n🚀  Running Statistical Tests...\n")
    df = load()

    chi_df  = run_chi_square_tests(df)
    corr_df = run_correlation_tests(df)

    print("\n📊  Generating statistical charts...\n")
    plot_chi_square_results(chi_df)
    plot_correlation_heatmap(df)
    plot_top_correlations(corr_df)
    save_stats_report(chi_df, corr_df)

    print("\n✅  Script 03 complete — Run 04_generate_visualizations.py next\n")
