# 🏢 HR Analytics & Attrition Insights System

> **End-to-end HR analytics project** — Python · Power BI · Statistical Analysis · Business Presentation

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python) ![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas) ![Seaborn](https://img.shields.io/badge/Seaborn-0.12-4C8CBF) ![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 Project Overview

Analysed the **IBM HR Analytics Employee Attrition dataset** (1,470 employees, 35 features) to identify the root causes of employee churn, validate findings with statistical tests, and deliver actionable HR policy recommendations.

**Resume Bullet:**  
*"Conducted HR attrition analysis on 1,470-employee dataset using Python and Power BI; identified overtime and low salary as top 2 churn predictors; delivered business case presentation with 3 actionable HR policy recommendations."*

---

## 🎯 Key Findings

| # | Finding | Attrition Impact |
|---|---------|-----------------|
| 1 | **Overtime workers** churn at 30.5% vs 10.4% for non-OT | **3x higher risk** |
| 2 | **Monthly Income < ₹30K** shows highest attrition | **Top salary band** |
| 3 | **Sales Representatives** have 39.8% attrition rate | **Highest by role** |
| 4 | **Low Job Satisfaction (Score 1)** drives 22.8% attrition | **Strong predictor** |
| 5 | **Single employees** attrite 25.6% vs 12.5% married | **2x higher** |

---

## 📁 Project Structure

```
hr-attrition-analysis/
│
├── data/
│   └── WA_Fn-UseC_-HR-Employee-Attrition.csv   # IBM dataset (download instructions below)
│
├── notebooks/
│   └── 01_HR_Attrition_Analysis.ipynb           # Full EDA + Statistical Analysis
│
├── scripts/
│   ├── 01_data_preprocessing.py                 # Data cleaning & feature engineering
│   ├── 02_eda_analysis.py                       # Exploratory Data Analysis
│   ├── 03_statistical_tests.py                  # Chi-square & correlation tests
│   └── 04_generate_visualizations.py            # All charts & plots
│
├── dashboard/
│   ├── HR_Attrition_Dashboard.pbix              # Power BI dashboard (instructions inside)
│   └── dashboard_mockup.html                    # Interactive HTML preview of dashboard
│
├── presentation/
│   └── HR_Business_Case.html                    # 5-slide business case presentation
│
├── outputs/
│   └── figures/                                 # All generated charts saved here
│
└── docs/
    └── statistical_findings.md                  # Detailed stats writeup
```

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/hr-attrition-analysis.git
cd hr-attrition-analysis
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Download the Dataset
Download from Kaggle: [IBM HR Analytics Dataset](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)  
Save as: `data/WA_Fn-UseC_-HR-Employee-Attrition.csv`

### 4. Run the Analysis
```bash
# Run all scripts in order
python scripts/01_data_preprocessing.py
python scripts/02_eda_analysis.py
python scripts/03_statistical_tests.py
python scripts/04_generate_visualizations.py

# OR open the full notebook
jupyter notebook notebooks/01_HR_Attrition_Analysis.ipynb
```

---

## 📊 Visualizations Generated

- Attrition rate by Department, Job Role, Gender
- Salary distribution — Attrition vs Retained
- Overtime impact heatmap
- Correlation matrix (numerical features)
- Chi-square significance chart
- Satisfaction score vs Attrition boxplots

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core analysis language |
| Pandas | Data wrangling |
| Seaborn / Matplotlib | Statistical visualizations |
| SciPy | Chi-square & correlation tests |
| Power BI | Executive dashboard |
| HTML/CSS | Presentation delivery |

---

## 📋 Statistical Tests Performed

1. **Chi-Square Test** — Categorical variables vs Attrition (p < 0.05 threshold)
2. **Point-Biserial Correlation** — Numerical features vs Attrition binary
3. **Cramér's V** — Effect size for significant categorical predictors

---

## 💡 HR Policy Recommendations

1. **Cap Overtime** — Introduce compensatory off / overtime pay policy for employees flagged as high-risk
2. **Salary Band Review** — Conduct market benchmarking for bottom 25% earners; target < ₹30K band
3. **Sales Role Retention Program** — Mentorship + commission restructuring for Sales Reps

---

## 📄 License

MIT License — free to use for learning and portfolio purposes.

---

*Dataset Source: IBM Watson Analytics — publicly available on Kaggle*
