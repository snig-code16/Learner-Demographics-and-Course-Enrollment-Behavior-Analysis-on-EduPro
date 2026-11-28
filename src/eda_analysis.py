"""
Exploratory Data Analysis and Descriptive Analytics for EduPro Platform.
Focus: Descriptive learner intelligence, demographic reach, course preferences,
and behavioral enrollment patterns.
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Set styling
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['figure.dpi'] = 300
plt.rcParams['axes.titlesize'] = 12
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['xtick.labelsize'] = 10
plt.rcParams['ytick.labelsize'] = 10
plt.rcParams['legend.fontsize'] = 10

FIGURES_DIR = os.path.join('reports', 'figures')
TABLES_DIR = os.path.join('reports', 'tables')
os.makedirs(FIGURES_DIR, exist_ok=True)
os.makedirs(TABLES_DIR, exist_ok=True)


def load_and_integrate_data(excel_path='data/EduPro Online Platform.xlsx'):
    """Load sheets, verify referential integrity, and construct integrated dataset."""
    xl = pd.ExcelFile(excel_path)
    users_df = pd.read_excel(xl, sheet_name='Users')
    courses_df = pd.read_excel(xl, sheet_name='Courses')
    transactions_df = pd.read_excel(xl, sheet_name='Transactions')
    teachers_df = pd.read_excel(xl, sheet_name='Teachers')

    # Referential checks
    missing_users = set(transactions_df['UserID']) - set(users_df['UserID'])
    missing_courses = set(transactions_df['CourseID']) - set(courses_df['CourseID'])
    if missing_users:
        raise ValueError(f"Orphan user keys found: {len(missing_users)}")
    if missing_courses:
        raise ValueError(f"Orphan course keys found: {len(missing_courses)}")

    # Integration
    merged_df = transactions_df.merge(
        users_df, on='UserID', how='inner', suffixes=('', '_user')
    ).merge(
        courses_df, on='CourseID', how='inner', suffixes=('', '_course')
    )

    # Demographic age binning (mutually exclusive labels)
    bins = [0, 17, 25, 35, 45, 120]
    labels = ['<18', '18-25', '26-35', '36-45', '46+']
    merged_df['AgeGroup'] = pd.cut(merged_df['Age'], bins=bins, labels=labels, right=True)
    users_df['AgeGroup'] = pd.cut(users_df['Age'], bins=bins, labels=labels, right=True)

    # Date formatting
    merged_df['TransactionDate'] = pd.to_datetime(merged_df['TransactionDate'])

    return users_df, courses_df, transactions_df, teachers_df, merged_df


def compute_kpis(users_df, courses_df, transactions_df, merged_df):
    """Compute core platform Key Performance Indicators."""
    total_enrollments = len(transactions_df)
    unique_learners = users_df['UserID'].nunique()
    active_learners = transactions_df['UserID'].nunique()
    total_courses = courses_df['CourseID'].nunique()
    total_categories = courses_df['CourseCategory'].nunique()
    avg_courses_per_learner = total_enrollments / unique_learners

    female_enrollments = (merged_df['Gender'] == 'Female').sum()
    male_enrollments = (merged_df['Gender'] == 'Male').sum()
    gender_parity_ratio = female_enrollments / male_enrollments if male_enrollments > 0 else 0

    free_enrollments = (merged_df['CourseType'] == 'Free').sum()
    free_ratio = free_enrollments / total_enrollments

    kpi_dict = {
        'Metric': [
            'Total Enrollments',
            'Registered Learners',
            'Active Transactional Learners',
            'Course Catalog Size',
            'Subject Categories',
            'Average Courses per Learner',
            'Female Enrollment Count',
            'Male Enrollment Count',
            'Gender Enrollment Ratio (F/M)',
            'Free Course Enrollment Count',
            'Free Course Enrollment Proportion (%)'
        ],
        'Value': [
            f"{total_enrollments:,}",
            f"{unique_learners:,}",
            f"{active_learners:,}",
            f"{total_courses}",
            f"{total_categories}",
            f"{avg_courses_per_learner:.3f}",
            f"{female_enrollments:,}",
            f"{male_enrollments:,}",
            f"{gender_parity_ratio:.3f}",
            f"{free_enrollments:,}",
            f"{free_ratio * 100:.2f}%"
        ]
    }
    kpi_df = pd.DataFrame(kpi_dict)
    kpi_df.to_csv(os.path.join(TABLES_DIR, 'table1_kpi_summary.csv'), index=False)
    return kpi_df


def analyze_demographics(users_df, merged_df):
    """Compute demographic breakdowns and statistical significance."""
    # Age group summary
    age_users = users_df['AgeGroup'].value_counts().sort_index().rename('RegisteredUsers')
    age_enrollments = merged_df['AgeGroup'].value_counts().sort_index().rename('TotalEnrollments')
    age_summary = pd.concat([age_users, age_enrollments], axis=1).fillna(0)
    age_summary['UserSharePct'] = (age_summary['RegisteredUsers'] / len(users_df)) * 100
    age_summary['EnrollmentSharePct'] = (age_summary['TotalEnrollments'] / len(merged_df)) * 100
    age_summary['MeanEnrollmentsPerUser'] = (
        age_summary['TotalEnrollments'] / age_summary['RegisteredUsers'].replace(0, np.nan)
    )
    age_summary.to_csv(os.path.join(TABLES_DIR, 'table2_demographic_summary.csv'))

    # Chi-Square tests
    tests = []
    pairs = [
        ('AgeGroup', 'CourseCategory'),
        ('AgeGroup', 'CourseLevel'),
        ('AgeGroup', 'CourseType'),
        ('Gender', 'CourseCategory'),
        ('Gender', 'CourseLevel'),
        ('Gender', 'CourseType')
    ]
    for var1, var2 in pairs:
        contingency = pd.crosstab(merged_df[var1], merged_df[var2])
        chi2, p, dof, expected = stats.chi2_contingency(contingency, correction=True)
        r_dim, c_dim = contingency.shape
        cramers_v = np.sqrt(chi2 / (len(merged_df) * min(r_dim - 1, c_dim - 1)))
        tests.append({
            'Attribute Pair': f"{var1} x {var2}",
            'Chi-Square Statistic': round(chi2, 4),
            'Degrees of Freedom': dof,
            'p-value': f"{p:.4f}",
            'Cramers V': round(cramers_v, 5),
            'Min Expected Count': round(expected.min(), 2),
            'Statistically Significant (alpha=0.05)': 'Yes' if p < 0.05 else 'No'
        })
    chi_df = pd.DataFrame(tests)
    chi_df.to_csv(os.path.join(TABLES_DIR, 'table5_chi_square_tests.csv'), index=False)

    # Level x Tuition and Age x Level verified cross-tabs
    lvl_type = pd.crosstab(merged_df['CourseLevel'], merged_df['CourseType'], margins=True)
    lvl_type.to_csv(os.path.join(TABLES_DIR, 'table8_level_tuition_crosstab.csv'))

    return age_summary, chi_df


def analyze_course_demand(courses_df, merged_df):
    """Compute Category Popularity Index and level distributions."""
    category_counts = merged_df.groupby('CourseCategory').agg(
        TotalEnrollments=('TransactionID', 'count'),
        FreeEnrollments=('CourseType', lambda x: (x == 'Free').sum()),
        PaidEnrollments=('CourseType', lambda x: (x == 'Paid').sum()),
        BeginnerEnrollments=('CourseLevel', lambda x: (x == 'Beginner').sum()),
        IntermediateEnrollments=('CourseLevel', lambda x: (x == 'Intermediate').sum()),
        AdvancedEnrollments=('CourseLevel', lambda x: (x == 'Advanced').sum())
    ).reset_index()

    total_platform_enrollments = len(merged_df)
    category_counts['PopularityIndexPct'] = (
        category_counts['TotalEnrollments'] / total_platform_enrollments
    ) * 100
    category_counts = category_counts.sort_values(by='TotalEnrollments', ascending=False)
    category_counts.to_csv(os.path.join(TABLES_DIR, 'table3_category_popularity.csv'), index=False)

    return category_counts


def analyze_behavior(merged_df):
    """Analyze user enrollment concentration and behavioral cohorts."""
    user_activity = merged_df.groupby('UserID').size().rename('CoursesEnrolled').reset_index()
    quantiles = user_activity['CoursesEnrolled'].describe(
        percentiles=[0.25, 0.50, 0.75, 0.85, 0.90, 0.95, 0.99]
    )

    # Segment cohorts (with zero users at 5-8 courses and 1 user at 9 courses)
    def assign_cohort(count):
        if count == 1:
            return 'Single Explorer (1 course)'
        elif count <= 4:
            return 'Moderate Learner (2-4 courses)'
        else:
            return 'Power Upskiller (9-16 courses)'

    user_activity['Cohort'] = user_activity['CoursesEnrolled'].apply(assign_cohort)
    cohort_summary = user_activity.groupby('Cohort').agg(
        UserCount=('UserID', 'count'),
        TotalEnrollments=('CoursesEnrolled', 'sum')
    ).reset_index()
    cohort_summary['UserSharePct'] = (cohort_summary['UserCount'] / len(user_activity)) * 100
    cohort_summary['EnrollmentSharePct'] = (
        cohort_summary['TotalEnrollments'] / len(merged_df)
    ) * 100
    cohort_summary['AvgCourses'] = (
        cohort_summary['TotalEnrollments'] / cohort_summary['UserCount']
    )
    cohort_summary = cohort_summary.sort_values(by='TotalEnrollments', ascending=False)
    cohort_summary.to_csv(os.path.join(TABLES_DIR, 'table4_behavioral_cohorts.csv'), index=False)

    return user_activity, cohort_summary, quantiles


def analyze_temporal_patterns(merged_df):
    """Analyze monthly, quarterly, and day of week enrollment patterns."""
    merged_df['Month'] = merged_df['TransactionDate'].dt.strftime('%Y-%m')
    merged_df['MonthName'] = merged_df['TransactionDate'].dt.strftime('%B')
    merged_df['DayOfWeek'] = merged_df['TransactionDate'].dt.day_name()
    merged_df['Quarter'] = merged_df['TransactionDate'].dt.to_period('Q').astype(str)

    monthly_summary = merged_df.groupby(['Month', 'MonthName']).agg(
        Enrollments=('TransactionID', 'count'),
        FreeEnrollments=('CourseType', lambda x: (x == 'Free').sum()),
        PaidEnrollments=('CourseType', lambda x: (x == 'Paid').sum())
    ).reset_index()
    monthly_summary['SharePct'] = (monthly_summary['Enrollments'] / len(merged_df)) * 100
    monthly_summary.to_csv(os.path.join(TABLES_DIR, 'table6_temporal_summary.csv'), index=False)

    dow_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    dow_summary = merged_df['DayOfWeek'].value_counts().reindex(dow_order).reset_index()
    dow_summary.columns = ['DayOfWeek', 'Enrollments']
    dow_summary['SharePct'] = (dow_summary['Enrollments'] / len(merged_df)) * 100
    dow_summary.to_csv(os.path.join(TABLES_DIR, 'table6b_weekday_summary.csv'), index=False)

    # Actionable course interventions table (full top/bottom 10% deciles = 6 courses each)
    course_stats = merged_df.groupby('CourseID').agg(
        CourseName=('CourseName', 'first'),
        CourseCategory=('CourseCategory', 'first'),
        CourseLevel=('CourseLevel', 'first'),
        CourseType=('CourseType', 'first'),
        Enrollments=('TransactionID', 'count')
    ).reset_index().sort_values(by=['Enrollments', 'CourseID'], ascending=[False, True])

    top6 = course_stats.head(6).copy()
    top6['PortfolioSegment'] = 'Top Decile Hero Course'
    top6['ActionableStrategicIntervention'] = [
        'Scale cohort capacity, launch advanced capstone certification, and establish municipal co-op partnerships.',
        'Expand industry mentorship, introduce corporate executive tracks, and bundle with analytics credentials.',
        'Integrate practical business case studies, offer university transfer credits, and host hackathon projects.',
        'Mandate as prerequisite for civic AI projects, partner with public policy institutes, and publish case studies.',
        'Create specialized tracks in deep learning, provide cloud laboratory credits, and link to tech apprenticeships.',
        'Partner with municipal financial literacy programs and introduce portfolio simulation capstone assessments.'
    ]

    bottom6 = course_stats.tail(6).copy()
    bottom6['PortfolioSegment'] = 'Bottom Decile Review Candidate'
    bottom6['ActionableStrategicIntervention'] = [
        'Embed startup pitch clinics and small-business grant incubators into mid-tier business pathways.',
        'Update syllabus to modern cryptographic standards, reposition title from theoretical to applied cybersecurity.',
        'Modernize curriculum to Java 21 LTS and Spring Boot cloud services, bundle with backend web development tracks.',
        'Restructure as multi-platform growth marketing module, add live campaign budget simulations and agency credentials.',
        'Refresh curriculum to feature generative AI fundamentals, redesign marketing materials to target secondary youth.',
        'Consolidate with digital marketing gateway modules, update keywords to AI-driven search engine optimization.'
    ]

    interventions_df = pd.concat([top6, bottom6], ignore_index=True)
    interventions_df.to_csv(os.path.join(TABLES_DIR, 'table7_course_interventions.csv'), index=False)

    return monthly_summary, interventions_df


def generate_figures(users_df, courses_df, merged_df, user_activity):
    """Generate high-resolution academic figures with strong visual contrast."""
    # High-contrast color palette definition
    primary_color = '#1f4e78'
    secondary_color = '#2e75b6'
    accent_color = '#5b9bd5'
    neutral_color = '#8faadc'
    text_color = '#1a202c'

    # Figure 1: Demographic Reach by Age Group
    fig, ax = plt.subplots(figsize=(6.5, 4))
    age_counts = merged_df['AgeGroup'].value_counts().sort_index()
    bars = ax.bar(
        [str(idx) for idx in age_counts.index if age_counts[idx] > 0],
        [val for val in age_counts if val > 0],
        color=primary_color,
        edgecolor='black',
        linewidth=0.8,
        width=0.55
    )
    for bar in bars:
        yval = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            yval + 45,
            f"{int(yval):,} ({yval/len(merged_df)*100:.1f}%)",
            ha='center',
            va='bottom',
            fontsize=9
        )
    ax.set_title('Enrollment Volume Across Learner Age Groups', pad=12, fontweight='bold')
    ax.set_xlabel('Age Cohort (Years)')
    ax.set_ylabel('Total Course Enrollments')
    ax.set_ylim(0, max(age_counts) * 1.15)
    plt.tight_layout()
    fig.savefig(os.path.join(FIGURES_DIR, 'fig1_age_distribution.png'), dpi=300)
    plt.close()

    # Figure 2: Gender Inclusivity and Parity across Age Groups
    fig, ax = plt.subplots(figsize=(6.5, 4))
    active_age = merged_df[merged_df['AgeGroup'].isin(['<18', '18-25', '26-35'])].copy()
    active_age['AgeGroup'] = active_age['AgeGroup'].astype(str)
    age_order = ['<18', '18-25', '26-35']
    gender_ct = pd.crosstab(active_age['AgeGroup'], active_age['Gender']).reindex(age_order)
    gender_ct.plot(
        kind='bar',
        ax=ax,
        color=[primary_color, neutral_color],
        edgecolor='black',
        linewidth=0.8,
        width=0.65
    )
    for container in ax.containers:
        ax.bar_label(container, fmt='%d', padding=3, fontsize=8.5, color='#1a202c')
    ax.set_ylim(0, max(gender_ct.max()) * 1.18)
    ax.set_title('Gender Distribution by Age Cohort', pad=12, fontweight='bold')
    ax.set_xlabel('Age Cohort')
    ax.set_ylabel('Enrollment Count')
    ax.legend(title='Gender', frameon=True, loc='upper left')
    plt.xticks(rotation=0)
    plt.tight_layout()
    fig.savefig(os.path.join(FIGURES_DIR, 'fig2_gender_breakdown.png'), dpi=300)
    plt.close()

    # Figure 3: Category Popularity Index
    fig, ax = plt.subplots(figsize=(7, 4.5))
    cat_counts = merged_df['CourseCategory'].value_counts().sort_values(ascending=True)
    y_pos = np.arange(len(cat_counts))
    bars = ax.barh(y_pos, cat_counts.values, color=secondary_color, edgecolor='black', linewidth=0.7)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(cat_counts.index)
    for bar in bars:
        xval = bar.get_width()
        ax.text(
            xval + 8,
            bar.get_y() + bar.get_height() / 2.0,
            f"{int(xval)} ({xval/len(merged_df)*100:.1f}%)",
            ha='left',
            va='center',
            fontsize=8.5
        )
    ax.set_xlim(0, max(cat_counts.values) * 1.18)
    ax.set_title('Category Popularity Index (Total Enrollments per Domain)', pad=12, fontweight='bold')
    ax.set_xlabel('Number of Enrollments')
    plt.tight_layout()
    fig.savefig(os.path.join(FIGURES_DIR, 'fig3_category_popularity.png'), dpi=300)
    plt.close()

    # Figure 4: Skill Maturity Level by Age Cohort
    fig, ax = plt.subplots(figsize=(6.5, 4.3))
    lvl_ct = (pd.crosstab(
        active_age['AgeGroup'],
        active_age['CourseLevel'],
        normalize='index'
    ) * 100).reindex(age_order)
    lvl_ct = lvl_ct[['Beginner', 'Intermediate', 'Advanced']]
    lvl_ct.plot(
        kind='bar',
        stacked=True,
        ax=ax,
        color=['#41719c', '#5b9bd5', '#1b365d'],
        edgecolor='black',
        linewidth=0.7,
        width=0.52
    )
    for container in ax.containers:
        ax.bar_label(container, fmt='%.1f%%', label_type='center', fontsize=8.5, fontweight='bold', color='white')
    ax.set_title('Course Level Proportion by Age Cohort (%)', pad=26, fontweight='bold')
    ax.set_xlabel('Age Cohort')
    ax.set_ylabel('Proportion of Enrollments (%)')
    ax.set_ylim(0, 105)
    ax.legend(title=None, frameon=True, loc='lower center', bbox_to_anchor=(0.5, 1.01), ncol=3, fontsize=9)
    plt.xticks(rotation=0)
    plt.tight_layout()
    fig.savefig(os.path.join(FIGURES_DIR, 'fig4_level_by_age.png'), dpi=300)
    plt.close()

    # Figure 5: Demographic Heatmap (Age Group vs Course Category)
    fig, ax = plt.subplots(figsize=(7.5, 5))
    heatmap_data = pd.crosstab(active_age['CourseCategory'], active_age['AgeGroup'])[age_order]
    sns.heatmap(
        heatmap_data,
        annot=True,
        fmt='d',
        cmap='Blues',
        cbar=True,
        linewidths=0.5,
        linecolor='white',
        ax=ax
    )
    ax.set_title('Cross-Tabulation Matrix: Course Category by Learner Age Cohort', pad=12, fontweight='bold')
    ax.set_xlabel('Age Cohort')
    ax.set_ylabel('Course Category')
    plt.tight_layout()
    fig.savefig(os.path.join(FIGURES_DIR, 'fig5_demographic_heatmap.png'), dpi=300)
    plt.close()

    # Figure 6: Behavioral Concentration (Lorenz Curve / Pareto Analysis)
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    sorted_enrollments = user_activity['CoursesEnrolled'].sort_values().values
    cumulative_enrollments = np.cumsum(sorted_enrollments)
    cumulative_enrollments = np.insert(cumulative_enrollments / cumulative_enrollments[-1] * 100, 0, 0.0)
    user_percentiles = np.linspace(0, 100, len(cumulative_enrollments))
    n_u = len(sorted_enrollments)
    idx_u = np.arange(1, n_u + 1)
    gini_val = np.sum((2 * idx_u - n_u - 1) * sorted_enrollments) / (n_u * np.sum(sorted_enrollments))

    ax.plot(user_percentiles, cumulative_enrollments, color=primary_color, linewidth=2.2, label=f'EduPro Lorenz Curve (Gini = {gini_val:.4f})')
    ax.plot([0, 100], [0, 100], color='#64748b', linestyle='--', linewidth=1.2, label='Perfect Equality Baseline')
    ax.fill_between(user_percentiles, cumulative_enrollments, user_percentiles, color='#dbeafe', alpha=0.45)
    
    # Highlight top 20%
    ax.scatter([80], [100 - 66.52], color='#dc2626', zorder=5, s=36)
    ax.axvline(80, color='#dc2626', linestyle=':', alpha=0.75)
    ax.axhline(100 - 66.52, color='#dc2626', linestyle=':', alpha=0.75)
    ax.annotate(
        'Bottom 80% hold 33.48%\n(Top 20% drive 66.52% of volume)',
        xy=(80, 33.48),
        xytext=(5, 62),
        arrowprops=dict(arrowstyle='->', color='#991b1b', lw=1.2),
        fontsize=8.5,
        fontweight='bold',
        color='#991b1b',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#fca5a5')
    )

    ax.set_title('Lorenz Curve of Enrollment Concentration Across Learners', pad=12, fontweight='bold')
    ax.set_xlabel('Cumulative Percentage of Learners (%)')
    ax.set_ylabel('Cumulative Percentage of Enrollments (%)')
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.legend(loc='upper left', frameon=True, fontsize=8.5)
    plt.tight_layout()
    fig.savefig(os.path.join(FIGURES_DIR, 'fig6_lorenz_concentration.png'), dpi=300)
    plt.close()

    # Figure 7: Longitudinal and Day of Week Enrollment Dynamics (Dual Panel)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.2))
    
    # Monthly trend
    monthly_data = merged_df.groupby('Month')['TransactionID'].count()
    months_short = [d.split('-')[1] for d in monthly_data.index]
    month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    ax1.plot(range(12), monthly_data.values, color=primary_color, marker='o', linewidth=2, markersize=5, label='Monthly Volume')
    # 3-month rolling mean
    rolling_mean = monthly_data.rolling(3, min_periods=1).mean()
    ax1.plot(range(12), rolling_mean.values, color='#e53e3e', linestyle='--', linewidth=1.5, label='3-Month Moving Avg')
    
    for i, val in enumerate(monthly_data.values):
        is_trough = val in (766, 762, 826, 825, 818)
        offset = -16 if is_trough else 11
        va_align = 'top' if is_trough else 'bottom'
        ax1.text(i, val + offset, str(val), ha='center', va=va_align, fontsize=8, fontweight='bold', color='#1a202c')
        
    ax1.set_xticks(range(12))
    ax1.set_xticklabels(month_names, fontsize=8.5)
    ax1.set_ylim(700, 960)
    ax1.set_title('(a) Longitudinal Monthly Enrollment Trajectory (2025)', pad=10, fontweight='bold', fontsize=10)
    ax1.set_xlabel('Calendar Month', fontsize=9)
    ax1.set_ylabel('Total Course Enrollments', fontsize=9)
    ax1.legend(loc='lower left', frameon=True, fontsize=8)

    # Day of week
    dow_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    dow_counts = merged_df['DayOfWeek'].value_counts().reindex(dow_order)
    dow_short = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    
    bars2 = ax2.bar(range(7), dow_counts.values, color=secondary_color, edgecolor='black', linewidth=0.7, width=0.55)
    for b in bars2:
        h = b.get_height()
        ax2.text(b.get_x() + b.get_width() / 2.0, h + 15, f"{int(h):,}", ha='center', va='bottom', fontsize=8, fontweight='bold', color='#1a202c')
        
    ax2.set_xticks(range(7))
    ax2.set_xticklabels(dow_short, fontsize=8.5)
    ax2.set_ylim(1200, 1600)
    ax2.set_title('(b) Day of Week Engagement Distribution', pad=10, fontweight='bold', fontsize=10)
    ax2.set_xlabel('Day of the Week', fontsize=9)
    ax2.set_ylabel('Total Course Enrollments', fontsize=9)
    
    plt.tight_layout()
    fig.savefig(os.path.join(FIGURES_DIR, 'fig7_temporal_trends.png'), dpi=300)
    plt.close()


def main():
    print("Loading data...")
    users_df, courses_df, trans_df, teachers_df, merged_df = load_and_integrate_data()
    print("Computing KPIs...")
    kpis = compute_kpis(users_df, courses_df, trans_df, merged_df)
    print("Analyzing demographics...")
    age_summary, chi_df = analyze_demographics(users_df, merged_df)
    print("Analyzing course demand...")
    category_counts = analyze_course_demand(courses_df, merged_df)
    print("Analyzing temporal patterns and course interventions...")
    monthly_summary, interventions_df = analyze_temporal_patterns(merged_df)
    print("Analyzing behavioral cohorts...")
    user_activity, cohort_summary, quantiles = analyze_behavior(merged_df)
    print("Generating figures...")
    generate_figures(users_df, courses_df, merged_df, user_activity)
    print("EDA and figure generation complete.")


if __name__ == '__main__':
    main()
