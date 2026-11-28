# Learner Demographics and Course Enrollment Behavior Analysis on EduPro

## Overview
This repository contains the complete analytical codebase, academic research paper, live interactive Streamlit application, and executive policy summary for the **Learner Demographics and Course Enrollment Behavior Analysis on the EduPro Platform**. 

Developed under the collaborative framework of **Unified Mentor** and the **City of Toronto Government Parks, Forestry and Recreation** educational initiative, this project delivers descriptive learner intelligence to replace intuition-driven assumptions with verified empirical metrics.

---

## Deliverables Summary

1. **Full Academic Research Paper (DOCX):**  
   `reports/Research_Paper_EduPro.docx`  
   Formatted strictly in accordance with the official IEEE / ProComm template (`Full-Paper-template.docx`). Includes Abstract, Index Terms, Sections I through VIII, 6 embedded high-resolution figures, 5 empirical tables, equations, and 12 IEEE-style references.

2. **Executive Summary for Government Stakeholders (DOCX and Markdown):**  
   `reports/Executive_Summary_Government_Stakeholders.docx`  
   `reports/Executive_Summary_Government_Stakeholders.md`  
   A high-level governance briefing memo tailored for municipal leadership (City of Toronto Government Parks, Forestry and Recreation, Ministry of Colleges and Universities, and Municipal Workforce Councils).

3. **Interactive Streamlit Web Application (Live Analytics):**  
   `app.py` (and mirror `dashboard.py`)  
   A production-grade dashboard featuring executive KPI scorecards, age distribution charts, gender parity analyses, category popularity metrics, cross-tabulation heatmaps, behavioral cohort distributions, Lorenz curve concentration models, and a municipal policy sandbox.

4. **Exploratory Data Analysis Script:**  
   `src/eda_analysis.py`  
   Automated end-to-end data integration, referential integrity verification, descriptive statistics computation, Chi-Square hypothesis testing, and 300 DPI figure generation.

5. **2-3 Minute Presentation Script:**  
   `PRESENTATION_SCRIPT.md`  
   Timed walkthrough script with precise screen actions and narration for video submission and defense.

---

## High-Dimensional Dataset Architecture

The underlying relational schema comprises four entities from the EduPro management system:

* **Users Sheet (3,000 records):** `UserID`, `UserName`, `Age`, `Gender`, `Email`
* **Courses Sheet (60 records):** `CourseID`, `CourseName`, `CourseCategory`, `CourseType` (Free vs Paid), `CourseLevel` (Beginner, Intermediate, Advanced), `CoursePrice`, `CourseDuration`, `CourseRating`
* **Transactions Sheet (10,000 records):** `TransactionID`, `UserID`, `CourseID`, `TransactionDate`, `Amount`, `PaymentMethod`, `TeacherID`
* **Teachers Sheet (60 records):** `TeacherID`, `TeacherName`, `Age`, `Gender`, `Expertise`, `YearsOfExperience`, `TeacherRating`

### Key Performance Indicators (KPIs)

* **Total Enrollments:** 10,000 course transactions across 3,000 distinct registered learners.
* **Enrollment Density:** 3.333 average courses completed per learner.
* **Gender Participation Ratio:** 1.032 : 1.000 (5,078 female enrollments vs 4,922 male enrollments, demonstrating balanced inclusivity).
* **Demographic Reach:**
  * Secondary school youth (<18 years): 1,469 enrollments (14.69%)
  * Collegiate youth (18 to 25 years): 3,732 enrollments (37.32%)
  * Working professionals (26 to 35 years): 4,799 enrollments (47.99%)
  * Mature adults (36+ years): 0 enrollments (critical public policy finding)
* **Category Popularity Index (CPI):** Data Science leads platform demand with 916 enrollments (9.16%), followed by Finance (864, 8.64%) and Web Development (844, 8.44%), with all 12 categories capturing between 806 and 916 enrollments.
* **Tuition Sensitivity:** 64.03% free course adoption (6,403 enrollments) versus 35.97% paid enrollments (3,597 enrollments).
* **Behavioral Inequality:** Top 20% of learners account for 66.52% of all enrollments; 54.0% of learners take exactly 1 course, while 15.1% complete 10 to 16 courses.

---

## Directory Structure

```
Project3/
├── app.py                                            # Primary Streamlit web application
├── dashboard.py                                      # Streamlit application mirror
├── PRESENTATION_SCRIPT.md                            # 2-3 minute timed presentation script
├── README.md                                         # Project documentation
├── requirements.txt                                  # Environment dependencies
├── UM_education.docx                                 # Original project requirement specification
├── data/
│   ├── EduPro Online Platform.xlsx                   # Relational master workbook (Users, Courses, Transactions)
│   └── EduPro Dataset.csv                            # Merged 40-feature transaction dataset
├── reports/
│   ├── Research_Paper_EduPro.docx                    # Full IEEE/ProComm academic paper
│   ├── Executive_Summary_Government_Stakeholders.docx# Formal policy memo (DOCX)
│   ├── Executive_Summary_Government_Stakeholders.md  # Formal policy memo (Markdown)
│   ├── figures/                                      # Publication-ready figures (300 DPI)
│   │   ├── fig1_age_distribution.png
│   │   ├── fig2_gender_breakdown.png
│   │   ├── fig3_category_popularity.png
│   │   ├── fig4_level_by_age.png
│   │   ├── fig5_demographic_heatmap.png
│   │   └── fig6_lorenz_concentration.png
│   └── tables/                                       # Statistical tables (CSV)
│       ├── table1_kpi_summary.csv
│       ├── table2_demographic_summary.csv
│       ├── table3_category_popularity.csv
│       ├── table4_behavioral_cohorts.csv
│       └── table5_chi_square_tests.csv
└── src/
    ├── eda_analysis.py                               # Comprehensive EDA and figure generator
    ├── build_full_research_paper.py                  # Script to compile Research_Paper_EduPro.docx
    └── build_executive_summary.py                    # Script to compile executive summaries
```

---

## Setup and Execution Guide

### 1. Environment Setup
Activate your Python environment and install the required dependencies:
```powershell
pip install -r requirements.txt
```

### 2. Run Exploratory Data Analysis & Re-generate Figures
To re-run the full statistical pipeline, compute chi-square tests, and generate publication figures:
```powershell
python src/eda_analysis.py
```

### 3. Launch the Interactive Dashboard
To launch the live Streamlit analytics web application:
```powershell
streamlit run app.py
```
The application will open automatically in your browser at `http://localhost:8501`.

### 4. Build Document Deliverables
To rebuild the Word research paper or the executive briefing documents:
```powershell
python src/build_full_research_paper.py
python src/build_executive_summary.py
```

---

## Statistical Methodology
All cross-demographic associations were evaluated using two-way contingency tables and Pearson Chi-Square tests of independence:
* **Age Group vs Course Category:** Chi-Square = 18.01, Degrees of Freedom = 22, p = 0.705 (Not Significant)
* **Age Group vs Course Level:** Chi-Square = 3.13, Degrees of Freedom = 4, p = 0.536 (Not Significant)
* **Gender vs Course Category:** Chi-Square = 8.77, Degrees of Freedom = 11, p = 0.643 (Not Significant)
* **Gender vs Course Level:** Chi-Square = 0.20, Degrees of Freedom = 2, p = 0.906 (Not Significant)

These empirical findings demonstrate that course selection on the EduPro platform is universally accessible and does not suffer from demographic or gender-based segregation.
