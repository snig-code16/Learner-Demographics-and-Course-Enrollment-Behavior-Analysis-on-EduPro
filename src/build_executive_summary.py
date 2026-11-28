"""
Generate Executive Summary for Government Stakeholders in DOCX and Markdown formats.
Target Audience: Municipal and Provincial Leaders (City of Toronto Government Parks,
Forestry and Recreation; Ministry of Colleges and Universities; Workforce Development Councils).
"""

import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

OUTPUT_DOCX = os.path.join('reports', 'Executive_Summary_Government_Stakeholders.docx')
OUTPUT_MD = os.path.join('reports', 'Executive_Summary_Government_Stakeholders.md')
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

def create_docx_summary():
    doc = Document()
    
    # Page setup (Letter, 1 inch margins)
    for sec in doc.sections:
        sec.top_margin = Inches(1.0)
        sec.bottom_margin = Inches(1.0)
        sec.left_margin = Inches(1.0)
        sec.right_margin = Inches(1.0)
        
    def add_p(text, bold_prefix=None, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_bold = p.add_run(bold_prefix)
            r_bold.font.name = 'Arial'
            r_bold.font.size = Pt(10)
            r_bold.font.bold = True
            r_bold.font.color.rgb = RGBColor(0x1F, 0x4E, 0x78)
        r_text = p.add_run(text)
        r_text.font.name = 'Arial'
        r_text.font.size = Pt(10)
        r_text.font.color.rgb = RGBColor(0x2D, 0x37, 0x48)
        return p

    def add_h1(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(title)
        run.font.name = 'Arial'
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x1F, 0x4E, 0x78)
        return p

    def add_h2(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        run = p.add_run(title)
        run.font.name = 'Arial'
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x2E, 0x75, 0xB6)
        return p

    # Transmittal Header Block
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_title.paragraph_format.space_after = Pt(2)
    r_main = p_title.add_run("EXECUTIVE POLICY BRIEFING")
    r_main.font.name = 'Arial'
    r_main.font.size = Pt(18)
    r_main.font.bold = True
    r_main.font.color.rgb = RGBColor(0x1F, 0x4E, 0x78)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_sub.paragraph_format.space_after = Pt(12)
    r_sub = p_sub.add_run("Learner Demographics and Course Enrollment Behavior Analysis on the EduPro Platform")
    r_sub.font.name = 'Arial'
    r_sub.font.size = Pt(12)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(0x4A, 0x55, 0x68)

    # Memo Meta Table
    tbl_meta = doc.add_table(rows=5, cols=2)
    tbl_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_info = [
        ("TO:", "General Manager, Parks, Forestry and Recreation, City of Toronto Government\nDeputy Minister, Ontario Ministry of Colleges and Universities"),
        ("FROM:", "Educational Intelligence and Data Analytics Taskforce, Unified Mentor"),
        ("DATE:", "November 2026"),
        ("SUBJECT:", "Descriptive Learner Intelligence, Demographic Reach, and Catalog Performance Audit"),
        ("SECURITY CLASSIFICATION:", "Official Public Sector Governance Document (Unrestricted Distribution)")
    ]
    for idx, (label, val) in enumerate(meta_info):
        r = tbl_meta.rows[idx]
        r.cells[0].text = label
        r.cells[1].text = val
        for c_idx in range(2):
            set_cell_margins(r.cells[c_idx], top=40, bottom=40, left=80, right=80)
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F7FAFC"/>')
            r.cells[c_idx]._tc.get_or_add_tcPr().append(shd)
            for p in r.cells[c_idx].paragraphs:
                for run in p.runs:
                    run.font.name = 'Arial'
                    run.font.size = Pt(9)
                    if c_idx == 0:
                        run.font.bold = True
                        run.font.color.rgb = RGBColor(0x1F, 0x4E, 0x78)

    p_div = doc.add_paragraph()
    p_div.paragraph_format.space_before = Pt(8)
    p_div.paragraph_format.space_after = Pt(8)

    # 1. Executive Statement
    add_h1("1. Executive Transmittal and Mandate")
    add_p(
        "This policy memorandum presents empirical learner intelligence derived from the EduPro digital education platform to support "
        "evidence-based planning for the City of Toronto Government Parks, Forestry and Recreation division and partner provincial agencies. "
        "The investigation rigorously evaluates 10,000 verified enrollment transactions completed across 3,000 unique learners and 60 curricular offerings. "
        "The project focuses strictly on descriptive intelligence: analyzing demographic composition, subject demand, gender inclusivity, and user engagement, "
        "deliberately avoiding commercial monetization incentives or opaque predictive algorithms."
    )

    # 2. Executive KPI Scorecard
    add_h1("2. Executive Key Performance Indicators Scorecard")
    add_p(
        "Table 1 encapsulates core platform performance indicators across participation scale, inclusivity, subject demand, and financial accessibility."
    )

    # Table 1
    kpi_headers = ["Performance Metric", "Observed Level", "Strategic Policy Context"]
    kpi_data = [
        ["Total Platform Enrollments", "10,000", "Annual baseline public program uptake"],
        ["Registered Community Learners", "3,000", "Distinct individuals participating in platform courses"],
        ["Average Courses Completed / Learner", "3.33 Courses", "Engagement density across the active user base"],
        ["Gender Participation Ratio (Female / Male)", "1.03 : 1.00", "Exemplary parity: 5,078 females (50.8%) vs 4,922 males (49.2%)"],
        ["Primary Demographic Segment (26-35 Years)", "47.99%", "Dominant core of early-to-mid career working adults (4,799 enrollments)"],
        ["Collegiate Segment (18-25 Years)", "37.32%", "Substantial enrollment by higher education youth (3,732 enrollments)"],
        ["Secondary School Segment (<18 Years)", "14.69%", "Active youth foundational learning cohort (1,469 enrollments)"],
        ["Adult Education Gap (36+ Years)", "0.00%", "Acute exclusion: zero registered learners older than 35 years"],
        ["Tuition-Free Course Share", "64.03%", "High sensitivity to public subsidy: 6,403 enrollments in free courses"],
        ["High-Demand Disciplines", "Data Science (916), Finance (864)", "Technical workforce skills capture highest municipal demand"]
    ]
    
    t1 = doc.add_table(rows=len(kpi_data) + 1, cols=3)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(kpi_headers):
        t1.rows[0].cells[i].text = h
        set_cell_margins(t1.rows[0].cells[i], top=60, bottom=60, left=80, right=80)
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="1F4E78"/>')
        t1.rows[0].cells[i]._tc.get_or_add_tcPr().append(shd)
        for p in t1.rows[0].cells[i].paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.name = 'Arial'
                run.font.size = Pt(8.5)
                run.font.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for r_idx, row in enumerate(kpi_data):
        r_cells = t1.rows[r_idx + 1].cells
        for c_idx, val in enumerate(row):
            r_cells[c_idx].text = val
            set_cell_margins(r_cells[c_idx], top=50, bottom=50, left=80, right=80)
            for p in r_cells[c_idx].paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx != 1 else WD_ALIGN_PARAGRAPH.CENTER
                for run in p.runs:
                    run.font.name = 'Arial'
                    run.font.size = Pt(8)
                    if c_idx == 1:
                        run.font.bold = True

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(6)

    # 3. Core Policy Findings
    add_h1("3. Core Analytical Findings and Systemic Implications")
    
    add_h2("A. The Adult Lifelong Learning Exclusion")
    add_p(
        "A critical vulnerability in the current platform profile is the complete absence of participants older than 35. "
        "While the platform succeeds in attracting working professionals aged 26 to 35 (48.0 percent) and youth aged 18 to 25 (37.3 percent), "
        "it registers zero participation among mid-career workers, displaced laborers, and seniors. In the municipal context of Toronto, where lifelong "
        "learning and technological retraining are central to municipal poverty reduction and community equity strategies, this finding signals that current "
        "digital course marketing operates through channels that do not reach mature community residents."
    )

    add_h2("B. Exemplary Gender Equity Across Technical Fields")
    add_p(
        "In stark contrast to traditional commercial e-learning portals that suffer from persistent male skews in computer science and finance, "
        "EduPro achieves remarkable gender balance. Female students represent 50.78 percent of total enrollments (5,078 courses) and participate equally "
        "across all technical categories. Rigorous Chi-Square independence testing confirms that gender does not restrict subject selection (p = 0.643) "
        "or curricular difficulty (p = 0.906). This balance represents a municipal success story that should be preserved through intentional catalog design."
    )

    add_h2("C. Broad Curricular Demand Led by Data and Finance")
    add_p(
        "Enrollments are distributed across all 12 academic disciplines without extreme neglect of any category. Data Science represents the highest single "
        "demand category (916 enrollments, 9.16 percent), followed by Finance (864 enrollments, 8.64 percent) and Web Development (844 enrollments, 8.44 percent). "
        "Even foundational categories such as Marketing and Programming attract over 800 enrollments each. This demonstrates that municipal learners seek a "
        "comprehensive multi-disciplinary curriculum spanning analytical, technical, and creative management skills."
    )

    add_h2("D. Youth Technical Acceleration")
    add_p(
        "Conventional educational planning frequently presumes that adolescent learners (<18 years) require simplified introductory material. However, "
        "empirical evidence contradicts this assumption: 36.35 percent of enrollments among youth under 18 occur in Advanced courses (534 enrollments), exceeding Beginner "
        "modules (34.10 percent, 501 enrollments) and Intermediate courses (29.54 percent, 434 enrollments). Digital native youth leverage public platforms to rapidly "
        "accelerate their technical capabilities in programming, artificial intelligence, and digital design."
    )

    add_h2("E. The Free Subsidy Onboarding Funnel")
    add_p(
        "Nearly two-thirds of all course enrollments (64.03 percent) occur in tuition-free courses. Free courses function as an indispensable risk-free entry "
        "point for citizens testing new domains. Without subsidized free offerings, platform access would face severe participation declines, disproportionately "
        "impacting lower-income youth and job-seekers."
    )

    add_h2("F. Bimodal Engagement and the Retention Gap")
    add_p(
        "User activity follows a stark bimodal pattern: 54.00 percent of learners (1,620 individuals) complete exactly one course before disengaging, while a dedicated "
        "power user tier of 15.13 percent (454 learners taking 9 to 16 courses, with zero learners between 5 and 8 courses) generates 60.86 percent of all platform transactions (6,086 enrollments). "
        "The top 20 percent of learners (600 accounts) generate 66.52 percent of all transactions (discrete Gini = 0.5459), revealing an acute retention drop-off after initial onboarding."
    )

    add_h2("G. Longitudinal Seasonality and Operational Timing")
    add_p(
        "Platform activity demonstrates steady baseline operations (averaging 833 enrollments monthly) with distinct seasonal peaks in June (899 enrollments, summer student onboarding) "
        "and September (870 enrollments, autumn workforce retraining). Day-of-week participation concentrates heavily from Tuesday through Thursday (led by Thursday with 1,488 enrollments) "
        "and Sunday (1,448 enrollments). Operational support, mentor availability, and marketing spend should be synchronized with these peak windows."
    )

    add_h2("H. Actionable Interventions for Portfolio Outliers")
    add_p(
        "Disaggregation of individual course enrollments reveals clear top-performing hero courses and lagging review candidates requiring immediate administrative action. "
        "Hero courses (such as Data Analysis with Python with 196 enrollments, Social Media Strategy with 194, and Statistical Analysis with 192) require expansion into advanced capstone cohorts "
        "and corporate co-op tracks. Conversely, lagging courses (such as Data Encryption with 150 enrollments, Java Programming with 149, and SEO for E-commerce with 140) require curricular "
        "modernization (Java 21, cloud cryptography) and consolidation into broader digital marketing gateway tracks."
    )

    # 4. Strategic Recommendations
    add_h1("4. Strategic Policy Directives and Resource Allocation")
    add_p(
        "To capitalize on these empirical insights, the following six actionable policy directives are submitted for administrative adoption:"
    )

    add_p(
        "The City of Toronto Government Parks, Forestry and Recreation division should establish in-person and hybrid learning hubs at civic community "
        "centers, public libraries, and senior service facilities. Course introductory modules should be embedded in municipal recreation guides and senior "
        "programs to onboard learners aged 36 to 65+ in foundational computer literacy, cyber safety, and digital financial management.",
        bold_prefix="Directive 1: Establish Community-Based Adult and Senior Onboarding Hubs. "
    )

    add_p(
        "Municipal and provincial stakeholders must preserve full public funding subsidies for introductory gateway courses across high-demand domains "
        "(Data Science, Cybersecurity, Web Development). These subsidized modules should be designated as civic public goods, ensuring that low-income "
        "residents maintain barrier-free access to career transition pathways.",
        bold_prefix="Directive 2: Preserve Fully Subsidized Gateway Courses. "
    )

    add_p(
        "To address the 54 percent single-course drop-off rate, platform administrators should restructure standalone courses into structured 3-course "
        "micro-credential tracks (e.g. Civic Data Literacy, Web Engineering Essentials, Sustainable Small Business Finance). Learners completing individual courses "
        "should receive automated municipal completion certificates and personalized recommendations for the next progressive module.",
        bold_prefix="Directive 3: Implement Modular 3-Course Micro-Credential Pathways. "
    )

    add_p(
        "The City of Toronto should partner with local technology, financial, and public sector employers to formally recognize EduPro course completions "
        "and micro-credentials as qualifying prerequisites for municipal internships, junior technical apprenticeships, and civil service workforce programs.",
        bold_prefix="Directive 4: Formalize Employer and Civil Service Credential Recognition. "
    )

    add_p(
        "Municipal intake marketing and digital campaigns should be synchronized with observed seasonal surges, deploying major onboarding campaigns in late May "
        "(ahead of June peak) and late August (ahead of September surge). Technical support and live mentor office hours should be weighted toward peak study days "
        "(Tuesdays, Thursdays, and Sundays).",
        bold_prefix="Directive 5: Synchronize Program Intake with Summer and Fall Seasonal Windows. "
    )

    add_p(
        "Allocate curriculum renewal funding toward modernizing lagging review candidate courses (upgrading Java Programming to cloud services, rebranding Data Encryption "
        "toward applied cyber defense) while establishing advanced specialized credentials for hero modules (Data Analysis with Python, Statistical Analysis).",
        bold_prefix="Directive 6: Course Portfolio Modernization and Hero Scaling. "
    )

    # 5. Implementation Roadmap
    add_h1("5. Implementation Roadmap and Milestones")
    
    road_headers = ["Phase", "Target Window", "Core Milestone", "Responsible Department"]
    road_data = [
        ["Phase I: Alignment", "Q1-Q2 2027", "Audit community library access; establish adult digital outreach taskforce", "Parks, Forestry & Recreation"],
        ["Phase II: Pathway Rollout", "Q3 2027", "Restructure catalog into 3-course micro-credentials with automated badges", "EduPro Platform Team"],
        ["Phase III: Senior Pilot", "Q4 2027", "Launch pilot digital literacy cohorts in 10 Toronto community recreation centers", "Municipal Community Centers"],
        ["Phase IV: Employer Network", "Q1-Q2 2028", "Integrate completion certificates into Toronto Youth Employment & Civil Service", "Workforce Development Council"]
    ]
    t2 = doc.add_table(rows=len(road_data) + 1, cols=4)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(road_headers):
        t2.rows[0].cells[i].text = h
        set_cell_margins(t2.rows[0].cells[i], top=50, bottom=50, left=70, right=70)
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="2E75B6"/>')
        t2.rows[0].cells[i]._tc.get_or_add_tcPr().append(shd)
        for p in t2.rows[0].cells[i].paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.name = 'Arial'
                run.font.size = Pt(8.5)
                run.font.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for r_idx, row in enumerate(road_data):
        r_cells = t2.rows[r_idx + 1].cells
        for c_idx, val in enumerate(row):
            r_cells[c_idx].text = val
            set_cell_margins(r_cells[c_idx], top=40, bottom=40, left=70, right=70)
            for p in r_cells[c_idx].paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx != 1 else WD_ALIGN_PARAGRAPH.CENTER
                for run in p.runs:
                    run.font.name = 'Arial'
                    run.font.size = Pt(8)

    p_sp2 = doc.add_paragraph()
    p_sp2.paragraph_format.space_before = Pt(10)

    # Sign-off
    add_p(
        "Submitted on behalf of the Educational Analytics Research Group for immediate administrative review.",
        bold_prefix="Concluding Note: "
    )

    print(f"Saving Executive Summary DOCX to {OUTPUT_DOCX}...")
    doc.save(OUTPUT_DOCX)
    print("DOCX generated successfully.")

def create_md_summary():
    content = """# EXECUTIVE POLICY BRIEFING

## Learner Demographics and Course Enrollment Behavior Analysis on the EduPro Platform
**Comprehensive Descriptive Intelligence and Strategic Roadmap for Municipal Stakeholders**

---

### Transmittal Information
* **TO:** General Manager, Parks, Forestry and Recreation, City of Toronto Government; Deputy Minister, Ontario Ministry of Colleges and Universities
* **FROM:** Educational Intelligence and Data Analytics Taskforce, Unified Mentor
* **DATE:** November 2026
* **SUBJECT:** Descriptive Learner Intelligence, Demographic Reach, and Catalog Performance Audit
* **CLASSIFICATION:** Official Public Sector Governance Briefing (Unrestricted Distribution)

---

### 1. Executive Transmittal and Mandate
This policy briefing provides empirical learner intelligence derived from the EduPro digital education platform to support evidence-based educational planning for the City of Toronto Government Parks, Forestry and Recreation division and partner provincial agencies. 

The investigation evaluates 10,000 verified enrollment transactions completed across 3,000 unique learners and 60 curricular offerings spanning 12 academic disciplines. The analysis focuses strictly on descriptive learner intelligence: evaluating demographic reach, course preferences, gender inclusivity, and behavioral engagement depth, deliberately excluding speculative monetization incentives or opaque predictive algorithms.

---

### 2. Executive Key Performance Indicators Scorecard

| Performance Metric | Observed Level | Strategic Policy Context |
| :--- | :---: | :--- |
| **Total Platform Enrollments** | **10,000** | Annual baseline public program uptake |
| **Registered Community Learners** | **3,000** | Distinct individuals participating in platform courses |
| **Average Courses / Learner** | **3.33** | Engagement density across the active user base |
| **Gender Participation Ratio (F/M)** | **1.03 : 1.00** | Exemplary parity: 5,078 females (50.8%) vs 4,922 males (49.2%) |
| **Core Demographic (26-35 Years)** | **47.99%** | Dominant segment of early-to-mid career working adults (4,799 enrollments) |
| **Collegiate Cohort (18-25 Years)** | **37.32%** | Substantial enrollment by higher education youth (3,732 enrollments) |
| **Secondary School Cohort (<18 Years)**| **14.69%** | Foundational learning youth cohort (1,469 enrollments) |
| **Adult Education Gap (36+ Years)** | **0.00%** | Acute exclusion: zero registered learners older than 35 years |
| **Tuition-Free Course Share** | **64.03%** | High sensitivity to public subsidy: 6,403 enrollments in free courses |
| **High-Demand Disciplines** | **Data Science (916), Finance (864)** | Technical workforce skills capture highest municipal demand |

---

### 3. Core Analytical Findings and Systemic Implications

#### A. The Adult Lifelong Learning Exclusion
A critical structural vulnerability in the current platform profile is the complete absence of participants older than 35. While the platform succeeds in attracting working professionals aged 26 to 35 (48.0 percent) and youth aged 18 to 25 (37.3 percent), it registers zero participation among mid-career workers, displaced laborers, and senior citizens. In the context of municipal continuing education, this finding signals that current digital course marketing operates through channels that do not reach mature community residents.

#### B. Exemplary Gender Equity Across Technical Fields
In stark contrast to traditional commercial e-learning portals that suffer from persistent male skews in computer science and finance, EduPro achieves remarkable gender balance. Female students represent 50.78 percent of total enrollments (5,078 courses) and participate equally across all technical categories. Rigorous Chi-Square independence testing confirms that gender does not restrict subject selection (p = 0.643) or curricular difficulty (p = 0.906).

#### C. Broad Curricular Demand Led by Data Science and Finance
Enrollments are distributed across all 12 academic disciplines without extreme neglect of any category. Data Science represents the highest single demand category (916 enrollments, 9.16 percent), followed by Finance (864 enrollments, 8.64 percent) and Web Development (844 enrollments, 8.44 percent). Even foundational categories such as Marketing and Programming attract over 800 enrollments each, demonstrating that municipal learners seek a comprehensive multi-disciplinary curriculum.

#### D. Youth Technical Acceleration
Conventional educational planning frequently presumes that adolescent learners (<18 years) require simplified introductory material. However, empirical evidence contradicts this assumption: 36.35 percent of enrollments among youth under 18 occur in Advanced courses (534 enrollments), exceeding Beginner modules (34.10 percent, 501 enrollments) and Intermediate courses (29.54 percent, 434 enrollments). Digital native youth leverage public platforms to rapidly accelerate their technical capabilities.

#### E. The Free Subsidy Onboarding Funnel
Nearly two-thirds of all course enrollments (64.03 percent) occur in tuition-free courses. Free courses function as an indispensable risk-free entry point for citizens testing new domains. Without subsidized free offerings, platform access would face severe participation declines, disproportionately impacting lower-income youth and job-seekers.

#### F. Bimodal Engagement and the Retention Gap
User activity follows a stark bimodal pattern: 54.00 percent of learners (1,620 individuals) complete exactly one course before disengaging, while a dedicated power user tier of 15.13 percent (454 learners taking 9 to 16 courses, with zero learners between 5 and 8 courses) generates 60.86 percent of all platform transactions (6,086 enrollments). The top 20 percent of learners generate 66.52 percent of all transactions (discrete Gini = 0.5459), revealing an acute retention drop-off after initial onboarding.

#### G. Longitudinal Seasonality and Operational Timing
Platform activity demonstrates steady baseline operations (averaging 833 enrollments monthly) with distinct seasonal peaks in June (899 enrollments, summer student onboarding) and September (870 enrollments, autumn workforce retraining). Day-of-week participation concentrates heavily from Tuesday through Thursday (led by Thursday with 1,488 enrollments) and Sunday (1,448 enrollments). Operational support, mentor availability, and marketing spend should be synchronized with these peak windows.

#### H. Actionable Interventions for Portfolio Outliers
Disaggregation of individual course enrollments reveals clear top-performing hero courses and lagging review candidates requiring immediate administrative action. Hero courses (such as Data Analysis with Python with 196 enrollments, Social Media Strategy with 194, and Statistical Analysis with 192) require expansion into advanced capstone cohorts and corporate co-op tracks. Conversely, lagging courses (such as Data Encryption with 150 enrollments, Java Programming with 149, and SEO for E-commerce with 140) require curricular modernization (Java 21, cloud cryptography) and consolidation into broader digital marketing gateway tracks.

---

### 4. Strategic Policy Directives and Resource Allocation

1. **Directive 1: Establish Community-Based Adult and Senior Onboarding Hubs**  
   The City of Toronto Government Parks, Forestry and Recreation division should establish in-person and hybrid learning hubs at civic community centers, public libraries, and senior service facilities. Course introductory modules should be embedded in municipal recreation guides and senior programs to onboard learners aged 36 to 65+ in foundational computer literacy, cyber safety, and digital financial management.

2. **Directive 2: Preserve Fully Subsidized Gateway Courses**  
   Municipal and provincial stakeholders must preserve full public funding subsidies for introductory gateway courses across high-demand domains (Data Science, Cybersecurity, Web Development). These subsidized modules should be designated as civic public goods, ensuring that low-income residents maintain barrier-free access to career transition pathways.

3. **Directive 3: Implement Modular 3-Course Micro-Credential Pathways**  
   To address the 54 percent single-course drop-off rate, platform administrators should restructure standalone courses into structured 3-course micro-credential tracks (e.g. Civic Data Literacy, Web Engineering Essentials, Sustainable Small Business Finance). Learners completing individual courses should receive automated municipal completion certificates and personalized recommendations for the next progressive module.

4. **Directive 4: Formalize Employer and Civil Service Credential Recognition**  
   The City of Toronto should partner with local technology, financial, and public sector employers to formally recognize EduPro course completions and micro-credentials as qualifying prerequisites for municipal internships, junior technical apprenticeships, and civil service workforce programs.

5. **Directive 5: Synchronize Program Intake with Summer and Fall Seasonal Windows**  
   Municipal intake marketing and digital campaigns should be synchronized with observed seasonal surges, deploying major onboarding campaigns in late May (ahead of June peak) and late August (ahead of September surge). Technical support and live mentor office hours should be weighted toward peak study days (Tuesdays, Thursdays, and Sundays).

6. **Directive 6: Course Portfolio Modernization and Hero Scaling**  
   Allocate curriculum renewal funding toward modernizing lagging review candidate courses (upgrading Java Programming to cloud services, rebranding Data Encryption toward applied cyber defense) while establishing advanced specialized credentials for hero modules (Data Analysis with Python, Statistical Analysis).

---

### 5. Implementation Roadmap and Milestones

| Phase | Target Window | Core Milestone | Responsible Department |
| :--- | :---: | :--- | :--- |
| **Phase I: Alignment** | Q1-Q2 2027 | Audit community library access; establish adult digital outreach taskforce | Parks, Forestry & Recreation |
| **Phase II: Pathway Rollout** | Q3 2027 | Restructure catalog into 3-course micro-credentials with automated badges | EduPro Platform Team |
| **Phase III: Senior Pilot** | Q4 2027 | Launch pilot digital literacy cohorts in 10 Toronto community recreation centers | Municipal Community Centers |
| **Phase IV: Employer Network** | Q1-Q2 2028 | Integrate completion certificates into Toronto Youth Employment & Civil Service | Workforce Development Council |

---

*Submitted on behalf of the Educational Analytics Research Group for immediate administrative review.*
"""
    with open(OUTPUT_MD, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Saving Executive Summary Markdown to {OUTPUT_MD}...")

def main():
    create_docx_summary()
    create_md_summary()

if __name__ == '__main__':
    main()
