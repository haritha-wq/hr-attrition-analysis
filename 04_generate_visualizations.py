"""
Script 04: Generate Summary Dashboard Visualization
HR Attrition Analysis — IBM Dataset
======================================
Creates a publication-ready summary figure.
Run after 03_statistical_tests.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyBboxPatch
import seaborn as sns
import os

# ─── CONFIG ───────────────────────────────────────────────────────────────────
DATA_PATH  = "data/hr_attrition_clean.csv"
OUTPUT_DIR = "outputs/figures"
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams["figure.dpi"] = 120
plt.rcParams["font.family"] = "DejaVu Sans"


# ─── LOAD ─────────────────────────────────────────────────────────────────────
df = pd.read_csv(DATA_PATH)
print(f"✅  Loaded: {df.shape}")


# ─── SUMMARY DASHBOARD ────────────────────────────────────────────────────────
def create_summary_dashboard():
    """Create a 2×3 summary figure with key insights."""
    fig = plt.figure(figsize=(18, 12))
    fig.patch.set_facecolor("#F8FAFC")
    gs  = gridspec.GridSpec(2, 3, figure=fig, hspace=0.45, wspace=0.35)

    # ── Panel 1: Attrition by Job Role (horizontal bar) ──────────────────────
    ax1 = fig.add_subplot(gs[0, 0])
    role_att = (df.groupby("JobRole")["Attrition_Binary"]
                  .mean().mul(100).sort_values().reset_index())
    colors = ["#EF4444" if x > 20 else "#93C5FD" for x in role_att["Attrition_Binary"]]
    ax1.barh(role_att["JobRole"], role_att["Attrition_Binary"], color=colors)
    ax1.set_title("Attrition by Job Role", fontweight="bold", fontsize=11)
    ax1.set_xlabel("Attrition Rate (%)")
    ax1.tick_params(axis="y", labelsize=8)

    # ── Panel 2: Overtime Impact ──────────────────────────────────────────────
    ax2 = fig.add_subplot(gs[0, 1])
    ot  = df.groupby("OverTime")["Attrition_Binary"].mean().mul(100)
    ax2.bar(["No OT", "Overtime"], ot.values, color=["#3B82F6", "#EF4444"],
            width=0.5, edgecolor="white", linewidth=2)
    for i, v in enumerate(ot.values):
        ax2.text(i, v + 0.5, f"{v:.1f}%", ha="center", fontweight="bold", fontsize=14)
    ax2.set_title("Overtime vs Attrition", fontweight="bold", fontsize=11)
    ax2.set_ylabel("Attrition Rate (%)")
    ax2.set_ylim(0, 40)

    # ── Panel 3: Salary Boxplot ───────────────────────────────────────────────
    ax3 = fig.add_subplot(gs[0, 2])
    df_plot = df[["Attrition", "MonthlyIncome"]]
    ax3.boxplot(
        [df_plot[df_plot["Attrition"]=="No"]["MonthlyIncome"],
         df_plot[df_plot["Attrition"]=="Yes"]["MonthlyIncome"]],
        labels=["Retained", "Attrited"],
        patch_artist=True,
        boxprops=dict(facecolor="#93C5FD"),
        medianprops=dict(color="#1D4ED8", linewidth=2)
    )
    ax3.patches[1].set_facecolor("#FCA5A5")
    ax3.set_title("Monthly Income vs Attrition", fontweight="bold", fontsize=11)
    ax3.set_ylabel("Monthly Income (₹)")

    # ── Panel 4: Attrition by Department ─────────────────────────────────────
    ax4 = fig.add_subplot(gs[1, 0])
    dept_att = df.groupby("Department")["Attrition_Binary"].mean().mul(100).reset_index()
    colors4 = ["#3B82F6", "#EF4444", "#10B981"]
    ax4.bar(dept_att["Department"], dept_att["Attrition_Binary"],
            color=colors4, width=0.5)
    for i, v in enumerate(dept_att["Attrition_Binary"]):
        ax4.text(i, v + 0.3, f"{v:.1f}%", ha="center", fontsize=11, fontweight="bold")
    ax4.set_title("Attrition by Department", fontweight="bold", fontsize=11)
    ax4.set_ylabel("Attrition Rate (%)")
    ax4.tick_params(axis="x", labelsize=9)

    # ── Panel 5: Job Satisfaction ─────────────────────────────────────────────
    ax5 = fig.add_subplot(gs[1, 1])
    sat_att = df.groupby("JobSatisfaction")["Attrition_Binary"].mean().mul(100)
    ax5.bar(sat_att.index.astype(str), sat_att.values,
            color=["#EF4444", "#F97316", "#3B82F6", "#10B981"])
    for i, v in enumerate(sat_att.values):
        ax5.text(i, v + 0.3, f"{v:.1f}%", ha="center", fontsize=11, fontweight="bold")
    ax5.set_title("Job Satisfaction vs Attrition", fontweight="bold", fontsize=11)
    ax5.set_xlabel("Satisfaction Score (1=Low, 4=High)")
    ax5.set_ylabel("Attrition Rate (%)")

    # ── Panel 6: Top Risk Factors (KPI cards) ────────────────────────────────
    ax6 = fig.add_subplot(gs[1, 2])
    ax6.axis("off")
    kpis = [
        ("Overall Attrition",   f"{df['Attrition_Binary'].mean():.1%}",  "#EF4444"),
        ("Overtime Risk",       "3x Higher",  "#F97316"),
        ("Sales Rep Rate",      "39.8%",   "#7C3AED"),
        ("Low Income (<Q1)",    "~28%",    "#EF4444"),
        ("Low Satisfaction",    "22.8%",   "#F59E0B"),
    ]
    for i, (label, value, color) in enumerate(kpis):
        y = 0.95 - i * 0.19
        ax6.text(0.05, y, label, transform=ax6.transAxes,
                 fontsize=10, color="#374151", va="top")
        ax6.text(0.65, y, value, transform=ax6.transAxes,
                 fontsize=14, fontweight="bold", color=color, va="top")
        ax6.axhline(y=y - 0.03, xmin=0.05, xmax=0.95,
                    color="#E5E7EB", linewidth=0.8,
                    transform=ax6.transAxes)
    ax6.set_title("Key Risk Metrics", fontweight="bold", fontsize=11)

    # ── Title ─────────────────────────────────────────────────────────────────
    fig.suptitle(
        "HR Attrition Analysis Dashboard  |  IBM Dataset  |  n = 1,470 Employees",
        fontsize=15, fontweight="bold", y=1.01, color="#111827"
    )

    plt.savefig(f"{OUTPUT_DIR}/00_summary_dashboard.png",
                bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close()
    print("  📊 Summary dashboard saved")


# ─── MAIN ─────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n🚀  Generating Summary Dashboard...\n")
    create_summary_dashboard()
    print(f"\n✅  All outputs saved to: {OUTPUT_DIR}/")
    print("✅  Script 04 complete!\n")
    print("🎉  Analysis pipeline complete. Check outputs/ folder for all figures.\n")
