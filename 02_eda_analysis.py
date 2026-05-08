"""
Script 02: Exploratory Data Analysis (EDA)
HR Attrition Analysis — IBM Dataset
======================================
Generates all EDA charts. Run after 01_data_preprocessing.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import os

# ─── CONFIG ───────────────────────────────────────────────────────────────────
DATA_PATH   = "data/hr_attrition_clean.csv"
OUTPUT_DIR  = "outputs/figures"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Colour palette
PALETTE   = {"No": "#2563EB", "Yes": "#EF4444"}
ATTRITION_COLORS = ["#2563EB", "#EF4444"]

sns.set_theme(style="whitegrid", font_scale=1.1)
plt.rcParams["figure.dpi"] = 130
plt.rcParams["savefig.bbox"] = "tight"


# ─── LOAD ─────────────────────────────────────────────────────────────────────
def load() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    print(f"✅  Loaded clean dataset: {df.shape}")
    return df


# ─── CHART 1: Overall Attrition Donut ─────────────────────────────────────────
def plot_overall_attrition(df: pd.DataFrame) -> None:
    counts = df["Attrition"].value_counts()
    fig, ax = plt.subplots(figsize=(6, 6))
    wedges, texts, autotexts = ax.pie(
        counts,
        labels=counts.index,
        autopct="%1.1f%%",
        colors=["#2563EB", "#EF4444"],
        startangle=90,
        wedgeprops=dict(width=0.55, edgecolor="white", linewidth=3),
        textprops={"fontsize": 13}
    )
    for at in autotexts:
        at.set_fontsize(14)
        at.set_fontweight("bold")
        at.set_color("white")
    ax.set_title("Overall Employee Attrition", fontsize=16, fontweight="bold", pad=20)
    plt.savefig(f"{OUTPUT_DIR}/01_overall_attrition.png")
    plt.close()
    print("  📊 Chart 1: Overall attrition donut saved")


# ─── CHART 2: Attrition by Department ─────────────────────────────────────────
def plot_by_department(df: pd.DataFrame) -> None:
    dept_att = (df.groupby("Department")["Attrition_Binary"]
                  .agg(["mean", "sum", "count"])
                  .reset_index()
                  .rename(columns={"mean": "AttritionRate", "sum": "AttritionCount", "count": "Total"}))
    dept_att["AttritionRate"] = dept_att["AttritionRate"] * 100

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.barh(dept_att["Department"], dept_att["AttritionRate"],
                   color="#EF4444", edgecolor="white", linewidth=1.5)
    for bar, val, n in zip(bars, dept_att["AttritionRate"], dept_att["AttritionCount"]):
        ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
                f"{val:.1f}%  ({n} employees)", va="center", fontsize=11)
    ax.set_xlabel("Attrition Rate (%)", fontsize=12)
    ax.set_title("Attrition Rate by Department", fontsize=15, fontweight="bold")
    ax.set_xlim(0, 35)
    ax.axvline(df["Attrition_Binary"].mean()*100, color="#6B7280", linestyle="--", linewidth=1.5, label="Overall avg")
    ax.legend(fontsize=10)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/02_attrition_by_department.png")
    plt.close()
    print("  📊 Chart 2: Attrition by department saved")


# ─── CHART 3: Attrition by Job Role ───────────────────────────────────────────
def plot_by_jobrole(df: pd.DataFrame) -> None:
    role_att = (df.groupby("JobRole")["Attrition_Binary"]
                  .mean()
                  .mul(100)
                  .sort_values(ascending=True)
                  .reset_index())
    role_att.columns = ["JobRole", "AttritionRate"]

    colors = ["#EF4444" if x > 20 else "#2563EB" for x in role_att["AttritionRate"]]
    fig, ax = plt.subplots(figsize=(9, 6))
    bars = ax.barh(role_att["JobRole"], role_att["AttritionRate"], color=colors)
    for bar, val in zip(bars, role_att["AttritionRate"]):
        ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
                f"{val:.1f}%", va="center", fontsize=11)
    ax.set_xlabel("Attrition Rate (%)", fontsize=12)
    ax.set_title("Attrition Rate by Job Role", fontsize=15, fontweight="bold")
    ax.set_xlim(0, 55)
    high_patch = mpatches.Patch(color="#EF4444", label="High risk (>20%)")
    low_patch  = mpatches.Patch(color="#2563EB", label="Lower risk (≤20%)")
    ax.legend(handles=[high_patch, low_patch], fontsize=10)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/03_attrition_by_jobrole.png")
    plt.close()
    print("  📊 Chart 3: Attrition by job role saved")


# ─── CHART 4: Overtime Impact ─────────────────────────────────────────────────
def plot_overtime_impact(df: pd.DataFrame) -> None:
    ot = df.groupby("OverTime")["Attrition_Binary"].mean().mul(100).reset_index()
    ot.columns = ["OverTime", "AttritionRate"]

    fig, ax = plt.subplots(figsize=(6, 5))
    colors = ["#2563EB", "#EF4444"]
    bars = ax.bar(ot["OverTime"], ot["AttritionRate"], color=colors, width=0.4,
                  edgecolor="white", linewidth=2)
    for bar, val in zip(bars, ot["AttritionRate"]):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f"{val:.1f}%", ha="center", fontweight="bold", fontsize=14)
    ax.set_xlabel("Overtime", fontsize=12)
    ax.set_ylabel("Attrition Rate (%)", fontsize=12)
    ax.set_title("Overtime vs Attrition Rate", fontsize=15, fontweight="bold")
    ax.set_ylim(0, 40)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/04_overtime_impact.png")
    plt.close()
    print("  📊 Chart 4: Overtime impact saved")


# ─── CHART 5: Monthly Income Distribution ─────────────────────────────────────
def plot_income_distribution(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(9, 5))
    for label, color in PALETTE.items():
        subset = df[df["Attrition"] == label]["MonthlyIncome"]
        ax.hist(subset, bins=30, alpha=0.65, color=color, label=f"Attrition: {label}",
                edgecolor="white")
    ax.set_xlabel("Monthly Income (₹)", fontsize=12)
    ax.set_ylabel("Number of Employees", fontsize=12)
    ax.set_title("Monthly Income Distribution — Attrition vs Retained", fontsize=14, fontweight="bold")
    ax.legend(fontsize=11)
    # Mark median lines
    for label, color in PALETTE.items():
        med = df[df["Attrition"] == label]["MonthlyIncome"].median()
        ax.axvline(med, color=color, linestyle="--", linewidth=2)
        ax.text(med + 200, ax.get_ylim()[1]*0.9, f"Median\n₹{med:,.0f}", color=color, fontsize=9)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/05_income_distribution.png")
    plt.close()
    print("  📊 Chart 5: Income distribution saved")


# ─── CHART 6: Satisfaction Scores Boxplot ─────────────────────────────────────
def plot_satisfaction_boxplots(df: pd.DataFrame) -> None:
    sat_cols = ["JobSatisfaction", "EnvironmentSatisfaction",
                "RelationshipSatisfaction", "WorkLifeBalance"]
    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    axes = axes.flatten()
    for i, col in enumerate(sat_cols):
        sns.boxplot(data=df, x="Attrition", y=col, ax=axes[i],
                    palette=PALETTE, linewidth=1.5)
        axes[i].set_title(col.replace("Satisfaction", " Satisfaction"), fontsize=12, fontweight="bold")
        axes[i].set_xlabel("")
    fig.suptitle("Satisfaction Scores vs Attrition", fontsize=15, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/06_satisfaction_boxplots.png")
    plt.close()
    print("  📊 Chart 6: Satisfaction boxplots saved")


# ─── CHART 7: Attrition by Gender & Marital Status ────────────────────────────
def plot_demographics(df: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Gender
    gender_att = df.groupby("Gender")["Attrition_Binary"].mean().mul(100).reset_index()
    sns.barplot(data=gender_att, x="Gender", y="Attrition_Binary",
                palette=["#2563EB", "#7C3AED"], ax=axes[0])
    axes[0].set_title("Attrition by Gender", fontsize=13, fontweight="bold")
    axes[0].set_ylabel("Attrition Rate (%)")
    for p in axes[0].patches:
        axes[0].annotate(f"{p.get_height():.1f}%",
                         (p.get_x() + p.get_width()/2, p.get_height() + 0.3),
                         ha="center", fontsize=12, fontweight="bold")

    # Marital Status
    ms_att = df.groupby("MaritalStatus")["Attrition_Binary"].mean().mul(100).reset_index()
    sns.barplot(data=ms_att, x="MaritalStatus", y="Attrition_Binary",
                palette=["#EF4444", "#F59E0B", "#10B981"], ax=axes[1])
    axes[1].set_title("Attrition by Marital Status", fontsize=13, fontweight="bold")
    axes[1].set_ylabel("Attrition Rate (%)")
    for p in axes[1].patches:
        axes[1].annotate(f"{p.get_height():.1f}%",
                         (p.get_x() + p.get_width()/2, p.get_height() + 0.3),
                         ha="center", fontsize=12, fontweight="bold")

    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/07_demographics.png")
    plt.close()
    print("  📊 Chart 7: Demographics saved")


# ─── CHART 8: Tenure / Years at Company ───────────────────────────────────────
def plot_tenure(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(9, 5))
    tenure_att = df.groupby("TenureBand")["Attrition_Binary"].mean().mul(100).reset_index()
    sns.barplot(data=tenure_att, x="TenureBand", y="Attrition_Binary",
                color="#EF4444", ax=ax)
    ax.set_title("Attrition Rate by Tenure Band", fontsize=14, fontweight="bold")
    ax.set_xlabel("Years at Company", fontsize=12)
    ax.set_ylabel("Attrition Rate (%)", fontsize=12)
    for p in ax.patches:
        ax.annotate(f"{p.get_height():.1f}%",
                    (p.get_x() + p.get_width()/2, p.get_height() + 0.3),
                    ha="center", fontsize=11, fontweight="bold")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/08_tenure_attrition.png")
    plt.close()
    print("  📊 Chart 8: Tenure attrition saved")


# ─── MAIN ─────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n🚀  Starting EDA Analysis...\n")
    df = load()

    print("\n📊  Generating charts...\n")
    plot_overall_attrition(df)
    plot_by_department(df)
    plot_by_jobrole(df)
    plot_overtime_impact(df)
    plot_income_distribution(df)
    plot_satisfaction_boxplots(df)
    plot_demographics(df)
    plot_tenure(df)

    print(f"\n✅  All EDA charts saved to: {OUTPUT_DIR}/")
    print("✅  Script 02 complete — Run 03_statistical_tests.py next\n")
