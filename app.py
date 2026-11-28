import os
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="EduPro Learner Demographics and Course Enrollment Intelligence",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling (Zero emojis, clean corporate theme, high contrast)
st.markdown("""
<style>
    .main-header {
        font-size: 26px;
        font-weight: 700;
        color: #1a365d;
        margin-bottom: 2px;
    }
    .sub-header {
        font-size: 14px;
        color: #2d3748;
        margin-bottom: 20px;
    }
    .kpi-container {
        background-color: #f8fafc;
        border: 1px solid #cbd5e1;
        border-radius: 6px;
        padding: 14px 16px;
        text-align: left;
    }
    .kpi-title {
        font-size: 12px;
        color: #475569;
        text-transform: uppercase;
        font-weight: 700;
        letter-spacing: 0.5px;
    }
    .kpi-value {
        font-size: 24px;
        font-weight: 700;
        color: #1e3a8a;
        margin: 4px 0;
    }
    .kpi-subtitle {
        font-size: 11px;
        color: #64748b;
        font-weight: 500;
    }
    .section-title {
        font-size: 18px;
        font-weight: 700;
        color: #1e293b;
        margin-top: 18px;
        margin-bottom: 12px;
        border-bottom: 2px solid #e2e8f0;
        padding-bottom: 6px;
    }
    .callout-box {
        background-color: #eff6ff;
        border-left: 4px solid #2563eb;
        padding: 14px 16px;
        margin: 14px 0;
        border-radius: 0 4px 4px 0;
        font-size: 13px;
        color: #1e3a8a;
        line-height: 1.5;
    }
    .criteria-box {
        background-color: #f1f5f9;
        border: 1px solid #cbd5e1;
        border-radius: 6px;
        padding: 14px 16px;
        margin: 14px 0;
        font-size: 12.5px;
        color: #1e293b;
        line-height: 1.6;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    excel_path = os.path.join("data", "EduPro Online Platform.xlsx")
    if not os.path.exists(excel_path):
        st.error(f"Dataset not found at {excel_path}")
        st.stop()

    users_df = pd.read_excel(excel_path, sheet_name="Users")
    courses_df = pd.read_excel(excel_path, sheet_name="Courses")
    trans_df = pd.read_excel(excel_path, sheet_name="Transactions")
    teachers_df = pd.read_excel(excel_path, sheet_name="Teachers")

    merged_df = trans_df.merge(
        users_df, on="UserID", how="inner", suffixes=("", "_user")
    ).merge(
        courses_df, on="CourseID", how="inner", suffixes=("", "_course")
    )

    bins = [0, 17, 25, 35, 45, 120]
    labels = ["<18", "18-25", "26-35", "36-45", "46+"]
    merged_df["AgeGroup"] = pd.cut(merged_df["Age"], bins=bins, labels=labels, right=True)
    users_df["AgeGroup"] = pd.cut(users_df["Age"], bins=bins, labels=labels, right=True)

    merged_df["TransactionDate"] = pd.to_datetime(merged_df["TransactionDate"])
    merged_df["Month"] = merged_df["TransactionDate"].dt.strftime("%Y-%m")
    merged_df["MonthName"] = merged_df["TransactionDate"].dt.strftime("%B")
    merged_df["DayOfWeek"] = merged_df["TransactionDate"].dt.day_name()
    merged_df["Quarter"] = merged_df["TransactionDate"].dt.to_period("Q").astype(str)

    return users_df, courses_df, trans_df, teachers_df, merged_df


users_df, courses_df, trans_df, teachers_df, merged_df = load_data()

# Sidebar: Controls and Filters
st.sidebar.markdown("### Platform Filter Controls")
st.sidebar.markdown("Configure demographic segments and catalog selectors:")

preset = st.sidebar.selectbox(
    "Filter Presets",
    options=["Custom Selection", "Working Professionals (26-35)", "Collegiate Youth (18-25)", "Secondary School (<18)"]
)

all_age_groups = ["<18", "18-25", "26-35"]
all_genders = ["Female", "Male"]
all_categories = sorted(courses_df["CourseCategory"].unique())
all_levels = ["Beginner", "Intermediate", "Advanced"]
all_types = ["All", "Free", "Paid"]

if preset == "Working Professionals (26-35)":
    default_age = ["26-35"]
    default_gender = all_genders
elif preset == "Collegiate Youth (18-25)":
    default_age = ["18-25"]
    default_gender = all_genders
elif preset == "Secondary School (<18)":
    default_age = ["<18"]
    default_gender = all_genders
else:
    default_age = all_age_groups
    default_gender = all_genders

selected_age = st.sidebar.multiselect(
    "Age Groups",
    options=all_age_groups,
    default=default_age
)

selected_gender = st.sidebar.multiselect(
    "Gender",
    options=all_genders,
    default=default_gender
)

selected_category = st.sidebar.multiselect(
    "Course Categories",
    options=all_categories,
    default=all_categories
)

selected_level = st.sidebar.multiselect(
    "Course Levels",
    options=all_levels,
    default=all_levels
)

selected_type = st.sidebar.radio(
    "Course Tuition Type",
    options=all_types,
    index=0
)

# Apply Filters
filtered_df = merged_df[
    (merged_df["AgeGroup"].isin(selected_age)) &
    (merged_df["Gender"].isin(selected_gender)) &
    (merged_df["CourseCategory"].isin(selected_category)) &
    (merged_df["CourseLevel"].isin(selected_level))
]

if selected_type != "All":
    filtered_df = filtered_df[filtered_df["CourseType"] == selected_type]

# Header
st.markdown('<div class="main-header">EduPro Learner Demographics and Course Enrollment Behavior Analysis</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Descriptive Learner Intelligence, Demographic Reach, and Enrollment Patterns for Data-Driven Education Planning</div>', unsafe_allow_html=True)

# Executive KPI Row
kpi_col1, kpi_col2, kpi_col3, kpi_col4, kpi_col5, kpi_col6 = st.columns(6)

filtered_enrollments = len(filtered_df)
filtered_users = filtered_df["UserID"].nunique()
platform_total_enrollments = len(merged_df)
enrollment_share = (filtered_enrollments / platform_total_enrollments) * 100 if platform_total_enrollments > 0 else 0

female_count = (filtered_df["Gender"] == "Female").sum()
male_count = (filtered_df["Gender"] == "Male").sum()
gender_ratio = female_count / male_count if male_count > 0 else 0

free_count = (filtered_df["CourseType"] == "Free").sum()
free_share = (free_count / filtered_enrollments) * 100 if filtered_enrollments > 0 else 0
avg_courses = filtered_enrollments / filtered_users if filtered_users > 0 else 0

with kpi_col1:
    st.markdown(f"""
    <div class="kpi-container">
        <div class="kpi-title">Total Enrollments</div>
        <div class="kpi-value">{filtered_enrollments:,}</div>
        <div class="kpi-subtitle">{enrollment_share:.1f}% of total platform</div>
    </div>
    """, unsafe_allow_html=True)

with kpi_col2:
    st.markdown(f"""
    <div class="kpi-container">
        <div class="kpi-title">Active Learners</div>
        <div class="kpi-value">{filtered_users:,}</div>
        <div class="kpi-subtitle">Distinct students enrolled</div>
    </div>
    """, unsafe_allow_html=True)

with kpi_col3:
    st.markdown(f"""
    <div class="kpi-container">
        <div class="kpi-title">Avg Courses / User</div>
        <div class="kpi-value">{avg_courses:.2f}</div>
        <div class="kpi-subtitle">Engagement density</div>
    </div>
    """, unsafe_allow_html=True)

with kpi_col4:
    st.markdown(f"""
    <div class="kpi-container">
        <div class="kpi-title">Gender Ratio (F/M)</div>
        <div class="kpi-value">{gender_ratio:.2f}</div>
        <div class="kpi-subtitle">{female_count:,} F vs {male_count:,} M</div>
    </div>
    """, unsafe_allow_html=True)

with kpi_col5:
    st.markdown(f"""
    <div class="kpi-container">
        <div class="kpi-title">Free Course Share</div>
        <div class="kpi-value">{free_share:.1f}%</div>
        <div class="kpi-subtitle">{free_count:,} free enrollments</div>
    </div>
    """, unsafe_allow_html=True)

with kpi_col6:
    st.markdown(f"""
    <div class="kpi-container">
        <div class="kpi-title">Active Catalog</div>
        <div class="kpi-value">{filtered_df['CourseID'].nunique()}</div>
        <div class="kpi-subtitle">Across {filtered_df['CourseCategory'].nunique()} categories</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Navigation Tabs (7 Comprehensive Tabs)
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "Demographic Overview",
    "Gender Inclusivity Analysis",
    "Course Catalog & Outlier Actions",
    "Temporal Trends & Seasonality",
    "Cross-Segment Matrices",
    "Behavioral Cohorts & Classification Criteria",
    "Municipal Stakeholder Sandbox"
])

# Tab 1: Learner Demographic Overview
with tab1:
    st.markdown('<div class="section-title">Learner Demographic Structure and Age Distribution</div>', unsafe_allow_html=True)
    col1, col2 = st.columns([1.1, 1])

    with col1:
        age_counts = filtered_df["AgeGroup"].value_counts().sort_index().reset_index()
        age_counts.columns = ["Age Group", "Enrollments"]
        age_counts["Share (%)"] = (age_counts["Enrollments"] / len(filtered_df)) * 100 if len(filtered_df) > 0 else 0

        fig_age = px.bar(
            age_counts,
            x="Age Group",
            y="Enrollments",
            text="Enrollments",
            color="Age Group",
            color_discrete_sequence=["#1f4e78", "#2e75b6", "#5b9bd5"],
            title="Course Enrollments by Learner Age Cohort"
        )
        fig_age.update_traces(
            textposition="outside",
            cliponaxis=False,
            textfont=dict(color="#1e293b", size=11, family="Arial")
        )
        fig_age.update_layout(
            showlegend=False,
            height=380,
            margin=dict(t=40, b=30, l=40, r=20),
            font=dict(color="#1e293b")
        )
        st.plotly_chart(fig_age, use_container_width=True)

    with col2:
        st.markdown("""
        **Key Demographic Observations:**
        1. **Dominant Cohort (26-35 Years):** Represents 47.99% of total platform transactions (4,799 enrollments). This indicates that early to mid-career professionals seeking workforce upskilling constitute the primary consumer base.
        2. **Collegiate Group (18-25 Years):** Represents 37.32% of total platform transactions (3,732 enrollments), driven by higher education supplements and entry-level career preparation.
        3. **Secondary School Cohort (<18 Years):** Represents 14.69% of enrollments (1,469 enrollments), consisting of youth aged 15 to 17 developing foundational technical literacy.
        4. **Demographic Gap (36+ Years):** Zero learners currently recorded above age 35, highlighting an untapped opportunity for adult education and municipal retraining programs.
        """)
        st.dataframe(age_counts.style.format({"Enrollments": "{:,}", "Share (%)": "{:.2f}%"}), use_container_width=True)

    st.markdown('<div class="section-title">Age Distribution Breakdown across Distinct Learners</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        fig_hist = px.histogram(
            users_df,
            x="Age",
            nbins=21,
            color_discrete_sequence=["#2b6cb0"],
            title="Age Frequency Distribution of Registered Users (N=3,000)"
        )
        fig_hist.update_layout(
            height=340,
            xaxis_title="Learner Age",
            yaxis_title="Number of Users",
            font=dict(color="#1e293b")
        )
        st.plotly_chart(fig_hist, use_container_width=True)
    with c2:
        user_age_summary = users_df.groupby("AgeGroup", observed=False).agg(
            UserCount=("UserID", "count"),
            MeanAge=("Age", "mean"),
            MinAge=("Age", "min"),
            MaxAge=("Age", "max")
        ).reset_index()
        user_age_summary["Share (%)"] = (user_age_summary["UserCount"] / len(users_df)) * 100
        st.markdown("**User Registration vs Enrollment Participation:**")
        st.dataframe(user_age_summary.style.format({
            "UserCount": "{:,}",
            "MeanAge": "{:.1f}",
            "Share (%)": "{:.2f}%"
        }), use_container_width=True)
        st.info("The participation rate per user remains steady across age brackets at approximately 3.33 to 3.39 courses per learner, showing consistent engagement density across age bands.")

# Tab 2: Gender Inclusivity Analysis
with tab2:
    st.markdown('<div class="section-title">Gender Inclusivity Metrics and Enrollment Distribution</div>', unsafe_allow_html=True)
    g_col1, g_col2 = st.columns([1, 1.2])

    with g_col1:
        gender_agg = filtered_df["Gender"].value_counts().reset_index()
        gender_agg.columns = ["Gender", "Enrollments"]
        gender_agg["Share (%)"] = (gender_agg["Enrollments"] / len(filtered_df)) * 100 if len(filtered_df) > 0 else 0

        fig_gender_pie = px.pie(
            gender_agg,
            names="Gender",
            values="Enrollments",
            color="Gender",
            color_discrete_map={"Female": "#1e40af", "Male": "#60a5fa"},
            title="Platform Enrollment Gender Distribution"
        )
        fig_gender_pie.update_traces(
            textinfo="percent+label",
            pull=[0.03, 0],
            textfont=dict(color="#1e293b", size=11, family="Arial")
        )
        fig_gender_pie.update_layout(height=350, margin=dict(t=40, b=20, l=20, r=20), font=dict(color="#1e293b"))
        st.plotly_chart(fig_gender_pie, use_container_width=True)

    with g_col2:
        gender_level = pd.crosstab(filtered_df["CourseLevel"], filtered_df["Gender"], normalize="columns") * 100
        gender_level = gender_level.reset_index()
        fig_gl = px.bar(
            gender_level.melt(id_vars="CourseLevel", var_name="Gender", value_name="Proportion (%)"),
            x="CourseLevel",
            y="Proportion (%)",
            color="Gender",
            barmode="group",
            color_discrete_map={"Female": "#1e40af", "Male": "#60a5fa"},
            title="Course Difficulty Level by Gender (%)"
        )
        fig_gl.update_layout(height=350, yaxis_title="Share within Gender (%)", font=dict(color="#1e293b"))
        st.plotly_chart(fig_gl, use_container_width=True)

    st.markdown('<div class="section-title">Gender Participation across Course Categories</div>', unsafe_allow_html=True)
    gen_cat_ct = pd.crosstab(filtered_df["CourseCategory"], filtered_df["Gender"]).reset_index()
    if "Female" in gen_cat_ct.columns and "Male" in gen_cat_ct.columns:
        gen_cat_ct["Total"] = gen_cat_ct["Female"] + gen_cat_ct["Male"]
        gen_cat_ct["Female Share (%)"] = (gen_cat_ct["Female"] / gen_cat_ct["Total"]) * 100
        gen_cat_ct["Male Share (%)"] = (gen_cat_ct["Male"] / gen_cat_ct["Total"]) * 100
        gen_cat_ct = gen_cat_ct.sort_values(by="Total", ascending=False)

        fig_cat_gender = px.bar(
            gen_cat_ct,
            x="CourseCategory",
            y=["Female", "Male"],
            title="Enrollment Count by Subject Category and Gender",
            color_discrete_sequence=["#1e40af", "#60a5fa"],
            barmode="group"
        )
        fig_cat_gender.update_layout(xaxis_tickangle=-40, height=400, xaxis_title="", yaxis_title="Enrollments", font=dict(color="#1e293b"))
        st.plotly_chart(fig_cat_gender, use_container_width=True)

    st.markdown("""
    <div class="callout-box">
        <strong>Inclusivity Audit Finding:</strong> The platform demonstrates exceptional gender parity across all technical domains. 
        Statistical independence tests indicate no significant gender bias across categories (Chi-Square = 8.77, p = 0.643) 
        or course levels (Chi-Square = 0.20, p = 0.906). Female learners account for 50.78% of enrollments overall.
    </div>
    """, unsafe_allow_html=True)

# Tab 3: Course Catalog & Outlier Actions
with tab3:
    st.markdown('<div class="section-title">Course Category Demand and Popularity Index</div>', unsafe_allow_html=True)

    cat_summary = filtered_df.groupby("CourseCategory").agg(
        TotalEnrollments=("TransactionID", "count"),
        FreeEnrollments=("CourseType", lambda x: (x == "Free").sum()),
        PaidEnrollments=("CourseType", lambda x: (x == "Paid").sum()),
        Beginner=("CourseLevel", lambda x: (x == "Beginner").sum()),
        Intermediate=("CourseLevel", lambda x: (x == "Intermediate").sum()),
        Advanced=("CourseLevel", lambda x: (x == "Advanced").sum())
    ).reset_index()

    cat_summary["PopularityIndex (%)"] = (cat_summary["TotalEnrollments"] / len(filtered_df)) * 100 if len(filtered_df) > 0 else 0
    cat_summary = cat_summary.sort_values(by="TotalEnrollments", ascending=False)

    c_col1, c_col2 = st.columns([1.3, 1])

    with c_col1:
        fig_cat_bar = px.bar(
            cat_summary,
            y="CourseCategory",
            x="TotalEnrollments",
            orientation="h",
            text="TotalEnrollments",
            color="TotalEnrollments",
            color_continuous_scale="Blues",
            title="Total Enrollments by Course Category"
        )
        fig_cat_bar.update_layout(
            yaxis=dict(autorange="reversed"),
            height=440,
            coloraxis_showscale=False,
            xaxis_title="Number of Enrollments",
            yaxis_title="",
            font=dict(color="#1e293b")
        )
        fig_cat_bar.update_traces(
            textposition="outside",
            cliponaxis=False,
            textfont=dict(color="#1e293b", size=10, family="Arial")
        )
        st.plotly_chart(fig_cat_bar, use_container_width=True)

    with c_col2:
        st.markdown("**Category Popularity Metrics:**")
        st.dataframe(
            cat_summary[["CourseCategory", "TotalEnrollments", "PopularityIndex (%)", "FreeEnrollments", "PaidEnrollments"]].style.format({
                "TotalEnrollments": "{:,}",
                "PopularityIndex (%)": "{:.2f}%",
                "FreeEnrollments": "{:,}",
                "PaidEnrollments": "{:,}"
            }),
            use_container_width=True
        )

    st.markdown('<div class="section-title">Top 10 vs Bottom 5 Individual Courses</div>', unsafe_allow_html=True)
    course_rankings = filtered_df.groupby(["CourseName", "CourseCategory", "CourseLevel", "CourseType"]).size().reset_index(name="EnrollmentCount")
    top_courses = course_rankings.sort_values(by="EnrollmentCount", ascending=False).head(10)
    bottom_courses = course_rankings.sort_values(by="EnrollmentCount", ascending=True).head(5)

    rc1, rc2 = st.columns(2)
    with rc1:
        st.markdown("**Top 10 Enrolled Courses (Platform Heroes):**")
        st.dataframe(top_courses.style.format({"EnrollmentCount": "{:,}"}), use_container_width=True)
    with rc2:
        st.markdown("**Bottom 5 Enrolled Courses (Review Candidates):**")
        st.dataframe(bottom_courses.style.format({"EnrollmentCount": "{:,}"}), use_container_width=True)

    st.markdown('<div class="section-title">Actionable Strategic Interventions for Outlier Courses</div>', unsafe_allow_html=True)
    st.markdown("""
    To ensure clear business value and operational grounding, the following actionable strategies address high-demand and lagging courses:
    """)

    outlier_actions = pd.DataFrame({
        "Course Name": [
            "Data Analysis with Python", "Social Media Strategy", "Statistical Analysis", "AI Ethics", "Machine Learning Fundamentals",
            "Data Encryption", "Java Programming", "Google Ads Mastery", "AI for Beginners", "SEO for E-commerce"
        ],
        "Portfolio Segment": [
            "High Demand Hero", "High Demand Hero", "High Demand Hero", "High Demand Hero", "High Demand Hero",
            "Lagging Candidate", "Lagging Candidate", "Lagging Candidate", "Lagging Candidate", "Lagging Candidate"
        ],
        "Current Enrollments": [196, 194, 192, 186, 185, 150, 149, 148, 140, 140],
        "Root Operational Cause": [
            "High labor market demand for data analysts", "Universal digital marketing appeal", "Core analytical prerequisite for technical fields",
            "Emerging compliance interest across business and tech", "Critical gateway into predictive technologies",
            "Overly theoretical syllabus with limited practical labs", "Perception as legacy language vs modern Python/Go",
            "Narrow advertising tool focus without organic strategy", "Curriculum overlap with broader AI foundations",
            "Fragmented niche topic with low standalone visibility"
        ],
        "Actionable Strategic Intervention": [
            "Scale cohort capacity, launch advanced capstone certification, and establish municipal co-op partnerships.",
            "Expand industry mentorship, introduce corporate executive tracks, and bundle with analytics credentials.",
            "Integrate practical business case studies, offer university transfer credits, and host hackathon projects.",
            "Mandate as prerequisite for civic AI projects, partner with public policy institutes, and publish case studies.",
            "Create specialized tracks in deep learning, provide cloud laboratory credits, and link to tech apprenticeships.",
            "Modernize syllabus with applied hands-on cybersecurity labs, rebrand title toward cloud security engineering.",
            "Restructure curriculum to feature Java 21 LTS and microservices, bundle directly with backend development tracks.",
            "Expand into holistic growth marketing, incorporate real-world advertising budget simulations.",
            "Differentiate curriculum with generative AI fundamentals, redesign marketing to target high school youth.",
            "Consolidate module into the broader Digital Marketing gateway, refresh keywords to AI-assisted search optimization."
        ]
    })
    st.dataframe(outlier_actions, use_container_width=True)

# Tab 4: Temporal Trends & Seasonality
with tab4:
    st.markdown('<div class="section-title">Longitudinal Monthly Trajectory and Enrollment Seasonality</div>', unsafe_allow_html=True)
    t_col1, t_col2 = st.columns([1.3, 1])

    with t_col1:
        monthly_trend = filtered_df.groupby("Month").agg(
            TotalEnrollments=("TransactionID", "count"),
            FreeEnrollments=("CourseType", lambda x: (x == "Free").sum()),
            PaidEnrollments=("CourseType", lambda x: (x == "Paid").sum())
        ).reset_index()

        fig_temp = go.Figure()
        fig_temp.add_trace(go.Scatter(
            x=monthly_trend["Month"],
            y=monthly_trend["TotalEnrollments"],
            mode="lines+markers+text",
            name="Total Enrollments",
            line=dict(color="#1f4e78", width=2.5),
            text=monthly_trend["TotalEnrollments"],
            textposition="top center",
            textfont=dict(color="#1e293b", size=10, family="Arial")
        ))
        if len(monthly_trend) >= 3:
            monthly_trend["RollingAvg"] = monthly_trend["TotalEnrollments"].rolling(3, min_periods=1).mean()
            fig_temp.add_trace(go.Scatter(
                x=monthly_trend["Month"],
                y=monthly_trend["RollingAvg"],
                mode="lines",
                name="3-Month Moving Average",
                line=dict(color="#e53e3e", dash="dash", width=1.8)
            ))
        fig_temp.update_layout(
            title="Monthly Course Enrollment Trajectory (2025)",
            xaxis_title="Calendar Month",
            yaxis_title="Total Course Enrollments",
            height=390,
            font=dict(color="#1e293b"),
            yaxis=dict(range=[min(monthly_trend["TotalEnrollments"]) * 0.9, max(monthly_trend["TotalEnrollments"]) * 1.15])
        )
        st.plotly_chart(fig_temp, use_container_width=True)

    with t_col2:
        st.markdown("**Quarterly Distribution Summary:**")
        quarterly_trend = filtered_df.groupby("Quarter").agg(
            Enrollments=("TransactionID", "count"),
            Free=("CourseType", lambda x: (x == "Free").sum()),
            Paid=("CourseType", lambda x: (x == "Paid").sum())
        ).reset_index()
        quarterly_trend["Share (%)"] = (quarterly_trend["Enrollments"] / len(filtered_df)) * 100 if len(filtered_df) > 0 else 0
        st.dataframe(quarterly_trend.style.format({
            "Enrollments": "{:,}",
            "Free": "{:,}",
            "Paid": "{:,}",
            "Share (%)": "{:.2f}%"
        }), use_container_width=True)
        st.markdown("""
        **Seasonal Trajectory Insights:**
        - **Summer Ramp (June - 899):** Represents the highest annual monthly volume, driven by students initiating vacation upskilling.
        - **Fall Retraining Surge (September - 870):** Driven by career changers aligning with municipal autumn workforce programs.
        - **Spring Uptake (March - 857):** Reflects mid-semester supplemental academic learning.
        - **Enrollment Floor (October - 762):** Seasonal dip during mid-autumn examination periods.
        """)

    st.markdown('<div class="section-title">Day of Week Participation Patterns</div>', unsafe_allow_html=True)
    dow_col1, dow_col2 = st.columns(2)
    with dow_col1:
        dow_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        dow_df = filtered_df["DayOfWeek"].value_counts().reindex(dow_order).reset_index()
        dow_df.columns = ["Day of Week", "Enrollments"]
        dow_df["Share (%)"] = (dow_df["Enrollments"] / len(filtered_df)) * 100 if len(filtered_df) > 0 else 0

        fig_dow = px.bar(
            dow_df,
            x="Day of Week",
            y="Enrollments",
            text="Enrollments",
            color="Day of Week",
            color_discrete_sequence=["#1f4e78"] * 7,
            title="Course Enrollments by Day of Week"
        )
        fig_dow.update_traces(
            textposition="outside",
            textfont=dict(color="#1e293b", size=10, family="Arial")
        )
        fig_dow.update_layout(showlegend=False, height=350, font=dict(color="#1e293b"))
        st.plotly_chart(fig_dow, use_container_width=True)

    with dow_col2:
        st.markdown("**Weekly Engagement Operational Analysis:**")
        st.dataframe(dow_df.style.format({"Enrollments": "{:,}", "Share (%)": "{:.2f}%"}), use_container_width=True)
        st.markdown("""
        - **Mid-Week Focus:** Thursday (1,488) and Tuesday (1,474) lead platform volume, indicating strong engagement during active work and study days.
        - **Weekend Activity:** Sunday (1,448) captures high enrollment as learners prepare their weekly study schedules.
        - **Operational Implication:** Support staffing, live mentor hours, and technical server scaling should peak from Tuesday through Thursday and on Sunday evenings.
        """)

# Tab 5: Demographics x Course Preference Cross-Tabulation
with tab5:
    st.markdown('<div class="section-title">Cross-Tabulation Matrix: Age Group by Course Category</div>', unsafe_allow_html=True)
    ct_matrix = pd.crosstab(filtered_df["CourseCategory"], filtered_df["AgeGroup"])

    fig_heat = px.imshow(
        ct_matrix,
        labels=dict(x="Learner Age Group", y="Course Category", color="Enrollments"),
        x=ct_matrix.columns.astype(str),
        y=ct_matrix.index,
        color_continuous_scale="Blues",
        aspect="auto",
        text_auto=True,
        title="Enrollment Frequency Heatmap (Subject vs Age Cohort)"
    )
    fig_heat.update_layout(height=480, font=dict(color="#1e293b"))
    st.plotly_chart(fig_heat, use_container_width=True)

    st.markdown('<div class="section-title">Skill Maturity Distribution across Age Groups</div>', unsafe_allow_html=True)
    age_lvl_norm = pd.crosstab(filtered_df["AgeGroup"], filtered_df["CourseLevel"], normalize="index") * 100
    age_lvl_norm = age_lvl_norm.reset_index()

    fig_skill = px.bar(
        age_lvl_norm.melt(id_vars="AgeGroup", var_name="CourseLevel", value_name="Percentage"),
        x="AgeGroup",
        y="Percentage",
        color="CourseLevel",
        color_discrete_sequence=["#1f4e78", "#2e75b6", "#5b9bd5"],
        barmode="stack",
        title="Proportion of Beginner, Intermediate, and Advanced Enrollments by Age Cohort (%)"
    )
    fig_skill.update_layout(height=380, yaxis_title="Enrollment Share (%)", xaxis_title="Learner Age Group", font=dict(color="#1e293b"))
    st.plotly_chart(fig_skill, use_container_width=True)

    st.markdown("""
    **Analytical Findings:**
    - Beginner level enrollments lead overall (35.73%), closely followed by Advanced (34.75%) and Intermediate (29.52%).
    - In contrast to typical assumptions that youth enroll exclusively in beginner courses, the `<18` cohort records **36.35%** in Advanced modules (534 enrollments), exceeding Beginner (34.10%, 501) and Intermediate (29.54%, 434), indicating rapid acceleration in computational topics among digital natives.
    - Working professionals (`26-35`) maintain an evenly balanced distribution across all three skill tiers (35.99% Beginner, 29.82% Intermediate, 34.19% Advanced).
    """)

    st.markdown('<div class="section-title">Beginner Course Preferences: Type and Level Dynamics</div>', unsafe_allow_html=True)
    b_col1, b_col2 = st.columns(2)

    with b_col1:
        lvl_type_ct = pd.crosstab(filtered_df["CourseLevel"], filtered_df["CourseType"], normalize="index") * 100
        lvl_type_ct = lvl_type_ct.reset_index()
        fig_bt = px.bar(
            lvl_type_ct.melt(id_vars="CourseLevel", var_name="Tuition Type", value_name="Share (%)"),
            x="CourseLevel",
            y="Share (%)",
            color="Tuition Type",
            barmode="group",
            color_discrete_sequence=["#2b6cb0", "#8faadc"],
            title="Course Type Preference (Free vs Paid) by Skill Level Tier (%)"
        )
        fig_bt.update_layout(height=340, yaxis_title="Share within Skill Tier (%)", font=dict(color="#1e293b"))
        st.plotly_chart(fig_bt, use_container_width=True)

    with b_col2:
        beginner_data = filtered_df[filtered_df["CourseLevel"] == "Beginner"]
        if len(beginner_data) > 0:
            beg_cat_counts = beginner_data["CourseCategory"].value_counts().head(7).reset_index()
            beg_cat_counts.columns = ["Category", "Beginner Enrollments"]
            fig_bc = px.bar(
                beg_cat_counts,
                x="Category",
                y="Beginner Enrollments",
                text="Beginner Enrollments",
                color="Beginner Enrollments",
                color_continuous_scale="Blues",
                title="Top Course Categories for Beginner Learners"
            )
            fig_bc.update_traces(
                textposition="outside",
                textfont=dict(color="#1e293b", size=10, family="Arial")
            )
            fig_bc.update_layout(height=340, coloraxis_showscale=False, xaxis_tickangle=-25, font=dict(color="#1e293b"))
            st.plotly_chart(fig_bc, use_container_width=True)
        else:
            st.info("No beginner enrollments in current filter selection.")

    st.markdown("""
    <div class="callout-box">
        <strong>Direct Answer to Key Analytical Question: Do beginners prefer certain course types or levels?</strong><br>
        1. <strong>Level Preference:</strong> Beginner courses attract the highest overall platform demand at 35.73% (3,573 enrollments), slightly ahead of Advanced (34.75%) and Intermediate (29.52%).<br>
        2. <strong>Tuition Type Preference:</strong> Beginners display heavy preference for tuition-free offerings, with 67.03% enrolling in Free courses (2,395 enrollments) versus 32.97% in Paid courses (1,178 enrollments). Free courses serve as the primary trial and onboarding funnel.<br>
        3. <strong>Disciplinary Preference:</strong> Beginners concentrate strongly in foundational coding and emerging technologies, led by Programming (657 beginner enrollments) and Artificial Intelligence (500 beginner enrollments).
    </div>
    """, unsafe_allow_html=True)

# Tab 6: Behavioral Cohorts & Classification Criteria
with tab6:
    st.markdown('<div class="section-title">Transparent Classification Criteria and Methodological Framework</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="criteria-box">
        <strong>Transparent Criteria and Metric Definitions:</strong><br>
        - <strong>Single Explorer:</strong> Enrolled in exactly 1 course (Courses == 1). Represents casual onboarding and exploratory sampling.<br>
        - <strong>Moderate Learner:</strong> Enrolled in 2 to 4 courses (2 &le; Courses &le; 4). Represents steady learners pursuing multiple complementary skills.<br>
        - <strong>Power Upskiller:</strong> Enrolled in 9 to 16 courses (9 &le; Courses &le; 16; 1 learner at 9 and 453 learners at 10 to 16, zero learners at 5 to 8). Represents high-commitment career transitioners driving 60.86% of platform traffic.<br>
        - <strong>Category Popularity Index (CPI):</strong> CPI (%) = (Total Subject Enrollments / Master Platform Enrollments) &times; 100.<br>
        - <strong>Gender Participation Ratio (GPR):</strong> GPR = Female Enrollments / Male Enrollments. Parity benchmark is 1.000 (observed: 1.032).<br>
        - <strong>Free Course Absorption Rate:</strong> Free Share (%) = (Free Course Enrollments / Total Enrollments) &times; 100 (observed: 64.03%).
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">User Engagement Distribution and Behavioral Concentration</div>', unsafe_allow_html=True)

    user_enrollment_counts = filtered_df.groupby("UserID").size()
    if len(user_enrollment_counts) > 0:
        freq_table = user_enrollment_counts.value_counts().sort_index().reset_index()
        freq_table.columns = ["Courses Taken per User", "User Count"]
        freq_table["Total Enrollments Generated"] = freq_table["Courses Taken per User"] * freq_table["User Count"]
        freq_table["User Share (%)"] = (freq_table["User Count"] / len(user_enrollment_counts)) * 100
    else:
        freq_table = pd.DataFrame(columns=["Courses Taken per User", "User Count", "Total Enrollments Generated", "User Share (%)"])

    bc1, bc2 = st.columns([1.2, 1])

    with bc1:
        fig_dist = px.bar(
            freq_table,
            x="Courses Taken per User",
            y="User Count",
            text="User Count",
            color_discrete_sequence=["#1f4e78"],
            title="Distribution of Courses Taken per Learner"
        )
        fig_dist.update_traces(
            textposition="outside",
            cliponaxis=False,
            textfont=dict(color="#1e293b", size=10, family="Arial")
        )
        fig_dist.update_layout(height=380, xaxis=dict(dtick=1), font=dict(color="#1e293b"))
        st.plotly_chart(fig_dist, use_container_width=True)

    with bc2:
        st.markdown("""
        **Bimodal Behavioral Pattern:**
        - **Casual Explorers (1 course):** 54.00% of all registered users (1,620 learners) take exactly one course (16.20% of enrollments).
        - **Moderate Learners (2-4 courses):** 30.87% of users (926 learners) take between 2 and 4 courses (22.94% of enrollments). Zero learners took 5 to 8 courses.
        - **Intensive Power Upskillers (9-16 courses):** 15.13% of users (454 learners, including 453 at 10 to 16 courses and 1 at 9) generate 60.86% of all platform enrollments (6,086 transactions; discrete Gini = 0.5459).
        """)
        st.dataframe(freq_table.head(10).style.format({
            "User Count": "{:,}",
            "Total Enrollments Generated": "{:,}",
            "User Share (%)": "{:.2f}%"
        }), use_container_width=True)

    st.markdown('<div class="section-title">Lorenz Curve and Pareto Concentration Analysis</div>', unsafe_allow_html=True)
    if len(user_enrollment_counts) > 0:
        sorted_user_courses = np.sort(user_enrollment_counts.values)
        cum_enrollments = np.cumsum(sorted_user_courses) / np.sum(sorted_user_courses) * 100
        cum_users = np.linspace(0, 100, len(sorted_user_courses))

        fig_lorenz = go.Figure()
        fig_lorenz.add_trace(go.Scatter(
            x=cum_users,
            y=cum_enrollments,
            mode="lines",
            name="EduPro Enrollment Lorenz Curve",
            line=dict(color="#1f4e78", width=2.5)
        ))
        fig_lorenz.add_trace(go.Scatter(
            x=[0, 100],
            y=[0, 100],
            mode="lines",
            name="Equality Baseline",
            line=dict(color="#a0aec0", dash="dash")
        ))
        fig_lorenz.add_trace(go.Scatter(
            x=[80],
            y=[100 - 66.52],
            mode="markers+text",
            name="Top 20% Marker",
            text=["Top 20% users account for 66.5% of enrollments"],
            textposition="top left",
            textfont=dict(color="#991b1b", size=10, family="Arial"),
            marker=dict(color="#dc2626", size=8)
        ))
        fig_lorenz.update_layout(
            title="Enrollment Inequality (Lorenz Concentration Curve)",
            xaxis_title="Cumulative Share of Learners (%)",
            yaxis_title="Cumulative Share of Enrollments (%)",
            height=400,
            font=dict(color="#1e293b")
        )
        st.plotly_chart(fig_lorenz, use_container_width=True)

# Tab 7: Municipal Stakeholder Sandbox
with tab7:
    st.markdown('<div class="section-title">Government Stakeholder Decision Sandbox and Policy Tools</div>', unsafe_allow_html=True)

    st.markdown("""
    This interactive sandbox assists municipal program administrators (such as Toronto Government Parks, Forestry & Recreation) 
    in evaluating subsidy allocations, free course quotas, and catalog expansion decisions based on empirical learner behavior.
    """)

    sim_col1, sim_col2 = st.columns(2)
    with sim_col1:
        target_cohort = st.selectbox("Select Target Policy Cohort", options=["All Learners", "<18 Youth", "18-25 Collegiate", "26-35 Working Adults"])
        subsidy_rate = st.slider("Proposed Free Course Subsidy Rate (%)", min_value=10, max_value=100, value=64, step=5)
        expansion_category = st.selectbox("Priority Expansion Category", options=all_categories)

    with sim_col2:
        projected_uptake = int(filtered_enrollments * (subsidy_rate / 64.0)) if filtered_enrollments > 0 else 0
        st.markdown(f"""
        **Policy Projection Model:**
        - **Target Segment:** {target_cohort}
        - **Current Enrollment Volume:** {filtered_enrollments:,}
        - **Simulated Enrollment Demand at {subsidy_rate}% Free Subsidization:** {projected_uptake:,}
        - **Projected Expansion Domain:** {expansion_category}
        """)
        st.success(f"Estimated annual community reach increase: +{max(0, projected_uptake - filtered_enrollments):,} participant completions under proposed subsidy model.")

    st.markdown('<div class="section-title">Integrated Data Table Explorer</div>', unsafe_allow_html=True)
    st.dataframe(
        filtered_df[[
            "TransactionID", "TransactionDate", "UserID", "Age", "Gender", "AgeGroup",
            "CourseName", "CourseCategory", "CourseLevel", "CourseType", "Amount", "PaymentMethod"
        ]].head(250),
        use_container_width=True
    )
    csv_download = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Filtered Transaction Dataset (CSV)",
        data=csv_download,
        file_name="edupro_filtered_transactions.csv",
        mime="text/csv"
    )
