# Power BI Dashboard — Setup Guide
## HR Attrition Analysis Dashboard

---

## What This Dashboard Contains

The Power BI dashboard has **4 report pages**:

| Page | Content |
|------|---------|
| 1. Overview | KPI cards, attrition donut, department breakdown |
| 2. Workforce Profile | Age, tenure, gender, education distribution |
| 3. Risk Factors | Overtime, salary band, satisfaction scores |
| 4. Role Analysis | Attrition by job role, department drill-down |

---

## Setup Instructions

### Step 1: Load the Data
1. Open Power BI Desktop (free from Microsoft)
2. Click **Get Data → Text/CSV**
3. Navigate to: `data/WA_Fn-UseC_-HR-Employee-Attrition.csv`
4. Click **Load**

### Step 2: Create Calculated Columns (DAX)
Go to **Table View**, then add these columns:

```dax
-- Binary attrition flag
Attrition_Flag = IF([Attrition] = "Yes", 1, 0)

-- Income band
IncomeBand = 
  SWITCH(TRUE(),
    [MonthlyIncome] <= 2911,  "Low (Q1)",
    [MonthlyIncome] <= 4919,  "Mid-Low (Q1-Q2)",
    [MonthlyIncome] <= 8379,  "Mid-High (Q2-Q3)",
    "High (Q3+)"
  )

-- Tenure band
TenureBand = 
  SWITCH(TRUE(),
    [YearsAtCompany] <= 2,  "0–2 yrs",
    [YearsAtCompany] <= 5,  "3–5 yrs",
    [YearsAtCompany] <= 10, "6–10 yrs",
    [YearsAtCompany] <= 20, "11–20 yrs",
    "20+ yrs"
  )

-- Age band
AgeBand =
  SWITCH(TRUE(),
    [Age] <= 25, "18–25",
    [Age] <= 35, "26–35",
    [Age] <= 45, "36–45",
    "46+"
  )
```

### Step 3: Create Measures (DAX)
Go to **Modeling → New Measure**:

```dax
-- Core measures
Total Employees = COUNTROWS('HR-Employee-Attrition')

Attritions = SUM([Attrition_Flag])

Attrition Rate = 
  DIVIDE([Attritions], [Total Employees], 0)

Attrition Rate % = 
  FORMAT([Attrition Rate], "0.0%")

Avg Monthly Income = 
  AVERAGE([MonthlyIncome])

Avg Satisfaction = 
  AVERAGE([JobSatisfaction])
```

### Step 4: Build Report Pages

#### Page 1 — Overview
| Visual | Fields |
|--------|--------|
| Card | Total Employees |
| Card | Attrition Rate % |
| Card | Attritions |
| Donut Chart | Attrition (legend), Count of Employees (values) |
| Bar Chart | Department (axis), Attrition Rate (values) |
| Bar Chart | JobRole (axis), Attrition Rate (values) |

#### Page 2 — Workforce Profile
| Visual | Fields |
|--------|--------|
| Bar Chart | AgeBand (axis), Count of Employees |
| Bar Chart | TenureBand (axis), Attrition Rate |
| Clustered Bar | Gender + Attrition (legend), Count |
| Matrix | Department, JobRole, Attrition Rate |

#### Page 3 — Risk Factors
| Visual | Fields |
|--------|--------|
| Clustered Bar | OverTime (axis), Attrition Rate (values) |
| Box Plot / Bar | IncomeBand (axis), Attrition Rate |
| Bar Chart | JobSatisfaction (axis), Attrition Rate |
| Scatter Plot | MonthlyIncome (X), Attrition_Flag (Y), JobRole (legend) |

#### Page 4 — Role Analysis
| Visual | Fields |
|--------|--------|
| Funnel / Bar | JobRole sorted by Attrition Rate |
| Treemap | Department → JobRole, sized by Attritions |
| Table | JobRole, Total, Attritions, Attrition Rate, Avg Income |

---

## Formatting Tips

- **Theme:** Import the Microsoft "Innovation" or "Executive" theme
- **Primary color:** #E53E3E (red) for attrition visuals
- **Secondary:** #2563EB (blue) for retained employees
- **Title font:** Segoe UI Semibold, 14pt
- **KPI cards:** Use large number format, add trend arrows

---

## Slicers to Add
Add these slicers to every page for drill-down interactivity:
- Department
- JobRole
- Gender
- OverTime (Yes/No)
- AgeBand
- IncomeBand

---

## Publishing
1. File → Publish → Select your Power BI workspace
2. Share the dashboard link with HR stakeholders
3. Schedule data refresh if connected to live data

---

*Power BI Desktop download: https://powerbi.microsoft.com/desktop*
