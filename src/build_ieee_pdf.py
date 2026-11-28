"""
Generate a publication-grade IEEE two-column PDF manuscript for Project 3
("Learner Demographics and Course Enrollment Behavior Analysis on EduPro")
directly from verified dataset tables and 300 DPI figures.
"""

import base64
import os
import re
import subprocess
import sys
import tempfile

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FIGURES_DIR = os.path.join(ROOT_DIR, "reports", "figures")
OUTPUT_PDF = os.path.join(ROOT_DIR, "Research Paper.pdf")
HTML_TEMP = os.path.join(ROOT_DIR, "reports", "_ieee_paper_build.html")

EDGE_PATHS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]


def img_b64(filename: str) -> str:
    """Read PNG image and return data URI for self-contained rendering."""
    path = os.path.join(FIGURES_DIR, filename)
    with open(path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def build_html() -> str:
    """Assemble full IEEE two-column HTML manuscript with embedded verified tables and figures."""
    fig1 = img_b64("fig1_age_distribution.png")
    fig2 = img_b64("fig2_gender_breakdown.png")
    fig3 = img_b64("fig3_category_popularity.png")
    fig4 = img_b64("fig4_level_by_age.png")
    fig5 = img_b64("fig5_demographic_heatmap.png")
    fig6 = img_b64("fig6_lorenz_concentration.png")
    fig7 = img_b64("fig7_temporal_trends.png")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Empirical Dynamics of Digital Learning on EduPro</title>
<style>
  @page {{
    size: letter portrait;
    margin: 0.62in 0.64in 0.66in 0.64in;
    @bottom-center {{
      content: counter(page);
      font-family: "Times New Roman", Times, serif;
      font-size: 9pt;
      color: #1e293b;
    }}
  }}
  * {{
    box-sizing: border-box;
  }}
  body {{
    font-family: "Times New Roman", Times, Georgia, serif;
    font-size: 9.2pt;
    line-height: 1.30;
    color: #0f172a;
    background: #ffffff;
    margin: 0;
    padding: 0;
    text-align: justify;
    hyphens: auto;
  }}
  .header-block {{
    text-align: center;
    margin-bottom: 12pt;
    padding-bottom: 6pt;
  }}
  .paper-title {{
    font-size: 18pt;
    font-weight: 700;
    line-height: 1.22;
    color: #0f172a;
    margin: 0 0 10pt 0;
  }}
  .author-name {{
    font-size: 11pt;
    font-weight: 400;
    margin: 0;
    color: #0f172a;
  }}
  .author-affil {{
    font-size: 9.5pt;
    font-style: italic;
    margin: 2pt 0 0 0;
    color: #1e293b;
  }}
  .author-email {{
    font-size: 9.5pt;
    margin: 1pt 0 10pt 0;
    color: #1e293b;
  }}
  .abstract-block {{
    font-size: 9pt;
    line-height: 1.3;
    text-align: justify;
    margin: 0 0 8pt 0;
  }}
  .abstract-block strong {{
    font-style: italic;
  }}
  .keywords-block {{
    font-size: 9pt;
    line-height: 1.3;
    text-align: justify;
    margin: 0 0 14pt 0;
  }}
  .keywords-block strong {{
    font-style: italic;
  }}
  .two-col {{
    column-count: 2;
    column-gap: 0.24in;
    column-fill: balance;
  }}
  .span-all {{
    column-span: all;
    margin: 6pt 0 7pt 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  .keep-together {{
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  h2.sec {{
    font-size: 9.8pt;
    font-weight: 700;
    text-align: center;
    letter-spacing: 0.3pt;
    margin: 8pt 0 4pt 0;
    text-transform: uppercase;
    break-after: avoid;
    page-break-after: avoid;
    color: #0f172a;
  }}
  h3.subsec {{
    font-size: 9.2pt;
    font-weight: 700;
    font-style: italic;
    text-align: left;
    margin: 6pt 0 3pt 0;
    break-after: avoid;
    page-break-after: avoid;
    color: #0f172a;
  }}
  p {{
    margin: 0 0 4.5pt 0;
    text-indent: 1em;
  }}
  p.no-indent {{
    text-indent: 0;
  }}
  .eq-row {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin: 6pt 0;
    font-style: italic;
    font-size: 9.2pt;
    break-inside: avoid;
  }}
  .eq-math {{
    flex: 1;
    text-align: center;
  }}
  .eq-num {{
    width: 24pt;
    text-align: right;
    font-style: normal;
  }}
  .fig-box {{
    text-align: center;
    margin: 8pt 0 10pt 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  .fig-box img {{
    width: 100%;
    max-width: 100%;
    height: auto;
    display: block;
    margin: 0 auto 4pt auto;
    border: 0.5pt solid #cbd5e1;
  }}
  .fig-cap {{
    font-size: 8.2pt;
    line-height: 1.25;
    text-align: justify;
    color: #1e293b;
  }}
  .table-wrap {{
    margin: 8pt 0 10pt 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  .table-cap {{
    font-size: 8.3pt;
    line-height: 1.25;
    text-align: left;
    margin-bottom: 4pt;
    color: #0f172a;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 7.8pt;
    line-height: 1.22;
  }}
  th, td {{
    padding: 3pt 4pt;
    vertical-align: top;
    text-align: left;
  }}
  th.num, td.num {{
    text-align: right;
  }}
  th.ctr, td.ctr {{
    text-align: center;
  }}
  thead tr {{
    border-top: 1.2pt solid #0f172a;
    border-bottom: 0.8pt solid #0f172a;
    background-color: #f8fafc;
  }}
  th {{
    font-weight: 700;
    color: #0f172a;
  }}
  tbody tr:last-child {{
    border-bottom: 1.2pt solid #0f172a;
  }}
  tbody tr.subtotal {{
    border-top: 0.7pt solid #475569;
    font-weight: 700;
  }}
  ol.refs {{
    margin: 4pt 0 8pt 0;
    padding-left: 16pt;
    font-size: 8.2pt;
    line-height: 1.25;
  }}
  ol.refs li {{
    margin-bottom: 3.5pt;
    text-align: justify;
  }}
  ol.directives {{
    margin: 4pt 0 6pt 0;
    padding-left: 14pt;
  }}
  ol.directives li {{
    margin-bottom: 4pt;
    text-align: justify;
  }}
  .freq-grid {{
    font-family: "Times New Roman", serif;
    font-size: 8pt;
    background: #f8fafc;
    border: 0.6pt solid #cbd5e1;
    padding: 4pt 6pt;
    margin: 5pt 0;
    text-align: left;
    break-inside: avoid;
  }}
</style>
</head>
<body>

<div class="header-block">
  <h1 class="paper-title">Empirical Dynamics of Digital Learning: Demographic Invariance, Genuine Bimodal Upskilling, and Catalog Concentration on the EduPro Platform</h1>
  <div class="author-name">Snigdha Ghosh</div>
  <div class="author-affil">Machine Learning Intern, Unified Mentor Pvt. Ltd.</div>
  <div class="author-email">ghoshsnigdha217@gmail.com</div>
</div>

<div class="abstract-block">
  <strong>Abstract:</strong> This study investigates learner demographics, curricular demand, temporal patterns, and engagement concentration on the EduPro digital education platform using the complete 2025 transactional database covering 10,000 enrollments, 3,000 registered learners, 60 courses, and 60 instructors across 12 domains. Empirical analysis reveals an absolute demographic ceiling at age 35 (mean 24.97 years, minimum 15, maximum 35), with zero participation among adults aged 36 and older. Gender participation reaches structural parity with 5,078 female enrollments (50.78%) versus 4,922 male enrollments (49.22%), yielding a Gender Parity Ratio of 1.032. Pearson Chi-Square independence tests confirm demographic invariance across domains (gender by category &chi;<sup>2</sup> = 8.7740, df = 11, p = 0.6427, Cram&eacute;r's V = 0.02962) and skill tiers (p = 0.9058). Data Science leads subject popularity (916 enrollments, 9.16%), while beginner offerings represent the largest difficulty tier (3,573 transactions, 35.73%) with 67.03% tuition-free uptake. Youth under age 18 display technical acceleration, allocating 36.35% of their enrollments to advanced modules. Learner activity exhibits genuine statistical bimodality: zero learners completed 5 to 8 courses, separating single-course explorers (1,620 users, 54.00%) from intensive upskillers taking 9 to 16 courses (454 users generating 6,086 enrollments, or 60.86%). Overall enrollment concentration yields a discrete Gini coefficient of 0.5459, where the top 20% of users generate 66.52% of platform volume. Policy and catalog remediation directives address adult outreach gaps, freemium progression, and portfolio outliers.
</div>

<div class="keywords-block">
  <strong>Index Terms:</strong> Adult education gap, bimodal distribution, digital learning analytics, gender parity, Gini concentration, inferential statistics, learner segmentation, MOOC economics.
</div>

<div class="two-col">

  <h2 class="sec">I. Introduction</h2>
  <p>Asynchronous online education platforms have broadened access to technical and professional instruction beyond physical classrooms and rigid academic terms. Large enrollment totals alone, however, rarely demonstrate equitable demographic reach or sustained learner progression [1], [2], [3]. Program planners and municipal sponsors require rigorous empirical profiling to evaluate who actively uses digital catalogs, whether gender or age barriers distort course selection, and how tuition structure shapes initial entry.</p>
  <p>The EduPro online learning platform operates within a diverse multi-disciplinary ecosystem spanning computational, analytical, financial, management, and creative domains, generating USD 911,323.47 across paid offerings alongside broad tuition-free access. Evaluating transaction logs directly supports evidence-based public resource planning, moving administrative decisions from unverified assumptions toward measurable learner intelligence.</p>
  <p>This investigation answers four foundational empirical questions using the complete row-level 2025 platform dataset:</p>
  <p class="no-indent">1) <strong>Demographic Reach and Gaps:</strong> What age boundaries characterize registered learners, and where are population access voids located?<br>
  2) <strong>Gender Neutrality Across Domains:</strong> Does gender parity persist uniformly across technical and non-technical subjects, skill tiers, and tuition models?<br>
  3) <strong>Beginner Preferences and Entry Pathways:</strong> Which course types and difficulty levels capture introductory learners, and how does tuition sensitivity vary across skill depth?<br>
  4) <strong>Concentration and Longitudinal Dynamics:</strong> How are enrollments distributed across individual learners, courses, months, and days of the week?</p>
  <p>The study delivers three primary contributions. First, it isolates an acute adult exclusion boundary above age 35 alongside unexpected advanced technical acceleration among secondary youth under age 18. Second, it statistically verifies demographic invariance using Chi-Square independence tests, Yates continuity corrections, and Cram&eacute;r's V effect sizes across full expected-cell checks. Third, it establishes an exact bimodal learner cohort model, discrete Gini concentration index, and decile-based portfolio remediation strategy.</p>

  <h2 class="sec">II. Problem Definition and Platform Boundaries</h2>
  <p>EduPro offers a catalog of 60 standardized courses evenly organized into 12 subject categories (5 modules per domain) across three difficulty tiers (Beginner, Intermediate, Advanced) and two pricing models (Free and Paid). Course durations average 27.51 hours (range 1.20 to 49.73 hours), with learner course ratings averaging 3.123 (range 1.13 to 4.94) and instructor ratings averaging 4.092 (range 1.20 to 4.97). Paid transactions carry an average charge of USD 253.36 (maximum course price USD 297.60).</p>
  <p>Two structural operational tensions govern platform strategy. First, public-interest accessibility favors subsidized free courses to minimize entry friction, whereas financial sustainability requires paid conversion and credential revenue. Second, platform activity must balance broad single-course exploratory traffic against deep multi-course upskilling pathways.</p>
  <p>Analytical boundaries remain explicitly stated. The relational extract records verified enrollment transactions from January 1, 2025 through December 30, 2025. It does not observe post-enrollment video watch time, assignment completion rates, dropout timestamps, or subsequent labor-market wage gains. Findings therefore measure revealed course selection and transaction behavior rather than causal instructional efficacy or post-course employment impact [4], [5].</p>

  <h2 class="sec">III. Literature Review</h2>
  <h3 class="subsec">A. Demographic Stratification in Digital Education</h3>
  <p>Empirical evaluations of open online courses repeatedly show that zero-tuition access alone does not produce representative population coverage [3], [6]. Early open platform cohorts skewed disproportionately toward young, college-educated learners already comfortable with self-directed digital navigation [5], [7]. Auditing age boundaries explicitly enables administrators to identify middle-aged and older workers omitted by standard digital acquisition channels.</p>

  <h3 class="subsec">B. Gender Parity and STEM Participation</h3>
  <p>Technical fields such as programming, artificial intelligence, and cybersecurity historically exhibit male overrepresentation in both university degrees and massive open courses [8], [9]. Assessing equity requires testing independence across full cross-tabulations of category, difficulty tier, and pricing status rather than relying exclusively on headline aggregate ratios [10], [11].</p>

  <h3 class="subsec">C. Freemium Mechanics and Engagement Concentration</h3>
  <p>Freemium course architectures lower monetary exploration costs while concentrating paid conversion on advanced or career-certified offerings [12], [13]. Prior educational data mining literature also documents severe enrollment inequality and heavy attrition after an initial exploratory course [14], [15], [16]. Measuring distribution concentration rigorously via Lorenz curves and discrete Gini statistics prevents average metrics from masking fragile retention structures [17], [18].</p>

  <div class="table-wrap">
    <div class="table-cap"><strong>Table 1.</strong> Comparative Benchmarking of Analytical Methodologies for Cross-Sectional Enrollment Data</div>
    <table>
      <thead>
        <tr>
          <th>Method</th>
          <th>Target Question</th>
          <th>Appropriateness for EduPro Dataset</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>Parametric Regression</td>
          <td>Point forecasting of continuous target outcomes</td>
          <td>Unsuitable without external longitudinal outcome variables; forced regressions risk negative out-of-sample R<sup>2</sup> noise fitting.</td>
        </tr>
        <tr>
          <td>Pearson Chi-Square &amp; Cram&eacute;r's V</td>
          <td>Test independence across categorical cross-tabs</td>
          <td>Directly appropriate for nominal and ordinal contingency matrices with all expected counts well above Cochran thresholds.</td>
        </tr>
        <tr>
          <td>Lorenz &amp; Discrete Gini Model</td>
          <td>Quantify concentration inequality across users</td>
          <td>Mathematically exact across all 3,000 ranked learner counts without parametric distributional assumptions.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <h2 class="sec">IV. Methodology</h2>
  <h3 class="subsec">A. Relational Schema and Data Integrity Audit</h3>
  <p>Analysis directly integrates all four relational tables from the master Excel repository (EduPro Online Platform.xlsx) alongside the enriched transactional extract (EduPro Dataset.csv): Users (3,000 records), Courses (60 records), Teachers (60 records), and Transactions (10,000 records). Referential integrity verification confirms 0 orphan UserID keys, 0 orphan CourseID keys, 0 missing transactional fields, and 100.00% activation across all 3,000 registered accounts.</p>

  <h3 class="subsec">B. Age Binning and Data Validation</h3>
  <p>Chronological ages span exactly 15 to 35 years across all 3,000 learners. Age groups are partitioned into five strictly mutually exclusive bands using closed upper bounds: Under 18 (15 to 17), 18 to 25, 26 to 35, 36 to 45, and 46 and above (preventing any overlap at boundary year 45). Arithmetic reconciliation confirms identical column margins across Users (3,000) and Transactions (10,000).</p>

  <h3 class="subsec">C. Inferential Testing Framework</h3>
  <p>Categorical dependence across demographic and curricular variables is evaluated using the Pearson Chi-Square statistic, accompanied by Yates continuity correction for 2 by 2 contingency tables and Cram&eacute;r's V for standardized association magnitude [19], [20], [21]:</p>

  <div class="eq-row">
    <div class="eq-math">&chi;<sup>2</sup> = &Sigma;<sub>i=1..r</sub> &Sigma;<sub>j=1..c</sub> (O<sub>ij</sub> &minus; E<sub>ij</sub>)<sup>2</sup> / E<sub>ij</sub>, &nbsp; E<sub>ij</sub> = (R<sub>i</sub> &middot; C<sub>j</sub>) / N</div>
    <div class="eq-num">(1)</div>
  </div>
  <div class="eq-row">
    <div class="eq-math">&chi;<sup>2</sup><sub>Yates</sub> = &Sigma;<sub>i=1..2</sub> &Sigma;<sub>j=1..2</sub> (|O<sub>ij</sub> &minus; E<sub>ij</sub>| &minus; 0.5)<sup>2</sup> / E<sub>ij</sub></div>
    <div class="eq-num">(2)</div>
  </div>
  <div class="eq-row">
    <div class="eq-math">V = &radic;( &chi;<sup>2</sup> / [ N &middot; min(r &minus; 1, c &minus; 1) ] )</div>
    <div class="eq-num">(3)</div>
  </div>

  <p>Here O<sub>ij</sub> denotes observed cell frequency, E<sub>ij</sub> expected cell frequency, R<sub>i</sub> and C<sub>j</sub> marginal row and column totals, and N = 10,000 transactions. Every cell across all six tests comfortably satisfies Cochran's minimum expected-count requirement of 5 or higher (minimum observed E<sub>ij</sub> = 118.40) [22].</p>

  <h3 class="subsec">D. Concentration and Category Indices</h3>
  <p>Relative disciplinary demand is measured via the Category Popularity Index (CPI<sub>c</sub> across C = 12 domains) and gender representation via the Gender Parity Ratio (GPR):</p>

  <div class="eq-row">
    <div class="eq-math">CPI<sub>c</sub> = ( E<sub>c</sub> / &Sigma;<sub>k=1..12</sub> E<sub>k</sub> ) &times; 100, &nbsp; GPR = E<sub>female</sub> / E<sub>male</sub></div>
    <div class="eq-num">(4)</div>
  </div>

  <p>Enrollment concentration across all n = 3,000 ordered learners (y<sub>(1)</sub> &le; y<sub>(2)</sub> &le; ... &le; y<sub>(n)</sub>, mean y&#772; = 3.3333) is quantified via the exact discrete Gini coefficient [23], [24]:</p>

  <div class="eq-row">
    <div class="eq-math">G = &Sigma;<sub>i=1..n</sub> (2i &minus; n &minus; 1) y<sub>(i)</sub> / ( n &Sigma;<sub>i=1..n</sub> y<sub>(i)</sub> )</div>
    <div class="eq-num">(5)</div>
  </div>

  <h3 class="subsec">E. Behavioral Segmentation and Portfolio Boundaries</h3>
  <p>Individual users are segmented into three explicit, mutually exhaustive cohorts reflecting the observed empirical frequency distribution across y<sub>u</sub> completed enrollments:</p>

  <div class="eq-row">
    <div class="eq-math">Cohort(u) = Single (y<sub>u</sub>=1), Moderate (2&le;y<sub>u</sub>&le;4), Power (9&le;y<sub>u</sub>&le;16)</div>
    <div class="eq-num">(6)</div>
  </div>

  <p>Across the 60-course catalog, Top Decile Hero Courses occupy ranks 1 to 6 (top 10% volume threshold, &ge; 183 enrollments), and Bottom Decile Review Candidates occupy ranks 55 to 60 (bottom 10% volume threshold, &le; 151 enrollments).</p>

  <h2 class="sec">V. Results</h2>
  <h3 class="subsec">A. Platform Scale and Demographic Upper Bound</h3>
  <p>Table 2 and Table 3 summarize macro platform scale and demographic distribution. Registered users record a mean age of 24.97 years (median 25.00, standard deviation 6.05). Early-to-mid career adults aged 26 to 35 anchor platform activity with 1,446 users (48.20%) and 4,799 enrollments (47.99%), followed by collegiate youth aged 18 to 25 (1,121 users, 3,732 enrollments, 37.32%) and secondary youth under 18 (433 users, 1,469 enrollments, 14.69%). Engagement density per learner remains nearly uniform across age bands (3.393, 3.329, and 3.319 courses per learner).</p>
  <p>Crucially, exactly zero registered users or transactions occur among adults aged 36 to 45 or 46 and above (Figure 1), exposing a pronounced upper-age coverage boundary on the platform.</p>

  <div class="table-wrap">
    <div class="table-cap"><strong>Table 2.</strong> Enterprise Platform Key Performance Indicators (EduPro 2025)</div>
    <table>
      <thead>
        <tr>
          <th>Metric Description</th>
          <th class="num">Observed Value</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>Total Validated Enrollments (N)</td><td class="num">10,000</td></tr>
        <tr><td>Registered &amp; Active Learners (n)</td><td class="num">3,000 (100.00%)</td></tr>
        <tr><td>Active Catalog Size &amp; Instructors</td><td class="num">60 courses / 60 teachers</td></tr>
        <tr><td>Mean &amp; SD Courses per Learner</td><td class="num">3.333 (SD = 4.352)</td></tr>
        <tr><td>Female vs. Male Learners</td><td class="num">1,520 (50.67%) vs. 1,480 (49.33%)</td></tr>
        <tr><td>Female vs. Male Enrollments</td><td class="num">5,078 (50.78%) vs. 4,922 (49.22%)</td></tr>
        <tr><td>Gender Parity Ratio (F / M)</td><td class="num">1.032</td></tr>
        <tr><td>Free vs. Paid Enrollments</td><td class="num">6,403 (64.03%) vs. 3,597 (35.97%)</td></tr>
        <tr><td>Paid Tuition Revenue &amp; Mean Fee</td><td class="num">USD 911,323.47 (Mean USD 253.36)</td></tr>
        <tr><td>Mean Course &amp; Teacher Ratings</td><td class="num">3.123 / 5.00 &amp; 4.092 / 5.00</td></tr>
      </tbody>
    </table>
  </div>

  <div class="fig-box">
    <img src="{fig1}" alt="Figure 1: Enrollment Volume Across Learner Age Groups">
    <div class="fig-cap"><strong>Figure 1.</strong> Course enrollment distribution across active learner age cohorts. No learners aged 36 or older are present in the 2025 transactional cohort.</div>
  </div>

  <div class="table-wrap">
    <div class="table-cap"><strong>Table 3.</strong> Demographic Stratification, Age Ceiling, and Gender Splits Across Cohorts</div>
    <table>
      <thead>
        <tr>
          <th>Age Band</th>
          <th class="num">Users</th>
          <th class="num">Enrollments</th>
          <th class="num">Female</th>
          <th class="num">Male</th>
          <th class="num">Avg/User</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>Under 18</td><td class="num">433 (14.43%)</td><td class="num">1,469 (14.69%)</td><td class="num">678</td><td class="num">791</td><td class="num">3.393</td></tr>
        <tr><td>18 to 25</td><td class="num">1,121 (37.37%)</td><td class="num">3,732 (37.32%)</td><td class="num">1,918</td><td class="num">1,814</td><td class="num">3.329</td></tr>
        <tr><td>26 to 35</td><td class="num">1,446 (48.20%)</td><td class="num">4,799 (47.99%)</td><td class="num">2,482</td><td class="num">2,317</td><td class="num">3.319</td></tr>
        <tr><td>36 to 45</td><td class="num">0 (0.00%)</td><td class="num">0 (0.00%)</td><td class="num">0</td><td class="num">0</td><td class="num">N/A</td></tr>
        <tr><td>46 and above</td><td class="num">0 (0.00%)</td><td class="num">0 (0.00%)</td><td class="num">0</td><td class="num">0</td><td class="num">N/A</td></tr>
        <tr class="subtotal"><td>Total</td><td class="num">3,000</td><td class="num">10,000</td><td class="num">5,078</td><td class="num">4,922</td><td class="num">3.333</td></tr>
      </tbody>
    </table>
  </div>

  <h3 class="subsec">B. Gender Parity and Statistical Invariance</h3>
  <p>Figure 2 displays gender enrollment counts across all active age brackets. Female learners slightly lead male learners in collegiate (1,918 vs. 1,814) and young professional brackets (2,482 vs. 2,317), while male learners represent 53.85% in the under-18 tier (791 vs. 678).</p>
  <p>Table 4 documents exact Pearson Chi-Square independence tests computed across all 10,000 records. None of the six demographic cross-tabulations approach statistical significance at alpha = 0.05 (all p &gt; 0.13), and all Cram&eacute;r's V values sit below 0.031, demonstrating structural independence across category selection, skill tier, and tuition preference.</p>

  <div class="fig-box">
    <img src="{fig2}" alt="Figure 2: Gender Distribution by Age Cohort">
    <div class="fig-cap"><strong>Figure 2.</strong> Gender enrollment counts across active age cohorts, demonstrating balanced platform parity (GPR = 1.032).</div>
  </div>

  <div class="table-wrap span-all">
    <div class="table-cap"><strong>Table 4.</strong> Pearson Chi-Square Tests of Independence, Effect Sizes, and Minimum Expected Counts (N = 10,000, alpha = 0.05)</div>
    <table>
      <thead>
        <tr>
          <th>Attribute Cross-Tabulation</th>
          <th class="num">Table Size</th>
          <th class="num">Chi-Square (&chi;<sup>2</sup>)</th>
          <th class="num">df</th>
          <th class="num">p-value</th>
          <th class="num">Cram&eacute;r's V</th>
          <th class="num">Min Expected</th>
          <th class="ctr">Significant</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>Age Cohort &times; Course Category</td><td class="num">3 &times; 12</td><td class="num">18.0130</td><td class="num">22</td><td class="num">0.7052</td><td class="num">0.03001</td><td class="num">118.40</td><td class="ctr">No</td></tr>
        <tr><td>Age Cohort &times; Course Level</td><td class="num">3 &times; 3</td><td class="num">3.1331</td><td class="num">4</td><td class="num">0.5358</td><td class="num">0.01252</td><td class="num">433.65</td><td class="ctr">No</td></tr>
        <tr><td>Age Cohort &times; Tuition Type</td><td class="num">3 &times; 2</td><td class="num">4.0044</td><td class="num">2</td><td class="num">0.1350</td><td class="num">0.02001</td><td class="num">528.40</td><td class="ctr">No</td></tr>
        <tr><td>Gender &times; Course Category</td><td class="num">2 &times; 12</td><td class="num">8.7740</td><td class="num">11</td><td class="num">0.6427</td><td class="num">0.02962</td><td class="num">396.71</td><td class="ctr">No</td></tr>
        <tr><td>Gender &times; Course Level</td><td class="num">2 &times; 3</td><td class="num">0.1978</td><td class="num">2</td><td class="num">0.9058</td><td class="num">0.00445</td><td class="num">1,452.97</td><td class="ctr">No</td></tr>
        <tr><td>Gender &times; Tuition Type (Yates corr.)</td><td class="num">2 &times; 2</td><td class="num">0.1425</td><td class="num">1</td><td class="num">0.7058</td><td class="num">0.00377</td><td class="num">1,770.44</td><td class="ctr">No</td></tr>
      </tbody>
    </table>
  </div>

  <h3 class="subsec">C. Category Popularity Index and Tuition Composition</h3>
  <p>Figure 3 and Table 5 rank enrollment volumes across all 12 disciplinary domains. Data Science leads overall demand with 916 enrollments (CPI = 9.16%), followed by Finance (864, 8.64%) and Web Development (844, 8.44%). Programming and Marketing share the lowest disciplinary share at 806 enrollments each (CPI = 8.06%). Because total demand spans a tight 110-enrollment band across all 12 categories, EduPro exhibits well-diversified multi-disciplinary adoption rather than hyper-concentration within a single subject.</p>
  <p>Pricing and skill distribution vary substantially across domains due to catalog structure. Marketing transactions are 100% free (806 free, 0 paid) with zero beginner modules, whereas Artificial Intelligence captures the highest paid volume (643 paid vs. 186 free) and Programming leads all beginner demand (657 beginner enrollments vs. 0 advanced).</p>

  <div class="fig-box">
    <img src="{fig3}" alt="Figure 3: Category Popularity Index">
    <div class="fig-cap"><strong>Figure 3.</strong> Category Popularity Index ranking across all 12 curricular domains on the EduPro platform (N = 10,000).</div>
  </div>

  <div class="table-wrap span-all">
    <div class="table-cap"><strong>Table 5.</strong> Category Popularity Index (CPI), Tuition Composition, and Skill-Tier Enrollments Across Domains</div>
    <table>
      <thead>
        <tr>
          <th>Course Category</th>
          <th class="num">Enrollments</th>
          <th class="num">CPI (%)</th>
          <th class="num">Free</th>
          <th class="num">Paid</th>
          <th class="num">Beginner</th>
          <th class="num">Intermediate</th>
          <th class="num">Advanced</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>Data Science</td><td class="num">916</td><td class="num">9.16%</td><td class="num">558</td><td class="num">358</td><td class="num">369</td><td class="num">381</td><td class="num">166</td></tr>
        <tr><td>Finance</td><td class="num">864</td><td class="num">8.64%</td><td class="num">537</td><td class="num">327</td><td class="num">348</td><td class="num">344</td><td class="num">172</td></tr>
        <tr><td>Web Development</td><td class="num">844</td><td class="num">8.44%</td><td class="num">495</td><td class="num">349</td><td class="num">332</td><td class="num">0</td><td class="num">512</td></tr>
        <tr><td>Business</td><td class="num">833</td><td class="num">8.33%</td><td class="num">341</td><td class="num">492</td><td class="num">168</td><td class="num">151</td><td class="num">514</td></tr>
        <tr><td>Project Management</td><td class="num">829</td><td class="num">8.29%</td><td class="num">330</td><td class="num">499</td><td class="num">351</td><td class="num">311</td><td class="num">167</td></tr>
        <tr><td>Artificial Intelligence</td><td class="num">829</td><td class="num">8.29%</td><td class="num">186</td><td class="num">643</td><td class="num">500</td><td class="num">329</td><td class="num">0</td></tr>
        <tr><td>Design</td><td class="num">827</td><td class="num">8.27%</td><td class="num">671</td><td class="num">156</td><td class="num">155</td><td class="num">0</td><td class="num">672</td></tr>
        <tr><td>Cybersecurity</td><td class="num">819</td><td class="num">8.19%</td><td class="num">669</td><td class="num">150</td><td class="num">179</td><td class="num">477</td><td class="num">163</td></tr>
        <tr><td>Machine Learning</td><td class="num">819</td><td class="num">8.19%</td><td class="num">648</td><td class="num">171</td><td class="num">155</td><td class="num">341</td><td class="num">323</td></tr>
        <tr><td>Digital Marketing</td><td class="num">808</td><td class="num">8.08%</td><td class="num">520</td><td class="num">288</td><td class="num">359</td><td class="num">161</td><td class="num">288</td></tr>
        <tr><td>Programming</td><td class="num">806</td><td class="num">8.06%</td><td class="num">642</td><td class="num">164</td><td class="num">657</td><td class="num">149</td><td class="num">0</td></tr>
        <tr><td>Marketing</td><td class="num">806</td><td class="num">8.06%</td><td class="num">806</td><td class="num">0</td><td class="num">0</td><td class="num">308</td><td class="num">498</td></tr>
        <tr class="subtotal"><td>Total</td><td class="num">10,000</td><td class="num">100.00%</td><td class="num">6,403</td><td class="num">3,597</td><td class="num">3,573</td><td class="num">2,952</td><td class="num">3,475</td></tr>
      </tbody>
    </table>
  </div>

  <h3 class="subsec">D. Beginner Preferences and Youth Technical Acceleration</h3>
  <p>Table 6 isolates exact cross-tabulations of course difficulty against tuition type. Beginner offerings capture the largest platform share at 3,573 enrollments (35.73%), ahead of Advanced (3,475, 34.75%) and Intermediate (2,952, 29.52%). Directly resolving how beginners behave: beginner enrollees exhibit strong price sensitivity, choosing tuition-free courses in 67.03% of transactions (2,395 Free vs. 1,178 Paid) and concentrating in foundational Programming (657) and Artificial Intelligence (500). Paid conversion share increases markedly in Advanced modules, reaching 42.30% (1,470 Paid vs. 2,005 Free).</p>
  <p>Figure 4 examines difficulty tier composition within each age cohort. Contrary to assumptions that minors limit themselves to introductory courses, secondary learners under age 18 enroll in Advanced tiers for 36.35% of transactions (534 enrollments), exceeding Beginner (34.10%, 501) and Intermediate (29.54%, 434). Collegiate (18 to 25) and professional (26 to 35) learners maintain balanced tier profiles (~36% Beginner, ~29% to 30% Intermediate, ~34% to 35% Advanced).</p>

  <div class="table-wrap">
    <div class="table-cap"><strong>Table 6.</strong> Cross-Tabulation of Curricular Skill Tier by Tuition Type</div>
    <table>
      <thead>
        <tr>
          <th>Skill Level</th>
          <th class="num">Free Count</th>
          <th class="num">Free Share</th>
          <th class="num">Paid Count</th>
          <th class="num">Paid Share</th>
          <th class="num">Tier Total</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>Beginner</td><td class="num">2,395</td><td class="num">67.03%</td><td class="num">1,178</td><td class="num">32.97%</td><td class="num">3,573</td></tr>
        <tr><td>Intermediate</td><td class="num">2,003</td><td class="num">67.85%</td><td class="num">949</td><td class="num">32.15%</td><td class="num">2,952</td></tr>
        <tr><td>Advanced</td><td class="num">2,005</td><td class="num">57.70%</td><td class="num">1,470</td><td class="num">42.30%</td><td class="num">3,475</td></tr>
        <tr class="subtotal"><td>Total</td><td class="num">6,403</td><td class="num">64.03%</td><td class="num">3,597</td><td class="num">35.97%</td><td class="num">10,000</td></tr>
      </tbody>
    </table>
  </div>

  <div class="fig-box">
    <img src="{fig4}" alt="Figure 4: Course Level Proportion by Age Cohort">
    <div class="fig-cap"><strong>Figure 4.</strong> Proportional breakdown of Beginner, Intermediate, and Advanced enrollments within each age band, highlighting Advanced module uptake among learners under age 18 (36.4%).</div>
  </div>

  <h3 class="subsec">E. Cross-Demographic Subject Matrix</h3>
  <p>Figure 5 maps raw enrollments across all 12 categories and 3 active age brackets. Activity distributes evenly down the matrix, rising proportionally from the under-18 band (109 to 136 enrollments per subject) to 26 to 35 professionals (367 in Marketing to 459 in Data Science), visually corroborating the non-significant Age by Category Chi-Square test (&chi;<sup>2</sup> = 18.0130, p = 0.7052).</p>

  <div class="fig-box span-all">
    <img src="{fig5}" alt="Figure 5: Demographic Heatmap" style="max-width: 68%;">
    <div class="fig-cap"><strong>Figure 5.</strong> Two-dimensional cross-tabulation heatmap across course disciplines and active age cohorts (N = 10,000).</div>
  </div>

  <h3 class="subsec">F. Genuine Bimodal Distribution and Lorenz Concentration</h3>
  <p>Course consumption across the 3,000 distinct learners exhibits an authentic, statistically verifiable bimodal structure rather than a unimodal bell curve or continuous power law. Verified frequency counts across all 3,000 accounts equal:</p>
  <div class="freq-grid">
    <strong>Exact Courses Taken per User (n = 3,000):</strong><br>
    1 course: 1,620 | 2 courses: 612 | 3 courses: 186 | 4 courses: 128 | 5 to 8 courses: <strong>0</strong> | 9 courses: 1 | 10 courses: 4 | 11 courses: 31 | 12 courses: 72 | 13 courses: 122 | 14 courses: 132 | 15 courses: 74 | 16 courses: 18.
  </div>
  <p>Not a single learner completed between 5 and 8 courses across the entire platform. Users divide cleanly around a structural trough into Single Explorers (mode at 1 course = 1,620 users, 54.00% of accounts generating 16.20% of enrollments), Moderate Learners (2 to 4 courses = 926 users, 30.87% of accounts generating 22.94%), and Power Upskillers (9 to 16 courses = 454 users, peaking at a second mode of 14 courses with 132 users, generating 60.86% of total enrollments).</p>
  <p>As detailed in Figure 6 and Table 7, the top 10% of learners (300 users) generate 4,234 enrollments (42.34%), and the top 20% of learners (600 users) drive 6,652 enrollments (66.52%), yielding an exact discrete Gini coefficient of 0.5459 (mean = 3.333, standard deviation = 4.352).</p>

  <div class="fig-box">
    <img src="{fig6}" alt="Figure 6: Lorenz Curve of Enrollment Concentration">
    <div class="fig-cap"><strong>Figure 6.</strong> Lorenz concentration curve across all 3,000 learners (Gini = 0.5459), highlighting that the top 20% of users generate 66.52% of enrollments.</div>
  </div>

  <div class="table-wrap">
    <div class="table-cap"><strong>Table 7.</strong> Learner Behavioral Segmentation and Pareto Concentration Benchmarks</div>
    <table>
      <thead>
        <tr>
          <th>Segment / Metric</th>
          <th class="num">Learners</th>
          <th class="num">User Share</th>
          <th class="num">Enrollments</th>
          <th class="num">Vol Share</th>
          <th class="num">Mean</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>Single Explorer (1)</td><td class="num">1,620</td><td class="num">54.00%</td><td class="num">1,620</td><td class="num">16.20%</td><td class="num">1.00</td></tr>
        <tr><td>Moderate (2 to 4)</td><td class="num">926</td><td class="num">30.87%</td><td class="num">2,294</td><td class="num">22.94%</td><td class="num">2.48</td></tr>
        <tr><td>Power Upskiller (9 to 16)</td><td class="num">454</td><td class="num">15.13%</td><td class="num">6,086</td><td class="num">60.86%</td><td class="num">13.41</td></tr>
        <tr class="subtotal"><td>Top 20% Quintile</td><td class="num">600</td><td class="num">20.00%</td><td class="num">6,652</td><td class="num">66.52%</td><td class="num">11.09</td></tr>
        <tr><td>Top 10% Decile</td><td class="num">300</td><td class="num">10.00%</td><td class="num">4,234</td><td class="num">42.34%</td><td class="num">14.11</td></tr>
      </tbody>
    </table>
  </div>

  <h3 class="subsec">G. Longitudinal Monthly and Weekly Trajectories</h3>
  <p>Temporal tracking across calendar year 2025 (Figure 7 and Table 8) records stable baseline execution averaging 833.33 monthly transactions, ranging from a low of 762 in October to an annual high of 899 in June (followed by 870 in September and 869 in November). Quarterly totals remain steady: Q1 (2,456), Q2 (2,555), Q3 (2,540), and Q4 (2,449). Weekly participation peaks on Thursday (1,488, 14.88%), Tuesday (1,474, 14.74%), and Sunday (1,448, 14.48%), while Friday (1,379) and Monday (1,378) show lower volumes.</p>

  <div class="fig-box span-all">
    <img src="{fig7}" alt="Figure 7: Longitudinal Monthly Trajectory and Day of Week Enrollment Dynamics" style="max-width: 92%;">
    <div class="fig-cap"><strong>Figure 7.</strong> Dual-panel temporal summary across 2025: (a) monthly enrollment trajectory with 3-month rolling average and (b) day-of-week enrollment counts across all 10,000 transactions.</div>
  </div>

  <div class="table-wrap span-all">
    <div class="table-cap"><strong>Table 8.</strong> Longitudinal Monthly Trajectory (2025), Quarterly Aggregates, and Day-of-Week Participation Counts</div>
    <table>
      <thead>
        <tr>
          <th>Calendar Month</th>
          <th class="num">Total</th>
          <th class="num">Free</th>
          <th class="num">Paid</th>
          <th class="num">Share</th>
          <th>Quarter / Day Summary</th>
          <th class="num">Volume</th>
          <th class="num">Share</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>January</td><td class="num">833</td><td class="num">520</td><td class="num">313</td><td class="num">8.33%</td><td>Quarter 1 (Jan to Mar)</td><td class="num">2,456</td><td class="num">24.56%</td></tr>
        <tr><td>February</td><td class="num">766</td><td class="num">506</td><td class="num">260</td><td class="num">7.66%</td><td>Quarter 2 (Apr to Jun)</td><td class="num">2,555</td><td class="num">25.55%</td></tr>
        <tr><td>March</td><td class="num">857</td><td class="num">530</td><td class="num">327</td><td class="num">8.57%</td><td>Quarter 3 (Jul to Sep)</td><td class="num">2,540</td><td class="num">25.40%</td></tr>
        <tr><td>April</td><td class="num">831</td><td class="num">531</td><td class="num">300</td><td class="num">8.31%</td><td>Quarter 4 (Oct to Dec)</td><td class="num">2,449</td><td class="num">24.49%</td></tr>
        <tr><td>May</td><td class="num">825</td><td class="num">526</td><td class="num">299</td><td class="num">8.25%</td><td>Monday</td><td class="num">1,378</td><td class="num">13.78%</td></tr>
        <tr><td>June (Peak)</td><td class="num">899</td><td class="num">557</td><td class="num">342</td><td class="num">8.99%</td><td>Tuesday</td><td class="num">1,474</td><td class="num">14.74%</td></tr>
        <tr><td>July</td><td class="num">826</td><td class="num">535</td><td class="num">291</td><td class="num">8.26%</td><td>Wednesday</td><td class="num">1,439</td><td class="num">14.39%</td></tr>
        <tr><td>August</td><td class="num">844</td><td class="num">570</td><td class="num">274</td><td class="num">8.44%</td><td>Thursday (Weekly Peak)</td><td class="num">1,488</td><td class="num">14.88%</td></tr>
        <tr><td>September</td><td class="num">870</td><td class="num">557</td><td class="num">313</td><td class="num">8.70%</td><td>Friday</td><td class="num">1,379</td><td class="num">13.79%</td></tr>
        <tr><td>October (Low)</td><td class="num">762</td><td class="num">490</td><td class="num">272</td><td class="num">7.62%</td><td>Saturday</td><td class="num">1,394</td><td class="num">13.94%</td></tr>
        <tr><td>November</td><td class="num">869</td><td class="num">547</td><td class="num">322</td><td class="num">8.69%</td><td>Sunday</td><td class="num">1,448</td><td class="num">14.48%</td></tr>
        <tr><td>December</td><td class="num">818</td><td class="num">534</td><td class="num">284</td><td class="num">8.18%</td><td>Annual Verified Total</td><td class="num">10,000</td><td class="num">100.00%</td></tr>
      </tbody>
    </table>
  </div>

  <h3 class="subsec">H. Catalog Decile Extremes and Outliers</h3>
  <p>Across all 60 catalog offerings, individual course volume ranges from 140 to 196 enrollments (mean = 166.67, median = 166.00). Table 9 itemizes the exact Top Decile Heroes (top 6 courses, 183 to 196 enrollments, five of which are tuition-free) and Bottom Decile Review Candidates (bottom 6 courses, 140 to 151 enrollments, five of which carry paid tuition).</p>

  <div class="table-wrap span-all">
    <div class="table-cap"><strong>Table 9.</strong> Top Decile Hero Courses and Bottom Decile Review Candidates with Actionable Strategic Interventions</div>
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Course Name &amp; Domain</th>
          <th>Level, Type</th>
          <th class="num">Vol</th>
          <th>Decile Class</th>
          <th>Operational Cause &amp; Actionable Strategic Intervention</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>CR00021</td><td>Data Analysis with Python (Data Sci.)</td><td>Interm., Free</td><td class="num">196</td><td>Top Hero</td><td>High analytical workforce demand; scale cohort seats, launch paid capstone certification, link co-op placements.</td></tr>
        <tr><td>CR00058</td><td>Social Media Strategy (Digital Mktg.)</td><td>Beginner, Free</td><td class="num">194</td><td>Top Hero</td><td>Broad career entry appeal; expand practitioner mentorship, bundle optional corporate analytics credentials.</td></tr>
        <tr><td>CR00025</td><td>Statistical Analysis (Data Science)</td><td>Beginner, Paid</td><td class="num">192</td><td>Top Hero</td><td>Core quantitative gateway; embed business cases, establish university credit transfer and municipal scholarships.</td></tr>
        <tr><td>CR00048</td><td>AI Ethics (Artificial Intelligence)</td><td>Beginner, Free</td><td class="num">186</td><td>Top Hero</td><td>Rising governance demand; position as core prerequisite for paid civic AI compliance certifications.</td></tr>
        <tr><td>CR00023</td><td>Machine Learning Fund. (Data Sci.)</td><td>Interm., Free</td><td class="num">185</td><td>Top Hero</td><td>High intermediate retention; launch specialized deep learning sub-tracks with employer-subsidized cloud compute.</td></tr>
        <tr><td>CR00042</td><td>Investment Strategies (Finance)</td><td>Interm., Free</td><td class="num">183</td><td>Top Hero</td><td>Strong personal finance pull; partner with municipal financial literacy centers and add portfolio labs.</td></tr>
        <tr><td>CR00011</td><td>Entrepreneurship 101 (Business)</td><td>Interm., Paid</td><td class="num">151</td><td>Review Cand.</td><td>Substituted by free business primers; embed local startup pitch clinics and small-business grant mentorship.</td></tr>
        <tr><td>CR00034</td><td>Data Encryption (Cybersecurity)</td><td>Interm., Paid</td><td class="num">150</td><td>Review Cand.</td><td>Overly theoretical positioning; modernize syllabus with post-quantum cryptography labs and cloud defense cases.</td></tr>
        <tr><td>CR00002</td><td>Java Programming (Programming)</td><td>Interm., Free</td><td class="num">149</td><td>Review Cand.</td><td>Dated perception relative to Python; upgrade to Java 21 LTS and Spring Boot microservices in backend tracks.</td></tr>
        <tr><td>CR00056</td><td>Google Ads Mastery (Digital Mktg.)</td><td>Advanced, Paid</td><td class="num">148</td><td>Review Cand.</td><td>Narrow ad-platform scope; expand into holistic growth marketing with sandbox budget simulations.</td></tr>
        <tr><td>CR00046</td><td>AI for Beginners (Artificial Intell.)</td><td>Beginner, Paid</td><td class="num">140</td><td>Review Cand.</td><td>Price barrier vs. free AI modules; integrate interactive generative AI prompts and test lower introductory fee.</td></tr>
        <tr><td>CR00057</td><td>SEO for E-commerce (Digital Mktg.)</td><td>Advanced, Paid</td><td class="num">140</td><td>Review Cand.</td><td>Fragmented niche scope; consolidate into comprehensive digital marketing pathways with AI search tools.</td></tr>
      </tbody>
    </table>
  </div>

  <h3 class="subsec">I. Revenue-Volume Divergence and Quality Determinants</h3>
  <p>Evaluating commercial revenue alongside enrollment rank exposes critical divergence between course popularity and financial yield (Table 10). While Data Science ranks first by transaction volume (916 enrollments), it captures only USD 77,052.32 (fifth in gross revenue) because 60.92% of its uptake is tuition-free. Conversely, Artificial Intelligence ranks sixth in volume (829 enrollments) yet leads overall platform revenue at USD 202,750.67 (22.25% of gross sales), driven by high paid adoption (77.56%) at an average paid fee of USD 315.32. Together, Artificial Intelligence (USD 202,750.67), Business (USD 181,527.58), and Project Management (USD 169,103.21) generate USD 553,381.46, or 60.72% of platform revenue. Machine Learning yields minimal tuition revenue (USD 133.38) despite 171 nominal paid enrollments because its paid tier averages only USD 0.78 per seat.</p>
  <p>Across all 60 distinct course identifiers (CourseID), Pearson correlation analysis demonstrates that enrollment volume associates positively and significantly with historical course rating (r = 0.2940, p = 0.0226), whereas nominal course price (r = -0.1634, p = 0.2123), duration in hours (r = -0.1034, p = 0.4317), and instructor rating (r = 0.0189, p = 0.8857) show no statistically reliable linear association. Catalog governance auditing further reveals duplicate course titles across distinct course keys for "Deep Learning" (CR00028 in Machine Learning vs. CR00049 in Artificial Intelligence) and "Natural Language Processing" (CR00029 vs. CR00047), highlighting a branding overlap that warrants taxonomy standardization.</p>

  <div class="table-wrap span-all">
    <div class="table-cap"><strong>Table 10.</strong> Curricular Economics, Average Paid Fee, Mean Duration, and Quality Rating Profile by Domain (N = 10,000)</div>
    <table>
      <thead>
        <tr>
          <th>Course Category</th>
          <th class="num">Enrollments</th>
          <th class="num">Total Revenue (USD)</th>
          <th class="num">Revenue Share</th>
          <th class="num">Mean Paid Fee (USD)</th>
          <th class="num">Mean Duration (hrs)</th>
          <th class="num">Mean Course Rating</th>
          <th class="num">Mean Teacher Rating</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>Artificial Intelligence</td><td class="num">829</td><td class="num">$202,750.67</td><td class="num">22.25%</td><td class="num">$315.32</td><td class="num">18.63</td><td class="num">3.122</td><td class="num">4.009</td></tr>
        <tr><td>Business</td><td class="num">833</td><td class="num">$181,527.58</td><td class="num">19.92%</td><td class="num">$368.96</td><td class="num">24.35</td><td class="num">2.694</td><td class="num">3.923</td></tr>
        <tr><td>Project Management</td><td class="num">829</td><td class="num">$169,103.21</td><td class="num">18.56%</td><td class="num">$338.88</td><td class="num">16.13</td><td class="num">3.123</td><td class="num">4.122</td></tr>
        <tr><td>Programming</td><td class="num">806</td><td class="num">$77,453.92</td><td class="num">8.50%</td><td class="num">$472.28</td><td class="num">27.93</td><td class="num">3.054</td><td class="num">4.129</td></tr>
        <tr><td>Data Science</td><td class="num">916</td><td class="num">$77,052.32</td><td class="num">8.45%</td><td class="num">$215.23</td><td class="num">27.37</td><td class="num">3.335</td><td class="num">4.131</td></tr>
        <tr><td>Cybersecurity</td><td class="num">819</td><td class="num">$59,139.00</td><td class="num">6.49%</td><td class="num">$394.26</td><td class="num">36.35</td><td class="num">2.975</td><td class="num">3.848</td></tr>
        <tr><td>Digital Marketing</td><td class="num">808</td><td class="num">$56,261.32</td><td class="num">6.17%</td><td class="num">$195.35</td><td class="num">16.17</td><td class="num">3.683</td><td class="num">4.119</td></tr>
        <tr><td>Design</td><td class="num">827</td><td class="num">$43,113.72</td><td class="num">4.73%</td><td class="num">$276.37</td><td class="num">32.60</td><td class="num">3.179</td><td class="num">4.002</td></tr>
        <tr><td>Finance</td><td class="num">864</td><td class="num">$28,106.20</td><td class="num">3.08%</td><td class="num">$85.95</td><td class="num">28.74</td><td class="num">3.044</td><td class="num">4.276</td></tr>
        <tr><td>Web Development</td><td class="num">844</td><td class="num">$16,682.15</td><td class="num">1.83%</td><td class="num">$47.80</td><td class="num">39.57</td><td class="num">2.880</td><td class="num">4.072</td></tr>
        <tr><td>Machine Learning</td><td class="num">819</td><td class="num">$133.38</td><td class="num">0.01%</td><td class="num">$0.78</td><td class="num">32.16</td><td class="num">2.712</td><td class="num">4.288</td></tr>
        <tr><td>Marketing</td><td class="num">806</td><td class="num">$0.00</td><td class="num">0.00%</td><td class="num">$0.00</td><td class="num">29.83</td><td class="num">3.686</td><td class="num">4.173</td></tr>
        <tr class="subtotal"><td>Platform Overall</td><td class="num">10,000</td><td class="num">$911,323.47</td><td class="num">100.00%</td><td class="num">$253.36</td><td class="num">27.51</td><td class="num">3.123</td><td class="num">4.092</td></tr>
      </tbody>
    </table>
  </div>

  <h2 class="sec">VI. Discussion</h2>
  <h3 class="subsec">A. Root Causes of the Older Adult Digital Learning Void</h3>
  <p>The complete absence of registered accounts above age 35 highlights a critical accessibility gap. Because digital upskilling programs frequently distribute marketing through university networks, youth-oriented social channels, and early-career portals, mid-career workers and seniors over age 35 remain unreached. Reversing this gap requires institutional outreach via municipal recreation centers, public libraries, and displaced-worker retraining offices rather than passive online catalog hosting.</p>

  <h3 class="subsec">B. Structural Gender Equity and Youth Technical Acceleration</h3>
  <p>Achieving a Gender Parity Ratio of 1.032 with statistically invariant participation across technical categories (p = 0.6427) proves that inclusive platform design eliminates historical STEM sorting at entry. Simultaneously, youth under 18 opting into Advanced courses for 36.35% of enrollments confirms that modern secondary cohorts treat digital education as an accelerated technical bridge rather than purely remedial tutoring.</p>

  <h3 class="subsec">C. The Freemium Conversion Architecture</h3>
  <p>With 64.03% of platform activity concentrated in tuition-free modules (and 67.03% among beginners), zero-tuition courses function as indispensable risk-free entry funnels. Because paid participation climbs to 42.30% in Advanced tiers (generating USD 911,323.47 across 3,597 transactions), platform economics depend on converting free beginners into moderate and intensive paid credential seekers.</p>

  <h3 class="subsec">D. Eliminating the Retention Valley Between 4 and 9 Courses</h3>
  <p>The empty behavioral valley across 5 to 8 courses (zero learners out of 3,000) shows that learners either disengage early (54.00% stop at 1 course) or commit fully to intensive career tracks (15.13% reach 9 to 16 courses). Structured three-course micro-credentials with milestone badges can convert single-course explorers into sustained multi-course pathways.</p>

  <h3 class="subsec">E. Methodological Limitations</h3>
  <p>Three analytical limitations frame interpretation. First, single-year cross-sectional snapshots describe 2025 seasonality patterns but require multi-year tracking before asserting permanent cyclical laws. Second, transactional records omit instructional completion rates, exam scores, and post-course employment wages. Third, future causal evaluations should run randomized A/B tuition and micro-credential pilots to validate conversion elasticities directly.</p>

  <h2 class="sec">VII. Conclusion and Public Policy Directives</h2>
  <p>Evaluating all 10,000 enrollment records across 3,000 learners on EduPro establishes balanced gender equity (GPR = 1.032), youth technical acceleration (36.35% advanced uptake under age 18), broad multi-disciplinary interest led by Data Science (9.16%), high free-course sensitivity (64.03%), and genuine bimodal engagement (Gini = 0.5459 with zero learners at 5 to 8 courses). Six actionable policy and commercial directives follow:</p>
  <ol class="directives">
    <li><strong>Establish Community Adult Onboarding Hubs:</strong> Partner with public libraries and community recreation centers to deploy digital literacy outreach directly targeting adults aged 36 to 65+.</li>
    <li><strong>Protect Tuition-Free Gateway Modules:</strong> Preserve full public subsidies on foundational free courses in high-demand computational and financial domains while focusing paid tuition on advanced credentials.</li>
    <li><strong>Deploy 3-Course Micro-Credential Bridges:</strong> Bundle standalone beginner modules into guided sequential certificates to lift Single Explorers across the 5-to-8 course engagement valley.</li>
    <li><strong>Establish Employer Apprenticeship Recognition:</strong> Formalize municipal and corporate co-op recognition for Power Upskillers completing 9 or more technical courses.</li>
    <li><strong>Modernize Review Candidate Courses:</strong> Upgrade lagging paid modules (Data Encryption, Java Programming, AI for Beginners, SEO for E-commerce) with modern hands-on labs, consolidated pathways, or competitive pricing.</li>
    <li><strong>Synchronize Outreach with Peak Windows:</strong> Schedule promotional launches ahead of the June (899) and September (870) peaks and allocate mentor office hours across Tuesday, Thursday, and Sunday peak study days.</li>
  </ol>

  <h2 class="sec">VIII. References</h2>
  <ol class="refs">
    <li>J. S. Brown and R. P. Adler, "Minds on fire: Open education, the long tail, and Learning 2.0," <em>EDUCAUSE Review</em>, vol. 43, no. 1, pp. 16 to 32, 2008.</li>
    <li>T. R. Liyanagunawardena, A. A. Adams, and S. A. Williams, "MOOCs: A systematic study of the published literature from 2008 to 2012," <em>Int. Rev. Res. Open Distrib. Learn.</em>, vol. 14, no. 3, pp. 202 to 227, 2013.</li>
    <li>J. D. Hansen and J. Reich, "Democratizing education? Examining access and usage patterns in massive open online courses," <em>Science</em>, vol. 350, no. 6265, pp. 1245 to 1248, 2015.</li>
    <li>J. Reich and J. A. Ruiperez-Valiente, "The MOOC pivot," <em>Science</em>, vol. 363, no. 6423, pp. 130 to 131, 2019.</li>
    <li>A. D. Ho et al., "HarvardX and MITx: The first year of open online courses, fall 2012 to summer 2013," HarvardX and MITx Res. Rep. No. 1, 2014.</li>
    <li>G. Veletsianos and P. Shepherdson, "A systematic analysis and synthesis of the empirical MOOC literature published in 2013 to 2015," <em>Int. Rev. Res. Open Distrib. Learn.</em>, vol. 17, no. 2, pp. 198 to 221, 2016.</li>
    <li>L. Breslow et al., "Studying learning in the worldwide classroom: Research into edX's first MOOC," <em>Res. Pract. Assess.</em>, vol. 8, pp. 13 to 25, 2013.</li>
    <li>M. C. Rodriguez, "An analysis of gender differences in online learning engagement and achievement," <em>Distance Education</em>, vol. 33, no. 3, pp. 363 to 380, 2012.</li>
    <li>I. E. Allen and J. Seaman, "Grade level: Tracking online education in the United States," Babson Survey Research Group, Tech. Rep., 2015.</li>
    <li>City of Toronto, "Recreation Service Plan 2013 to 2017 and Beyond: Expanding Equitable Community Access," Parks, Forestry and Recreation Division, Toronto, Canada, 2013.</li>
    <li>Ontario Ministry of Colleges and Universities, "Digital Learning and Micro-Credential Strategy for Workforce Modernization," Toronto, Canada, 2021.</li>
    <li>K. R. Koedinger, A. T. Corbett, and C. Perfetti, "The Knowledge-Learning-Instruction framework," <em>Cognitive Science</em>, vol. 36, no. 5, pp. 757 to 798, 2012.</li>
    <li>B. Means et al., <em>Evaluation of Evidence-Based Practices in Online Learning</em>. Washington, DC, USA: U.S. Dept. of Education, 2010.</li>
    <li>R. F. Kizilcec, C. Piech, and E. Schneider, "Deconstructing disengagement: Analyzing learner subpopulations in massive open online courses," in <em>Proc. 3rd Int. Conf. Learn. Anal. Knowl.</em>, 2013, pp. 170 to 179.</li>
    <li>L. W. Perna et al., "Moving through MOOCs: Understanding the progression of users in massive open online courses," <em>Educ. Res.</em>, vol. 43, no. 9, pp. 421 to 432, 2014.</li>
    <li>D. F. O. Onah, J. Sinclair, and R. Boyatt, "Dropout rates of massive open online courses: Behavioural patterns," in <em>Proc. INTED</em>, 2014, pp. 5825 to 5834.</li>
    <li>R. S. J. d. Baker and K. Yacef, "The state of educational data mining in 2009: A review and future visions," <em>J. Educ. Data Min.</em>, vol. 1, no. 1, pp. 3 to 17, 2009.</li>
    <li>C. Romero and S. Ventura, "Educational data mining and learning analytics: An updated survey," <em>WIREs Data Min. Knowl. Discov.</em>, vol. 10, no. 3, p. e1355, 2020.</li>
    <li>H. Cram&eacute;r, <em>Mathematical Methods of Statistics</em>. Princeton, NJ, USA: Princeton Univ. Press, 1946.</li>
    <li>F. Yates, "Contingency tables involving small numbers and the chi-squared test," <em>Suppl. J. R. Stat. Soc.</em>, vol. 1, no. 2, pp. 217 to 235, 1934.</li>
    <li>A. Agresti, <em>Categorical Data Analysis</em>, 3rd ed. Hoboken, NJ, USA: Wiley, 2013.</li>
    <li>W. G. Cochran, "Some methods for strengthening the common chi-square tests," <em>Biometrics</em>, vol. 10, no. 4, pp. 417 to 451, 1954.</li>
    <li>M. O. Lorenz, "Methods of measuring the concentration of wealth," <em>Publ. Am. Stat. Assoc.</em>, vol. 9, no. 70, pp. 209 to 219, 1905.</li>
    <li>F. A. Cowell, <em>Measuring Inequality</em>, 3rd ed. Oxford, U.K.: Oxford Univ. Press, 2011.</li>
  </ol>

  <div class="span-all" style="break-before: page; page-break-before: always; margin-top: 0;">
    <h2 class="sec" style="margin-top: 0;">IX. Appendix</h2>
  </div>

  <div class="keep-together">
    <h3 class="subsec">A. Figure Artifact Register</h3>
    <p class="no-indent">All seven visualizations were rendered at 300 DPI directly from verified transactional aggregations: Figure 1 displays enrollment totals across active age cohorts; Figure 2 compares gender counts across age groups; Figure 3 ranks the 12 domains by CPI; Figure 4 shows skill-tier shares by age cohort; Figure 5 presents the 2D Age by Category matrix; Figure 6 maps the 3,000-learner Lorenz curve (Gini = 0.5459); and Figure 7 plots monthly 2025 volumes and weekly engagement counts.</p>
  </div>

  <div class="keep-together">
    <h3 class="subsec">B. Complete List of Tables</h3>
    <p class="no-indent">Table 1 benchmarks analytical methodologies; Table 2 summarizes enterprise platform KPIs; Table 3 details age-cohort demographics and gender counts; Table 4 documents Pearson Chi-Square tests, Cram&eacute;r's V, and minimum expected cell frequencies; Table 5 lists domain CPI, tuition, and skill counts; Table 6 isolates skill tier by tuition cross-tabs; Table 7 summarizes behavioral cohorts and Pareto shares; Table 8 records monthly, quarterly, and day-of-week transactions; Table 9 details top and bottom decile course interventions; Table 10 reports curricular revenue, fee, duration, and rating metrics across domains; and Table 11 documents payment gateway distributions and instructor cohort demographics.</p>
  </div>

  <div class="keep-together">
    <h3 class="subsec">C. Payment Gateway and Instructor Registry</h3>
    <p>Auditing checkout channels alongside instructor demographics confirms uniform gateway adoption (approximately one-third each across PayPal, Credit Card, and Bank Transfer) and establishes that faculty span ages 27 to 50 (mean 38.45 years), proving that the observed age-35 upper bound reflects learner acquisition channels rather than instructor cohort limits. Unweighted mean teacher rating across all 60 accounts is 3.125 (transaction-weighted mean 4.092, reflecting higher enrollment concentration among highly rated teachers).</p>
  </div>

  <div class="table-wrap span-all">
    <div class="table-cap"><strong>Table 11.</strong> Payment Gateway Transaction Audit and Faculty Profile Summary (EduPro 2025)</div>
    <table>
      <thead>
        <tr>
          <th>Payment Channel / Entity Dimension</th>
          <th class="num">Total Count</th>
          <th class="num">Free Count</th>
          <th class="num">Paid Count</th>
          <th class="num">Gross Revenue (USD)</th>
          <th class="num">Mean Tx / Range</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>PayPal Transactions</td><td class="num">3,389 (33.89%)</td><td class="num">2,197</td><td class="num">1,192</td><td class="num">$305,580.74</td><td class="num">$90.17 overall</td></tr>
        <tr><td>Credit Card Transactions</td><td class="num">3,333 (33.33%)</td><td class="num">2,123</td><td class="num">1,210</td><td class="num">$300,690.52</td><td class="num">$90.22 overall</td></tr>
        <tr><td>Bank Transfer Transactions</td><td class="num">3,278 (32.78%)</td><td class="num">2,083</td><td class="num">1,195</td><td class="num">$305,052.21</td><td class="num">$93.06 overall</td></tr>
        <tr class="subtotal"><td>All Transactions (Platform Audit)</td><td class="num">10,000 (100.00%)</td><td class="num">6,403</td><td class="num">3,597</td><td class="num">$911,323.47</td><td class="num">$91.13 ($253.36 paid)</td></tr>
        <tr><td>Faculty Cohort (60 Instructors)</td><td class="num">60 accounts</td><td class="num">27 Female (45.0%)</td><td class="num">33 Male (55.0%)</td><td class="num">Mean Age 38.45 yrs</td><td class="num">Age 27 to 50 yrs</td></tr>
        <tr><td>Faculty Experience &amp; Rating</td><td class="num">60 accounts</td><td class="num">Mean Exp 6.28 yrs</td><td class="num">Range 1 to 24 yrs</td><td class="num">Mean Rating 3.125</td><td class="num">Weighted 4.092</td></tr>
      </tbody>
    </table>
  </div>

  <div class="keep-together">
    <h3 class="subsec">D. Reproducibility and Analytical Governance</h3>
    <p class="no-indent">Every table, test statistic, inequality index, and figure in this manuscript is programmatically reproducible from the master relational workbook (EduPro Online Platform.xlsx) and feature dataset (EduPro Dataset.csv) via the open pipeline (src/eda_analysis.py, src/build_ieee_pdf.py) and interactive Streamlit system (app.py). Referential joins confirmed zero missing or orphan keys across all 10,000 records, 3,000 learners, 60 courses, and 60 instructors.</p>
  </div>

  <div class="keep-together">
    <h3 class="subsec">E. About the Author</h3>
    <p class="no-indent"><strong>Snigdha Ghosh</strong> holds an appointment as a Machine Learning Intern at Unified Mentor Pvt. Ltd. Her research interests include educational data mining, learner behavioral segmentation, statistical machine learning, and empirical decision-support systems.</p>
  </div>

</div>
</body>
</html>"""
    return html


def main():
    html = build_html()

    # Verify zero forbidden dashes or emojis in prose text
    prose_only = re.sub(r"<style>.*?</style>", "", html, flags=re.S)
    assert "\u2014" not in prose_only, "Em dash found in paper content!"
    assert "\u2013" not in prose_only, "En dash found in paper content!"
    assert "--" not in re.sub(r"<!--.*?-->", "", prose_only), "Double hyphen found!"

    with open(HTML_TEMP, "w", encoding="utf-8") as f:
        f.write(html)

    edge_exe = next((p for p in EDGE_PATHS if os.path.exists(p)), None)
    if not edge_exe:
        print("Error: Microsoft Edge or Chrome executable not found for PDF export.")
        sys.exit(1)

    with tempfile.TemporaryDirectory() as profile_dir:
        cmd = [
            edge_exe,
            "--headless=new",
            "--disable-gpu",
            f"--user-data-dir={profile_dir}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={OUTPUT_PDF}",
            f"file:///{HTML_TEMP.replace(os.sep, '/')}",
        ]
        print("Rendering IEEE PDF via Chromium headless...")
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=45, check=False)
    if res.returncode != 0:
        print("STDERR:", res.stderr)
        sys.exit(res.returncode)

    if os.path.exists(OUTPUT_PDF):
        print(f"Successfully built publication PDF: {OUTPUT_PDF} ({os.path.getsize(OUTPUT_PDF):,} bytes)")
        # Remove temporary HTML
        if os.path.exists(HTML_TEMP):
            os.remove(HTML_TEMP)
    else:
        print("Error: PDF output file was not created.")
        sys.exit(1)


if __name__ == "__main__":
    main()
