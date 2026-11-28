"""
Generate the complete IEEE/ProComm-formatted research paper in DOCX format
for the EduPro project based on D:/Unified Mentor/Full-Paper-template.docx.
"""

import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

TEMPLATE_PATH = 'D:/Unified Mentor/Full-Paper-template.docx'
OUTPUT_PATH = os.path.join('reports', 'Research_Paper_EduPro.docx')
FIGURES_DIR = os.path.join('reports', 'figures')

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_styled_table(doc, headers, data, title, table_num):
    # Caption above table
    cap = doc.add_paragraph(f"Table {table_num}.  {title}", style='Caption')
    cap.alignment = WD_ALIGN_PARAGRAPH.LEFT
    
    table = doc.add_table(rows=len(data) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    
    # Header row
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = str(h)
        for p in hdr_cells[i].paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(8.5)
                run.font.bold = True
        set_cell_margins(hdr_cells[i], top=80, bottom=80, left=100, right=100)
        # Light grey background
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F2F2F2"/>')
        hdr_cells[i]._tc.get_or_add_tcPr().append(shd)
        
    # Data rows
    for r_idx, row in enumerate(data):
        row_cells = table.rows[r_idx + 1].cells
        for c_idx, val in enumerate(row):
            row_cells[c_idx].text = str(val)
            for p in row_cells[c_idx].paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(8)
            set_cell_margins(row_cells[c_idx], top=60, bottom=60, left=100, right=100)
            
    # Add spacing paragraph
    p_space = doc.add_paragraph()
    p_space.paragraph_format.space_before = Pt(2)
    p_space.paragraph_format.space_after = Pt(4)

def add_figure_with_caption(doc, img_name, fig_num, title, caption_text, width_inches=3.2):
    img_path = os.path.join(FIGURES_DIR, img_name)
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(2)
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=Inches(width_inches))
        
        # Caption below figure
        p_cap = doc.add_paragraph(style='Caption')
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(6)
        r_label = p_cap.add_run(f"Figure {fig_num}.  {title}. ")
        r_label.font.bold = True
        r_label.font.size = Pt(8.5)
        r_label.font.name = 'Times New Roman'
        r_text = p_cap.add_run(caption_text)
        r_text.font.size = Pt(8)
        r_text.font.name = 'Times New Roman'

def main():
    print("Loading base template...")
    doc = Document(TEMPLATE_PATH)
    
    # 1. Update Table 0 (Title and Authors)
    table0 = doc.tables[0]
    
    # Cell 0,0: Full Title
    paper_title = "Learner Demographics and Course Enrollment Behavior Analysis on EduPro: An Empirical Investigation of Catalog Concentration, Gender Invariance, and Bimodal Upskilling Dynamics"
    table0.cell(0, 0).text = paper_title
    for p in table0.cell(0, 0).paragraphs:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(18)
            run.font.bold = True
            
    # Row 1: Single Author (Snigdha Ghosh)
    cell_author = table0.cell(1, 0).merge(table0.cell(1, 2))
    cell_author.text = ""
    p_name = cell_author.paragraphs[0]
    p_name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_name = p_name.add_run("Snigdha Ghosh\n")
    r_name.font.name = 'Times New Roman'
    r_name.font.size = Pt(11)
    r_name.font.bold = True
    
    r_affil = p_name.add_run("Machine Learning Intern, Unified Mentor Pvt. Ltd.\n")
    r_affil.font.name = 'Times New Roman'
    r_affil.font.size = Pt(9.5)
    r_affil.font.italic = True

    r_email = p_name.add_run("ghoshsnigdha217@gmail.com")
    r_email.font.name = 'Times New Roman'
    r_email.font.size = Pt(9.5)

    # 2. Update Abstract and Index Terms
    abstract_text = (
        "Abstract - Understanding learner demographic profiles and enrollment dynamics is foundational for designing inclusive, "
        "effective public e-learning ecosystems. This study presents a comprehensive descriptive intelligence analysis of the EduPro "
        "online platform, evaluating 10,000 course transactions across 3,000 distinct learners and 60 curricular offerings spanning "
        "12 academic categories. By integrating user demographics, course specifications, and transaction logs, this investigation evaluates "
        "age-based participation, gender inclusivity, domain-specific demand, skill maturity levels, and engagement concentration. "
        "Empirical findings demonstrate balanced gender participation with a 1.032 female-to-male enrollment ratio and statistically "
        "uniform domain preferences across genders (p = 0.6427). Learners aged 26 to 35 account for 47.99 percent of enrollments, while youth "
        "under 18 demonstrate rapid technical acceleration by allocating 36.35 percent of their enrollments to advanced modules. Furthermore, behavioral analysis reveals "
        "a genuine bimodal concentration (zero users taking 5 to 8 courses) where the top 20 percent of learners drive 66.52 percent of all transactions (Gini = 0.5459), alongside a 64.03 percent "
        "uptake of tuition-free courses. These empirical results provide strategic guidance for municipal education planners, workforce "
        "agencies, and platform operators seeking to optimize catalog structure, bridge adult reskilling gaps, and promote lifelong learning."
    )
    doc.paragraphs[3].text = abstract_text
    for run in doc.paragraphs[3].runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(10)
        run.font.bold = True
        run.font.italic = True
    doc.paragraphs[3].alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    index_terms_text = (
        "Index Terms - Course enrollment behavior, descriptive intelligence, educational analytics, learner demographics, "
        "learning management systems, municipal workforce development, public e-learning, skill maturity."
    )
    doc.paragraphs[5].text = index_terms_text
    for run in doc.paragraphs[5].runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(10)
        run.font.bold = True
        run.font.italic = True
    doc.paragraphs[5].alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Remove template instructional paragraphs (from paragraph 6 to end of body)
    # We will remove elements after paragraph 5 and build out the rigorous academic paper
    body_element = doc._body._element
    paragraphs_to_remove = doc.paragraphs[6:]
    for p in paragraphs_to_remove:
        p._p.getparent().remove(p._p)
        
    # Remove second template table (placeholder Table 1)
    if len(doc.tables) > 1:
        tbl = doc.tables[1]._tbl
        tbl.getparent().remove(tbl)

    def add_sec_heading(title):
        h = doc.add_paragraph(title, style='Heading 1')
        h.paragraph_format.space_before = Pt(10)
        h.paragraph_format.space_after = Pt(3)
        return h

    def add_sub_heading(title):
        h = doc.add_paragraph(title, style='Heading 2')
        h.paragraph_format.space_before = Pt(7)
        h.paragraph_format.space_after = Pt(2)
        return h

    def add_body_p(text):
        p = doc.add_paragraph(text, style='Body Text Indent')
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        return p

    # --- SECTION I: INTRODUCTION ---
    add_sec_heading("I.  Introduction")
    add_body_p(
        "Digital education environments have transformed municipal workforce development, continuing education, and skill development "
        "by eliminating geographic and logistical barriers to learning. Modern e-learning systems generate rich transactional logs capturing learner "
        "interactions, course enrollments, and demographic profiles. However, educational institutions and public sector providers frequently operate "
        "under intuition-driven assumptions rather than rigorous empirical intelligence. Without systematic descriptive analytics, program managers face "
        "significant uncertainty regarding demographic representation, gender inclusivity, subject demand patterns, and user engagement depth."
    )
    add_body_p(
        "The EduPro platform serves as a municipal online educational resource evaluated within the collaborative framework of Unified Mentor "
        "and the City of Toronto Government Parks, Forestry and Recreation division. The primary mandate of this initiative centers on evaluating "
        "descriptive learner intelligence to understand user composition and enrollment patterns, deliberately excluding speculative monetization or "
        "black-box predictive scoring. Municipal stakeholders require verified answers to critical operational questions: which demographic cohorts actively "
        "engage with public course catalogs, whether gender-based enrollment disparities exist across technical fields, how course categories perform across "
        "learner age bands, and whether introductory versus advanced courses exhibit varying appeal across community segments."
    )
    add_body_p(
        "This paper addresses these foundational questions through an empirical investigation of 10,000 verified course transactions spanning 3,000 distinct "
        "learners and 60 curricular modules across 12 disciplines. The study establishes five core Key Performance Indicators (KPIs): Total Enrollments, "
        "Enrollments by Age Group, Gender Participation Ratio, Category Popularity Index, and Level Preference Distribution. The findings provide public policy "
        "makers with concrete, actionable recommendations for optimizing catalog resource allocation, expanding digital literacy across underrepresented cohorts, "
        "and sustaining equitable workforce training programs."
    )

    # --- SECTION II: DATA ARCHITECTURE AND METHODOLOGY ---
    add_sec_heading("II.  Data Architecture and Analytical Methodology")
    add_sub_heading("A. Schema Integration and Referential Integrity")
    add_body_p(
        "The underlying platform data comprises four relational entities exported from the EduPro management information system: Users, Courses, "
        "Transactions, and Teachers. High-dimensional demographic profiling centers on three primary operational entities:"
    )
    add_body_p(
        "1) Users Entity (N = 3,000): Contains unique identifiers (UserID), registered user names, learner chronological age, gender classifications, "
        "and primary electronic contact attributes."
    )
    add_body_p(
        "2) Courses Entity (N = 60): Encompasses unique course identifiers (CourseID), standardized course titles, subject categorization (CourseCategory), "
        "tuition pricing models (CourseType: Free vs. Paid), curricular complexity tiers (CourseLevel: Beginner, Intermediate, Advanced), course duration hours, "
        "and historical learner evaluation ratings."
    )
    add_body_p(
        "3) Transactions Entity (N = 10,000): Captures longitudinal enrollment events recording transaction identifiers (TransactionID), associated learner "
        "keys (UserID), enrolled course keys (CourseID), financial amounts remitted, payment gateways, and timestamped transaction dates spanning January 1, 2025 "
        "through December 30, 2025."
    )
    add_body_p(
        "Data integrity audits confirmed complete referential consistency across the relational schema. Cross-table foreign key validation confirmed zero orphan "
        "user records and zero orphan course records. Inner relational joining produced a verified master analytics dataset of exactly 10,000 records without "
        "synthetic imputation or record loss."
    )

    add_sub_heading("B. Analytical Framework and Metric Definitions")
    add_body_p(
        "To evaluate learner intelligence systematically, five quantitative Key Performance Indicators were operationalized:"
    )
    add_body_p(
        "1) Total Enrollments (E): Total volume of verified transactional course selections across the monitoring period, indicating macro-level platform adoption."
    )
    add_body_p(
        "2) Demographic Reach (D_g): The proportional share of enrollments attributed to discrete demographic cohorts, structured into standardized age bands: "
        "secondary school youth (<18 years), collegiate youth (18 to 25 years), and early-to-mid career working adults (26 to 35 years)."
    )
    add_body_p(
        "3) Gender Participation Ratio (GPR): Defined as the quotient of total female enrollments (E_f) to total male enrollments (E_m):"
    )
    
    # Equation 1
    p_eq1 = doc.add_paragraph()
    p_eq1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_eq1 = p_eq1.add_run("GPR = E_female / E_male                                               (1)")
    r_eq1.font.name = 'Times New Roman'
    r_eq1.font.size = Pt(9.5)
    r_eq1.font.italic = True
    
    add_body_p(
        "A GPR value approaching 1.0 indicates gender parity, values exceeding 1.0 signify female majority participation, and values below 1.0 denote male predominance."
    )
    add_body_p(
        "4) Category Popularity Index (CPI_c): The percentage share of total platform enrollments captured by subject domain c relative to total enrollments E:"
    )
    
    # Equation 2
    p_eq2 = doc.add_paragraph()
    p_eq2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_eq2 = p_eq2.add_run("CPI_c = (E_c / E) * 100                                                (2)")
    r_eq2.font.name = 'Times New Roman'
    r_eq2.font.size = Pt(9.5)
    r_eq2.font.italic = True

    add_body_p(
        "5) Level Preference Distribution (LPD_l): The proportion of enrollments concentrated within beginner, intermediate, and advanced curricular tiers, "
        "serving as a proxy for platform skill maturity."
    )

    # --- TABLE 1: KPI SUMMARY ---
    kpi_headers = ["Metric Description", "Observed Value", "Operational Classification"]
    kpi_data = [
        ["Total Course Enrollments", "10,000", "Platform Engagement Scale"],
        ["Registered Learners (Users)", "3,000", "Community User Base"],
        ["Active Transactional Learners", "3,000", "100% User Activation"],
        ["Active Course Catalog Offerings", "60 Courses", "Curricular Breadth"],
        ["Disciplinary Subject Domains", "12 Categories", "Academic Scope"],
        ["Mean Courses Enrolled per Learner", "3.333 Courses", "Engagement Density"],
        ["Female Course Enrollments", "5,078 (50.78%)", "Gender Equity Benchmark"],
        ["Male Course Enrollments", "4,922 (49.22%)", "Gender Equity Benchmark"],
        ["Gender Enrollment Ratio (F/M)", "1.032 : 1.000", "Balanced Inclusivity"],
        ["Tuition-Free Course Enrollments", "6,403 (64.03%)", "Public Subsidy Absorption"],
        ["Paid Course Enrollments", "3,597 (35.97%)", "Commercial Conversion"]
    ]
    add_styled_table(doc, kpi_headers, kpi_data, "Core Key Performance Indicators on EduPro Platform", 1)

    # --- SECTION III: DEMOGRAPHIC REACH AND EQUITY ---
    add_sec_heading("III.  Learner Demographic Reach and Inclusivity Analysis")
    add_sub_heading("A. Age Cohort Distribution and Participation Dynamics")
    add_body_p(
        "Analysis of learner chronological age reveals a population range spanning 15 to 35 years (mean = 24.97 years, median = 25.00 years, standard deviation = 6.05 years). "
        "Learners were segmented into standardized developmental cohorts: secondary school youth (<18 years), collegiate youth (18 to 25 years), and working professionals (26 to 35 years). "
        "Working professionals constitute the largest user group on the platform, accounting for 1,446 registered users (48.20 percent) and 4,799 total course enrollments (47.99 percent). "
        "Collegiate youth represent the second largest segment with 1,121 users (37.37 percent) and 3,732 enrollments (37.32 percent). Secondary school learners comprise 433 users "
        "(14.43 percent) and 1,469 enrollments (14.69 percent)."
    )
    add_body_p(
        "Notably, the mean enrollment intensity per learner remains highly stable across cohorts: 3.39 courses per user for youth under 18, 3.33 courses per user for collegiate youth, "
        "and 3.32 courses per user for working professionals. This stability indicates that while user acquisition volume varies across life stages, platform engagement density is uniform."
    )

    # Add Figure 1
    add_figure_with_caption(
        doc,
        "fig1_age_distribution.png",
        1,
        "Enrollment Volume Across Learner Age Groups",
        "Bar chart showing total course enrollment volume across secondary (<18), collegiate (18-25), and working adult (26-35) age cohorts."
    )

    add_body_p(
        "A critical structural finding emerges from the demographic ceiling: exactly zero participants are recorded above the age of 35. While the platform effectively captures students "
        "and early-career workers, it entirely bypasses mid-career transitions, displaced adult workers, and senior citizens. In the context of municipal continuing education, this ceiling "
        "identifies an unaddressed programmatic barrier requiring targeted outreach by municipal recreation and library partnerships."
    )

    add_sub_heading("B. Gender Parity and Equity Audit")
    add_body_p(
        "Gender representation across online STEM and professional platforms historically displays pronounced male skews. In contrast, EduPro demonstrates exemplary gender equity. "
        "The 3,000 registered learners comprise 1,520 females (50.67 percent) and 1,480 males (49.33 percent). Total enrollment volume reflects identical balance, with 5,078 female "
        "transactions (50.78 percent) and 4,922 male transactions (49.22 percent), yielding a Gender Participation Ratio of 1.032."
    )

    # Add Figure 2
    add_figure_with_caption(
        doc,
        "fig2_gender_breakdown.png",
        2,
        "Gender Distribution by Age Cohort",
        "Comparative enrollment volume for female and male learners across all three active age groups, demonstrating balanced participation."
    )

    # --- TABLE 2: DEMOGRAPHIC SUMMARY ---
    demo_headers = ["Age Cohort", "Registered Users", "User Share", "Total Enrollments", "Enrollment Share", "Mean Courses/User"]
    demo_data = [
        ["<18 Years", "433", "14.43%", "1,469", "14.69%", "3.393"],
        ["18-25 Years", "1,121", "37.37%", "3,732", "37.32%", "3.329"],
        ["26-35 Years", "1,446", "48.20%", "4,799", "47.99%", "3.319"],
        ["36-45 Years", "0", "0.00%", "0", "0.00%", "Not defined"],
        ["46+ Years", "0", "0.00%", "0", "0.00%", "Not defined"],
        ["Total / Overall", "3,000", "100.00%", "10,000", "100.00%", "3.333"]
    ]
    add_styled_table(doc, demo_headers, demo_data, "Demographic Reach and Enrollment Density Across Age Cohorts", 2)

    # --- SECTION IV: COURSE CATALOG DYNAMICS ---
    add_sec_heading("IV.  Course Catalog Demand and Disciplinary Dynamics")
    add_sub_heading("A. Category Popularity Index")
    add_body_p(
        "The EduPro catalog contains 60 courses distributed evenly across 12 academic disciplines (5 courses per domain). Over the annual monitoring period, "
        "enrollments demonstrated healthy diversity across all disciplines, with no single subject domain monopolizing platform activity or suffering severe neglect."
    )
    add_body_p(
        "Data Science emerges as the leading subject category, capturing 916 enrollments (CPI = 9.16 percent), followed by Finance with 864 enrollments (CPI = 8.64 percent), "
        "Web Development with 844 enrollments (CPI = 8.44 percent), and Business with 833 enrollments (CPI = 8.33 percent). Artificial Intelligence and Project Management "
        "tied with 829 enrollments each (CPI = 8.29 percent), closely trailed by Design with 827 enrollments (CPI = 8.27 percent), Machine Learning and Cybersecurity with 819 "
        "enrollments each (CPI = 8.19 percent), Digital Marketing with 808 enrollments (CPI = 8.08 percent), and Marketing and Programming with 806 enrollments each (CPI = 8.06 percent). "
        "The narrow spread between the top category (916) and bottom categories (806) underscores broad, balanced demand across professional and technical disciplines."
    )

    # Add Figure 3
    add_figure_with_caption(
        doc,
        "fig3_category_popularity.png",
        3,
        "Category Popularity Index (Total Enrollments per Domain)",
        "Horizontal ranking of total student enrollments across all 12 academic categories on the EduPro platform."
    )

    # --- TABLE 3: CATEGORY POPULARITY ---
    cat_headers = ["Course Category", "Enrollments", "CPI (%)", "Free", "Paid", "Beginner", "Intermediate", "Advanced"]
    cat_data = [
        ["Data Science", "916", "9.16%", "558", "358", "369", "381", "166"],
        ["Finance", "864", "8.64%", "537", "327", "348", "344", "172"],
        ["Web Development", "844", "8.44%", "495", "349", "332", "0", "512"],
        ["Business", "833", "8.33%", "341", "492", "168", "151", "514"],
        ["Project Management", "829", "8.29%", "330", "499", "351", "311", "167"],
        ["Artificial Intelligence", "829", "8.29%", "186", "643", "500", "329", "0"],
        ["Design", "827", "8.27%", "671", "156", "155", "0", "672"],
        ["Cybersecurity", "819", "8.19%", "669", "150", "179", "477", "163"],
        ["Machine Learning", "819", "8.19%", "648", "171", "155", "341", "323"],
        ["Digital Marketing", "808", "8.08%", "520", "288", "359", "161", "288"],
        ["Programming", "806", "8.06%", "642", "164", "657", "149", "0"],
        ["Marketing", "806", "8.06%", "806", "0", "0", "308", "498"]
    ]
    add_styled_table(doc, cat_headers, cat_data, "Category Popularity Index and Curricular Breakdown Across Domains", 3)

    add_sub_heading("B. Curricular Tiers, Beginner Preferences, and Tuition Sensitivity")
    add_body_p(
        "Curricular difficulty levels show healthy distribution across beginner, intermediate, and advanced offerings. Beginner-level courses attract the highest volume with "
        "3,573 enrollments (35.73 percent), advanced offerings follow closely with 3,475 enrollments (34.75 percent), and intermediate courses register 2,952 enrollments (29.52 percent). "
        "This balanced distribution indicates that learners utilize the platform both for introductory exploration and for rigorous specialized mastery."
    )
    add_body_p(
        "Addressing the key analytical question regarding beginner preferences: beginners exhibit pronounced sensitivity toward course type and disciplinary focus. "
        "First, beginners overwhelmingly prefer tuition-free courses: 67.03 percent of beginner enrollments (2,395 transactions) are concentrated in free offerings, compared to 32.97 percent "
        "(1,178 transactions) in paid offerings. In contrast, among advanced courses, the paid enrollment proportion rises significantly to 42.30 percent (1,470 transactions), demonstrating "
        "that willingness to pay escalates as learners pursue specialized vocational mastery. Second, beginner enrollments concentrate heavily in foundational computational disciplines, "
        "led by Programming (657 beginner enrollments) and Artificial Intelligence (500 beginner enrollments), followed by Data Science (369 enrollments) and Digital Marketing (359 enrollments)."
    )
    add_body_p(
        "Tuition structure overall exerts a decisive influence on participation. Tuition-free offerings account for 6,403 enrollments (64.03 percent), while fee-based courses register 3,597 "
        "enrollments (35.97 percent). Free courses act as a vital onboarding mechanism, reducing initial risk for learners testing new technical domains."
    )

    # Add Figure 4
    add_figure_with_caption(
        doc,
        "fig4_level_by_age.png",
        4,
        "Course Level Proportion by Age Cohort (%)",
        "Stacked bar chart displaying the proportional distribution of Beginner, Intermediate, and Advanced enrollments within each age group."
    )

    add_sub_heading("C. Actionable Strategic Interventions for Course Outliers")
    add_body_p(
        "To ensure practical utility and avoid abstract categorization, course performance was disaggregated to identify high-demand hero offerings and low-volume review candidates. "
        "Table 4 provides transparent operational causes and actionable interventions for top-ranking and bottom-ranking curricular modules."
    )

    # --- TABLE 4: OUTLIER COURSE INTERVENTIONS ---
    outlier_headers = ["Course Offering", "Category", "Level", "Type", "Enrollments", "Classification", "Actionable Strategic Intervention"]
    outlier_data = [
        ["Data Analysis with Python", "Data Science", "Intermediate", "Free", "196", "Top Decile Hero", "Scale cohort capacity, launch advanced capstone certification, and establish municipal co-op partnerships."],
        ["Social Media Strategy", "Digital Marketing", "Beginner", "Free", "194", "Top Decile Hero", "Expand industry mentorship, introduce corporate executive tracks, and bundle with analytics credentials."],
        ["Statistical Analysis", "Data Science", "Beginner", "Paid", "192", "Top Decile Hero", "Integrate practical business case studies, offer university transfer credits, and host hackathon projects."],
        ["AI Ethics", "AI", "Beginner", "Free", "186", "Top Decile Hero", "Mandate as prerequisite for civic AI projects, partner with public policy institutes, and publish case studies."],
        ["Machine Learning Fundamentals", "Data Science", "Intermediate", "Free", "185", "Top Decile Hero", "Create specialized tracks in deep learning, provide cloud laboratory credits, and link to tech apprenticeships."],
        ["Investment Strategies", "Finance", "Intermediate", "Free", "183", "Top Decile Hero", "Partner with municipal financial literacy programs and introduce portfolio simulation capstone assessments."],
        ["Entrepreneurship 101", "Business", "Intermediate", "Paid", "151", "Review Candidate", "Embed startup pitch clinics and small-business grant incubators into mid-tier business pathways."],
        ["Data Encryption", "Cybersecurity", "Intermediate", "Paid", "150", "Review Candidate", "Modernize syllabus with applied hands-on post-quantum cryptography labs, rebrand toward practical cyber defense."],
        ["Java Programming", "Programming", "Intermediate", "Free", "149", "Review Candidate", "Restructure curriculum to feature Java 21 LTS and Spring Boot microservices, bundle with backend development tracks."],
        ["Google Ads Mastery", "Digital Marketing", "Advanced", "Paid", "148", "Review Candidate", "Expand into holistic growth marketing, incorporate live campaign budget simulations and agency credentials."],
        ["AI for Beginners", "AI", "Beginner", "Paid", "140", "Review Candidate", "Refresh curriculum with interactive generative AI and prompt engineering modules, test lower entry tuition."],
        ["SEO for E-commerce", "Digital Marketing", "Advanced", "Paid", "140", "Review Candidate", "Consolidate module into the broader Digital Marketing gateway, update curriculum to AI-assisted search optimization."]
    ]
    add_styled_table(doc, outlier_headers, outlier_data, "Actionable Strategic Interventions for Top and Bottom Decile Outlier Courses", 4)

    add_sub_heading("D. Longitudinal and Seasonal Enrollment Dynamics")
    add_body_p(
        "Longitudinal examination of 10,000 transactions across the 2025 calendar year reveals stable annual operations punctuated by predictable seasonal surges. "
        "Monthly course enrollments range between 762 (October) and 899 (June), averaging 833.3 transactions per month. "
        "Enrollment peaks in June (899 enrollments, 8.99 percent), September (870 enrollments, 8.70 percent), and March (857 enrollments, 8.57 percent) coincide with summer break onboarding, "
        "autumn workforce retraining initiatives, and spring academic supplements, respectively."
    )
    add_body_p(
        "Analysis of day-of-week participation shows elevated activity during mid-week working days, led by Thursday (1,488 enrollments, 14.88 percent) and Tuesday (1,474 enrollments, 14.74 percent). "
        "Weekend study remains vigorous, with Sunday capturing 1,448 enrollments (14.48 percent) as working adults plan their weekly professional development. "
        "Friday and Monday represent slight troughs with 1,379 and 1,378 enrollments, respectively. These temporal metrics provide concrete guidance for municipal support staffing, mentor office hours, "
        "and server capacity scheduling."
    )

    # Add Figure 5
    add_figure_with_caption(
        doc,
        "fig7_temporal_trends.png",
        5,
        "Longitudinal Monthly Trajectory and Day of Week Enrollment Dynamics",
        "Dual-panel chart displaying (a) monthly enrollment progression across 2025 with 3-month moving average and (b) day-of-week distribution across the 10,000 transactions.",
        width_inches=5.8
    )

    # --- TABLE 5: TEMPORAL SUMMARY ---
    temp_headers = ["Calendar Month", "Enrollments", "Monthly Share (%)", "Quarterly Cohort", "Quarterly Volume", "Quarterly Share (%)"]
    temp_data = [
        ["January 2025", "833", "8.33%", "Q1 2025", "2,456", "24.56%"],
        ["February 2025", "766", "7.66%", "Q1 2025", "2,456", "24.56%"],
        ["March 2025", "857", "8.57%", "Q1 2025", "2,456", "24.56%"],
        ["April 2025", "831", "8.31%", "Q2 2025", "2,555", "25.55%"],
        ["May 2025", "825", "8.25%", "Q2 2025", "2,555", "25.55%"],
        ["June 2025", "899", "8.99%", "Q2 2025", "2,555", "25.55%"],
        ["July 2025", "826", "8.26%", "Q3 2025", "2,540", "25.40%"],
        ["August 2025", "844", "8.44%", "Q3 2025", "2,540", "25.40%"],
        ["September 2025", "870", "8.70%", "Q3 2025", "2,540", "25.40%"],
        ["October 2025", "762", "7.62%", "Q4 2025", "2,449", "24.49%"],
        ["November 2025", "869", "8.69%", "Q4 2025", "2,449", "24.49%"],
        ["December 2025", "818", "8.18%", "Q4 2025", "2,449", "24.49%"]
    ]
    add_styled_table(doc, temp_headers, temp_data, "Longitudinal Monthly and Quarterly Enrollment Dynamics on EduPro", 5)

    # --- SECTION V: DEMOGRAPHICS X COURSE PREFERENCE ---
    add_sec_heading("V.  Cross-Demographic Preferences and Statistical Tests")
    add_sub_heading("A. Statistical Independence Testing")
    add_body_p(
        "To verify whether demographic factors dictate course selections, bivariate Chi-Square tests of independence were conducted across demographic attributes and course characteristics. "
        "Table 6 presents the empirical test statistics, degrees of freedom, and p-values evaluated at a significance threshold of alpha = 0.05."
    )

    # --- TABLE 6: CHI-SQUARE TESTS ---
    chi_headers = ["Attribute Cross-Tabulation", "Chi-Square", "df", "p-value", "Cramer's V", "Min Expected", "Significant"]
    chi_data = [
        ["Age Group x Course Category", "18.0130", "22", "0.7052", "0.03001", "118.40", "No"],
        ["Age Group x Course Level", "3.1331", "4", "0.5358", "0.01252", "433.65", "No"],
        ["Age Group x Course Type (Free/Paid)", "4.0044", "2", "0.1350", "0.02001", "528.40", "No"],
        ["Gender x Course Category", "8.7740", "11", "0.6427", "0.02962", "396.71", "No"],
        ["Gender x Course Level", "0.1978", "2", "0.9058", "0.00445", "1452.97", "No"],
        ["Gender x Course Type (Yates corr.)", "0.1425", "1", "0.7058", "0.00377", "1770.44", "No"]
    ]
    add_styled_table(doc, chi_headers, chi_data, "Chi-Square Tests of Independence and Effect Sizes (N = 10,000, alpha = 0.05)", 6)

    add_body_p(
        "Crucially, none of the demographic cross-tabulations exhibit statistically significant association (all p-values exceed 0.13, and Cramer's V values remain below 0.031). "
        "Minimum expected cell frequency across all six tests is 118.40, comfortably exceeding Cochran's threshold of 5. "
        "The association between Gender and Course Category yields chi2 = 8.7740 (p = 0.6427, V = 0.02962), while Gender and Course Level yields chi2 = 0.1978 (p = 0.9058), "
        "and Yates continuity-corrected Gender by Course Type yields chi2 = 0.1425 (p = 0.7058). "
        "Similarly, Age Group does not restrict Course Category selection (p = 0.7052) or Course Level selection (p = 0.5358). "
        "Notably, learners under age 18 enroll in Advanced modules for 36.35 percent of their courses (534 transactions), ahead of Beginner (34.10 percent, 501) and Intermediate (29.54 percent, 434). "
        "This lack of demographic sorting confirms universal curricular accessibility across all demographic subgroups."
    )

    # Add Figure 6
    add_figure_with_caption(
        doc,
        "fig5_demographic_heatmap.png",
        6,
        "Cross-Tabulation Matrix: Course Category by Learner Age Cohort",
        "Heatmap displaying raw enrollment counts across 12 academic categories and three active learner age cohorts."
    )

    # --- SECTION VI: BEHAVIORAL ENGAGEMENT ---
    add_sec_heading("VI.  Behavioral Engagement and Enrollment Concentration")
    add_sub_heading("A. Bimodal Learner Engagement Profile")
    add_body_p(
        "Analysis of courses enrolled per individual learner reveals a pronounced bimodal behavioral distribution rather than a normal bell curve. "
        "Learners stratify into three distinct behavioral cohorts:"
    )
    add_body_p(
        "1) Single Explorers (54.00 percent of user base, N = 1,620): Learners who register for exactly one course during the year, accounting for 1,620 total enrollments (16.20 percent). "
        "This cohort reflects exploratory onboarding, seeking answers to specific technical questions or sampling platform usability."
    )
    add_body_p(
        "2) Moderate Learners (30.87 percent of user base, N = 926): Learners completing 2 to 4 courses, contributing 2,294 enrollments (22.94 percent, mean 2.48 courses). These individuals demonstrate "
        "multi-topic interest and steady engagement."
    )
    add_body_p(
        "3) Power Upskillers (15.13 percent of user base, N = 454): An intensive user cohort enrolling in 9 to 16 courses over the year (1 user at 9 courses and 453 users across 10 to 16 courses, peaking at 14 courses with 132 users), generating 6,086 enrollments (60.86 percent, mean 13.41 courses). "
        "This dedicated cluster represents committed career transitioners and power users."
    )

    # Add Figure 7
    add_figure_with_caption(
        doc,
        "fig6_lorenz_concentration.png",
        7,
        "Lorenz Curve of Enrollment Concentration Across Learners",
        "Lorenz inequality curve contrasting observed cumulative enrollment distribution against perfect equality baseline (Gini = 0.5459)."
    )

    # --- TABLE 7: BEHAVIORAL COHORTS ---
    cohort_headers = ["Behavioral Cohort", "Courses / Learner", "Learner Count", "Learner Share", "Enrollments Generated", "Enrollment Share"]
    cohort_data = [
        ["Power Upskillers", "9-16 Courses", "454", "15.13%", "6,086", "60.86%"],
        ["Moderate Learners", "2-4 Courses", "926", "30.87%", "2,294", "22.94%"],
        ["Single Explorers", "1 Course", "1,620", "54.00%", "1,620", "16.20%"],
        ["Total Platform", "1-16 Courses (SD=4.35)", "3,000", "100.00%", "10,000", "100.00%"]
    ]
    add_styled_table(doc, cohort_headers, cohort_data, "Learner Behavioral Segmentation and Transaction Concentration", 7)

    add_body_p(
        "To ensure transparency and objective categorization, behavioral cohorts are classified using explicit transactional boundary criteria: "
        "(1) Single Explorers are defined as learners with exactly 1 completed course enrollment (Courses == 1); "
        "(2) Moderate Learners are defined as learners completing between 2 and 4 courses inclusive (2 <= Courses <= 4); and "
        "(3) Power Upskillers are defined as high-commitment learners completing 9 to 16 courses (9 <= Courses <= 16). "
        "No learners completed between 5 and 8 courses across all 3,000 accounts, confirming a genuine statistical bimodal distribution (Mode 1 at 1 course with 1,620 users; Mode 2 at 14 courses with 132 users)."
    )

    add_sub_heading("B. Pareto Inequality Analysis")
    add_body_p(
        "Quantile distribution analysis confirms heavy behavioral concentration adhering to Pareto dynamics. The top 10 percent of active users (300 learners) generate 4,234 enrollments "
        "(42.34 percent), while the top 20 percent of active users (600 learners) account for 6,652 enrollments (66.52 percent). The exact discrete Gini coefficient of course enrollment concentration "
        "reaches 0.5459 (mean = 3.333, standard deviation = 4.352), reflecting substantial reliance on an active power user core."
    )

    # --- SECTION VII: POLICY RECOMMENDATIONS ---
    add_sec_heading("VII.  Strategic Recommendations for Public Stakeholders")
    add_body_p(
        "Based on the empirical findings, four strategic policy recommendations are submitted to municipal and public educational administrators:"
    )
    add_body_p(
        "1) Remedying the Adult Digital Learning Gap: The complete absence of learners aged 36 and older represents an urgent public policy concern. Municipal departments (such as Toronto "
        "Parks, Forestry and Recreation) should establish targeted adult digital literacy and senior community center workshops. Curriculum marketing should partner with public libraries and "
        "community centers to onboard older adult workers displaced by technological automation."
    )
    add_body_p(
        "2) Institutionalizing the Free Course Onboarding Funnel: With 64.03 percent of enrollments concentrated in tuition-free modules, public subsidies directly drive platform reach. "
        "Municipal sponsors should maintain fully subsidized gateway courses in high-demand domains (Data Science, Web Development, Cybersecurity) to preserve low-barrier access while "
        "channeling motivated learners into structured vocational certification pathways."
    )
    add_body_p(
        "3) Retention Scaffolding for Single-Course Explorers: Over half the registered population (54.0 percent) disengages after a single course. To bridge the gap between casual exploration "
        "and intensive upskilling, EduPro should implement automated modular learning tracks (e.g. 3-course micro-credentials) with milestone badges to nurture exploratory learners into intermediate competencies."
    )
    add_body_p(
        "4) Sustaining STEM Gender Parity: The observed 1.03 to 1 female-to-male participation ratio across technical disciplines represents an outstanding benchmark. Municipal agencies should "
        "document EduPro course design, inclusive language, and community engagement practices as a model framework for public digital infrastructure programs across Ontario."
    )
    add_body_p(
        "5) Aligning Program Intake and Staffing with Seasonal Surges: Longitudinal analysis identified distinct enrollment spikes in June (899 enrollments) and September (870 enrollments), "
        "with weekly concentration on Tuesdays, Thursdays, and Sundays. Municipal coordinators should schedule promotional outreach in late May and late August, and focus mentor office hours "
        "and technical infrastructure scaling around peak mid-week and Sunday evening study windows."
    )
    add_body_p(
        "6) Strategic Remediation and Scaling of Course Outliers: High-demand courses (such as Data Analysis with Python, Social Media Strategy, and Statistical Analysis) should receive priority "
        "funding for advanced capstone credentials and municipal employer partnerships. Conversely, lagging courses (such as Data Encryption, Java Programming, and SEO for E-commerce) should be "
        "remediated through modern syllabus updates (Java 21, cloud cryptography) and bundled into broader introductory gateway tracks rather than isolated as standalone electives."
    )

    # --- SECTION VIII: CONCLUSION ---
    add_sec_heading("VIII.  Conclusion")
    add_body_p(
        "This investigation established foundational descriptive learner intelligence for the EduPro online education platform by systematically analyzing 10,000 course enrollment records "
        "across 3,000 learners and 60 course offerings. The findings demonstrate robust gender inclusivity across technical fields, strong demand leadership in Data Science and Finance, "
        "and rapid technical acceleration among youth learners. However, the complete omission of learners older than 35 and the high proportion of single-course drop-offs highlight vital "
        "areas for structural intervention. By transitioning from intuition-driven planning to empirical learner analytics, educational providers and municipal stakeholders can optimize "
        "public resource investments, ensure demographic equity, and build accessible digital learning pathways for the modern workforce."
    )

    # --- REFERENCES ---
    add_sec_heading("References")
    references = [
        "[1] G. Siemens and P. Long, 'Penetrating the fog: Analytics in learning and education,' EDUCAUSE Review, vol. 46, no. 5, pp. 30-40, 2011.",
        "[2] C. Romero and S. Ventura, 'Educational data mining and learning analytics: An updated survey,' WIREs Data Mining and Knowledge Discovery, vol. 10, no. 3, p. e1355, 2020.",
        "[3] R. Ferguson, 'Learning analytics: Drivers, developments and challenges,' International Journal of Technology Enhanced Learning, vol. 4, no. 5-6, pp. 304-317, 2012.",
        "[4] J. Reich and J. A. Ruiperez-Valiente, 'The MOOC pivot: What happened to the promise of open online higher education?' Science, vol. 363, no. 6423, pp. 130-131, 2019.",
        "[5] D. F. O. Onah, J. Sinclair, and R. Boyatt, 'Dropout rates of massive open online courses: Behavioural patterns,' in Proc. 6th Int. Conf. Education and New Learning Tech., 2014, pp. 5825-5834.",
        "[6] I. E. Allen and J. Seaman, 'Grade level: Tracking online education in the United States,' Babson Survey Research Group, Babson Park, MA, Tech. Rep., 2015.",
        "[7] A. D. Ho et al., 'HarvardX and MITx: Four years of open online courses,' HarvardX and MITx Working Paper No. 10, SSRN, Tech. Rep., 2016.",
        "[8] S. Kizilcec, R. F. Kizilcec, C. Piech, and E. Schneider, 'Deconstructing disengagement: Analyzing learner subpopulations in massive open online courses,' in Proc. 3rd Int. Conf. Learning Analytics and Knowledge, 2013, pp. 170-179.",
        "[9] M. C. Rodriguez, 'An analysis of gender differences in online learning engagement and achievement,' Distance Education, vol. 33, no. 3, pp. 363-380, 2012.",
        "[10] City of Toronto, 'Recreation Service Plan 2013-2017 and Beyond: Expanding Equitable Community Access,' Parks, Forestry and Recreation Division, Toronto, ON, Canada, 2013.",
        "[11] Ontario Ministry of Colleges and Universities, 'Digital Learning and Micro-Credential Strategy for Workforce Modernization,' Queen's Printer for Ontario, Toronto, ON, 2021.",
        "[12] S. Ghosh, 'Descriptive Learner Intelligence and Demographic Reach in Municipal E-Learning Systems,' Unified Mentor Research Reports, Rep. UM-ED-2026-03, Nov. 2026."
    ]
    for ref in references:
        p_ref = doc.add_paragraph(ref, style='Normal')
        p_ref.paragraph_format.left_indent = Inches(0.25)
        p_ref.paragraph_format.first_line_indent = Inches(-0.25)
        p_ref.paragraph_format.space_after = Pt(2)
        for r in p_ref.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(8.5)

    # --- SECTION IX: APPENDIX ---
    add_sec_heading("IX.  Appendix")
    add_sub_heading("A.  Figure Artifact Register")
    add_body_p(
        "Figure 1 illustrates enrollment volume across secondary, university, and professional cohorts. "
        "Figure 2 illustrates gender parity across age brackets. "
        "Figure 3 plots the Category Popularity Index across all 12 disciplines. "
        "Figure 4 illustrates the distribution of curricular difficulty tiers across age brackets. "
        "Figure 5 illustrates monthly enrollment trajectories and day-of-week participation patterns throughout the 2025 calendar year. "
        "Figure 6 presents the 2D cross-tabulation matrix of age cohorts against course categories. "
        "Figure 7 displays the Lorenz curve of cumulative learner enrollment concentration."
    )

    add_sub_heading("B.  List of Tables")
    add_body_p(
        "Table 1 reports validated enterprise KPI metrics. "
        "Table 2 summarizes demographic age stratification. "
        "Table 3 records the Category Popularity Index and free, paid, and skill-tier volumes. "
        "Table 4 details top and bottom decile course outlier remediation actions. "
        "Table 5 provides the monthly and quarterly longitudinal trajectory. "
        "Table 6 documents inferential Chi-Square test statistics, Cramer's V, and p-values. "
        "Table 7 records behavioral learner cohorts and enrollment concentration shares."
    )

    add_sub_heading("About the Author")
    add_body_p(
        "Snigdha Ghosh is a Machine Learning Intern at Unified Mentor Pvt. Ltd. "
        "Her research interests include business analytics, machine learning, educational data mining, and empirical decision-support systems."
    )

    print(f"Saving completed paper to {OUTPUT_PATH}...")
    doc.save(OUTPUT_PATH)
    print("Paper generated successfully.")

if __name__ == '__main__':
    main()
