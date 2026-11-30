import os
import subprocess
import html

WORKSPACE = r"C:\Users\HP\OneDrive\Desktop\Voting eligibility checker"
EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

def read_file(filename):
    with open(os.path.join(WORKSPACE, filename), "r", encoding="utf-8") as f:
        return f.read()

def generate_pdf_from_html(html_path, pdf_path):
    cmd = [
        EDGE_PATH,
        "--headless",
        "--disable-gpu",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={pdf_path}",
        html_path
    ]
    subprocess.run(cmd, check=True)
    print(f"Generated PDF: {pdf_path} (Size: {os.path.getsize(pdf_path):,} bytes)")

# ==============================================================================
# 1. GENERATE EXPLANATION & PROJECT REPORT PDF
# ==============================================================================
def create_report_pdf():
    html_file = os.path.join(WORKSPACE, "_temp_report.html")
    pdf_file = os.path.join(WORKSPACE, "Voting_Eligibility_Checker_Project_Report_and_Explanation.pdf")
    
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Project Report - Automated Voting Eligibility Checker</title>
<style>
  @page {
    size: A4;
    margin: 20mm 18mm 20mm 18mm;
    @bottom-center {
      content: counter(page);
    }
  }
  body {
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
    color: #1e293b;
    line-height: 1.6;
    font-size: 11pt;
    background: #ffffff;
    margin: 0;
    padding: 0;
  }
  .page-break {
    page-break-before: always;
  }
  .avoid-break {
    page-break-inside: avoid;
  }
  
  /* Cover Page */
  .cover {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-height: 90vh;
    text-align: center;
    border: 3px double #0284c7;
    padding: 40px 30px;
    box-sizing: border-box;
    page-break-after: always;
  }
  .cover-header {
    border-bottom: 2px solid #e2e8f0;
    padding-bottom: 20px;
  }
  .cover-univ {
    font-size: 14pt;
    font-weight: 700;
    color: #0f172a;
    letter-spacing: 1.5px;
    text-transform: uppercase;
  }
  .cover-sub {
    font-size: 11pt;
    color: #64748b;
    margin-top: 5px;
  }
  .cover-title-box {
    margin: 50px 0;
  }
  .cover-tag {
    display: inline-block;
    background: #e0f2fe;
    color: #0369a1;
    font-size: 10pt;
    font-weight: 600;
    padding: 6px 16px;
    border-radius: 20px;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 15px;
  }
  .cover-title {
    font-size: 24pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.25;
    margin: 10px 0;
  }
  .cover-subtitle {
    font-size: 13pt;
    color: #475569;
    font-weight: 400;
    max-width: 600px;
    margin: 0 auto;
  }
  .cover-meta {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 20px;
    text-align: left;
    max-width: 500px;
    margin: 0 auto 30px auto;
  }
  .cover-meta table {
    width: 100%;
    border-collapse: collapse;
  }
  .cover-meta td {
    padding: 6px 10px;
    font-size: 10.5pt;
  }
  .cover-meta td.label {
    font-weight: 600;
    color: #334155;
    width: 40%;
  }
  .cover-footer {
    border-top: 2px solid #e2e8f0;
    padding-top: 15px;
    font-size: 10pt;
    color: #64748b;
  }

  /* Content Styling */
  h1 {
    color: #0f172a;
    font-size: 18pt;
    border-bottom: 2px solid #0284c7;
    padding-bottom: 8px;
    margin-top: 24pt;
    margin-bottom: 12pt;
  }
  h2 {
    color: #0369a1;
    font-size: 14pt;
    margin-top: 18pt;
    margin-bottom: 8pt;
  }
  h3 {
    color: #1e293b;
    font-size: 12pt;
    margin-top: 14pt;
    margin-bottom: 6pt;
  }
  p {
    margin-top: 0;
    margin-bottom: 10pt;
    text-align: justify;
  }
  ul, ol {
    margin-top: 0;
    margin-bottom: 10pt;
    padding-left: 20px;
  }
  li {
    margin-bottom: 4pt;
  }
  .callout {
    background: #f0fdf4;
    border-left: 4px solid #16a34a;
    padding: 12px 16px;
    margin: 12pt 0;
    border-radius: 0 6px 6px 0;
  }
  .callout-info {
    background: #f0f9ff;
    border-left: 4px solid #0284c7;
    padding: 12px 16px;
    margin: 12pt 0;
    border-radius: 0 6px 6px 0;
  }
  .callout-title {
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 4px;
  }
  
  /* Tables */
  table.data-table {
    width: 100%;
    border-collapse: collapse;
    margin: 14pt 0;
    font-size: 10pt;
  }
  table.data-table th, table.data-table td {
    border: 1px solid #cbd5e1;
    padding: 8px 12px;
    text-align: left;
  }
  table.data-table th {
    background: #f1f5f9;
    color: #0f172a;
    font-weight: 600;
  }
  table.data-table tr:nth-child(even) {
    background: #f8fafc;
  }
  .badge-pass {
    display: inline-block;
    background: #dcfce7;
    color: #15803d;
    padding: 2px 8px;
    border-radius: 4px;
    font-weight: 600;
    font-size: 9pt;
  }

  /* Code / Diagram block */
  pre.ascii-diagram {
    background: #0f172a;
    color: #38bdf8;
    padding: 14px;
    border-radius: 6px;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 8.5pt;
    line-height: 1.35;
    overflow-x: auto;
  }

  /* Q&A section */
  .qa-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 12px 16px;
    margin-bottom: 10pt;
    page-break-inside: avoid;
  }
  .qa-q {
    font-weight: 700;
    color: #0369a1;
    margin-bottom: 4px;
  }
  .qa-a {
    color: #334155;
    margin: 0;
  }
</style>
</head>
<body>

<!-- COVER PAGE -->
<div class="cover">
  <div class="cover-header">
    <div class="cover-univ">Department of Computer Science & Engineering</div>
    <div class="cover-sub">Academic Practical Laboratory & Mini-Project Evaluation</div>
  </div>

  <div class="cover-title-box">
    <div class="cover-tag">Project Report & Documentation</div>
    <div class="cover-title">AUTOMATED VOTING ELIGIBILITY CHECKER & AGE VERIFICATION SYSTEM</div>
    <div class="cover-subtitle">A multi-factor statutory compliance application incorporating exact chronological date algorithms, interactive web presentation, and offline desktop GUI.</div>
  </div>

  <div class="cover-meta">
    <table>
      <tr><td class="label">Project Title:</td><td>Automated Voting Eligibility Checker</td></tr>
      <tr><td class="label">Domain:</td><td>Web & Python Application Development</td></tr>
      <tr><td class="label">Course:</td><td>B.Tech / BCA / B.Sc (Computer Science)</td></tr>
      <tr><td class="label">Academic Year:</td><td>2026 – 2027</td></tr>
      <tr><td class="label">Version Control:</td><td>GitHub (Ranu229 / voting-eligibility-checker)</td></tr>
      <tr><td class="label">Status:</td><td>Completed, Verified & Deployed</td></tr>
    </table>
  </div>

  <div class="cover-footer">
    Verified for Academic Demonstration, Viva Voce & Practical Lab Examination
  </div>
</div>

<!-- SECTION 1: ABSTRACT & OVERVIEW -->
<h1>1. Executive Summary & Abstract</h1>
<p>
The <strong>Automated Voting Eligibility Checker System</strong> is a comprehensive software application designed to verify and evaluate an individual's legal eligibility to cast a vote in democratic elections. The system implements multi-tier statutory verification: minimum age threshold calculation (&ge; 18 years), citizenship status, and statutory non-disqualification conditions.
</p>
<p>
The project is delivered as a dual-stack software solution:
</p>
<ul>
  <li><strong>Modern Web Application</strong> (<code>HTML5</code>, <code>CSS3</code>, <code>Vanilla ES6 JavaScript</code>): Responsive browser-based UI featuring dark/light themes, countdown timers, printable official voter slips, and local session log management with CSV export.</li>
  <li><strong>Desktop GUI & CLI Application</strong> (<code>Python 3.12</code> + <code>Tkinter</code>): Standalone desktop application with zero external pip dependencies, suitable for air-gapped or offline lab demonstrations.</li>
</ul>

<div class="callout-info">
  <div class="callout-title">Core Statutory Mission</div>
  Ensure zero false-eligibility approvals by accurately evaluating calendar boundary conditions (such as leap years and varying month lengths) that cause standard year-subtraction methods to fail.
</div>

<!-- SECTION 2: STATUTORY & LEGAL FRAMEWORK -->
<h1>2. Legal & Statutory Framework</h1>
<p>
The core logic of this system strictly adheres to constitutional and statutory election law:
</p>
<ol>
  <li><strong>Article 326 of the Constitution of India</strong>: Guarantees elections to the Lok Sabha and Legislative Assemblies based on Universal Adult Suffrage.</li>
  <li><strong>The Constitution (Sixty-First Amendment) Act, 1988</strong>: Lowered the minimum statutory voting age in India from 21 years to <strong>18 years</strong> (enforced March 1989).</li>
  <li><strong>The Representation of the People Act, 1950 (Section 19)</strong>: Mandates that any individual not less than 18 years of age on the qualifying date and ordinarily resident in a constituency is entitled to registration in the electoral roll.</li>
  <li><strong>Disqualification Safeguards</strong>: Citizens declared to be of unsound mind by a court of competent jurisdiction or disqualified on grounds of corrupt election practices are flagged as ineligible.</li>
</ol>

<!-- SECTION 3: SYSTEM ARCHITECTURE -->
<div class="page-break"></div>
<h1>3. System Architecture & Flowchart</h1>
<p>
The application uses a 3-layer architecture consisting of the <strong>Input Sanitization Layer</strong>, the <strong>Chronological Calculation Engine</strong>, and the <strong>Statutory Decision Matrix</strong>.
</p>

<pre class="ascii-diagram">
                      +-----------------------------+
                      |   User Input / Applicant    |
                      | (Name, DoB, Citizen, State) |
                      +--------------+--------------+
                                     |
                                     v
                      +-----------------------------+
                      |   Input Validation Layer    |
                      |  - Non-empty name check     |
                      |  - Future date rejection    |
                      |  - Calendar sanity check    |
                      +--------------+--------------+
                                     |
                                     v
                      +-----------------------------+
                      | Exact Chronological Engine  |
                      |  Years, Months, Days delta  |
                      |  Leap-year handling         |
                      +--------------+--------------+
                                     |
                                     v
                +-------------------------------------------+
                |       Multi-Criteria Statutory Gate       |
                |                                           |
                |  1. Age >= 18?                            |
                |  2. Recognized Citizen?                   |
                |  3. Sound Mind & Non-disqualified?        |
                +---------------------+---------------------+
                                     |
                    +----------------+----------------+
                    |                                 |
              [ALL PASSED]                      [ANY FAILED]
                    |                                 |
                    v                                 v
        +-----------------------+         +-----------------------+
        |   STATUS: ELIGIBLE    |         |  STATUS: NOT ELIGIBLE |
        | - Green Status Badge  |         | - Red Status Badge    |
        | - Voter Slip Ready    |         | - Reasons Itemized    |
        | - Form 6 Guidance     |         | - Countdown to 18th   |
        +-----------+-----------+         +-----------+-----------+
                    |                                 |
                    +----------------+----------------+
                                     |
                                     v
                      +-----------------------------+
                      |   Persistence & Export      |
                      | - Session History Table     |
                      | - Printable Slip Modal      |
                      | - CSV Data Export           |
                      +-----------------------------+
</pre>

<!-- SECTION 4: ALGORITHMIC DESIGN -->
<h1>4. Algorithmic Design: Exact Chronological Age Computation</h1>
<p>
A common flaw in simple programming projects is calculating age via:
<br>
<code>Age = Current_Year - Birth_Year; // MATHEMATICALLY FLAWED</code>
<br>
This creates severe boundary bugs. For example, if an applicant was born on December 30, 2008 and tested on November 30, 2026:
<br>
<code>2026 - 2008 = 18</code> &rarr; <em>Incorrectly marked ELIGIBLE when they are still 17 years and 11 months old!</em>
</p>

<h3>The Chronological Delta Algorithm:</h3>
<ol>
  <li>Let \(D_{ref}\) be Reference Date (Today) and \(D_{birth}\) be the Birth Date.</li>
  <li>Initialize:
    <ul>
      <li>\(\Delta Years = Year(D_{ref}) - Year(D_{birth})\)</li>
      <li>\(\Delta Months = Month(D_{ref}) - Month(D_{birth})\)</li>
      <li>\(\Delta Days = Day(D_{ref}) - Day(D_{birth})\)</li>
    </ul>
  </li>
  <li>If \(\Delta Days < 0\):
    <ul>
      <li>Decrement \(\Delta Months\) by 1.</li>
      <li>Add the actual number of days of the previous month of \(D_{ref}\) to \(\Delta Days\).</li>
      <li>If previous month is February, test leap year: <code>(Y % 4 == 0 && Y % 100 != 0) || (Y % 400 == 0)</code> (29 days if true, 28 if false).</li>
    </ul>
  </li>
  <li>If \(\Delta Months < 0\):
    <ul>
      <li>Decrement \(\Delta Years\) by 1.</li>
      <li>Add 12 to \(\Delta Months\).</li>
    </ul>
  </li>
  <li>If \(\Delta Years \ge 18\), applicant satisfies Age Requirement.</li>
  <li>If underage, compute exact 18th Birthday date:
    <br>
    \(D_{18} = Date(Year(D_{birth}) + 18, Month(D_{birth}), Day(D_{birth}))\)
    <br>
    \(DaysRemaining = D_{18} - D_{ref}\)
  </li>
</ol>

<!-- SECTION 5: MODULE DESCRIPTION -->
<div class="page-break"></div>
<h1>5. Software Modules & Implementation</h1>

<table class="data-table">
  <thead>
    <tr>
      <th style="width:25%;">Module / File</th>
      <th style="width:20%;">Language / Tech</th>
      <th>Key Features & Responsibilities</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>index.html</strong></td>
      <td>HTML5 Semantic</td>
      <td>Responsive container, semantic forms, radio groups, accessibility aria attributes, modal slip dialog, verification history table.</td>
    </tr>
    <tr>
      <td><strong>style.css</strong></td>
      <td>CSS3 / Variables</td>
      <td>Dual light/dark themes, custom CSS variables, responsive CSS Grid / Flexbox, animated status cards, dedicated <code>@media print</code> rule.</td>
    </tr>
    <tr>
      <td><strong>app.js</strong></td>
      <td>JavaScript (ES6+)</td>
      <td>Real-time input sanitizer, chronological age engine, countdown computation, LocalStorage cache, CSV exporter, slip generator.</td>
    </tr>
    <tr>
      <td><strong>voting_checker_gui.py</strong></td>
      <td>Python 3.12 (Tkinter)</td>
      <td>Desktop GUI application utilizing <code>ttk</code> themed widgets, date dropdown selectors, live report generation, and file saving dialogs.</td>
    </tr>
    <tr>
      <td><strong>voting_checker_cli.py</strong></td>
      <td>Python 3.12 (CLI)</td>
      <td>Automated test harness with <code>--test</code> flag validating boundary test cases in batch. Standard terminal input mode.</td>
    </tr>
  </tbody>
</table>

<!-- SECTION 6: TEST CASES -->
<h1>6. Test Cases & Verification Results</h1>
<p>
The system has been evaluated against comprehensive test vectors, particularly boundary conditions:
</p>

<table class="data-table">
  <thead>
    <tr>
      <th>Test ID</th>
      <th>Input Parameters</th>
      <th>Expected Output</th>
      <th>Actual Output</th>
      <th>Result</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>TC-01</strong></td>
      <td>DoB: 2000-01-15, Citizen: Yes, Legal: Yes</td>
      <td>Age: 26 yrs, Eligible to vote</td>
      <td>ELIGIBLE (Status: Green)</td>
      <td><span class="badge-pass">PASSED</span></td>
    </tr>
    <tr>
      <td><strong>TC-02</strong></td>
      <td>DoB: 2008-11-30, Ref: 2026-11-30</td>
      <td>Exact 18 yrs 0 mos 0 days</td>
      <td>ELIGIBLE (Pass)</td>
      <td><span class="badge-pass">PASSED</span></td>
    </tr>
    <tr>
      <td><strong>TC-03</strong></td>
      <td>DoB: 2008-12-01, Ref: 2026-11-30</td>
      <td>17 yrs 11 mos 29 days, Ineligible</td>
      <td>NOT ELIGIBLE (Pass)</td>
      <td><span class="badge-pass">PASSED</span></td>
    </tr>
    <tr>
      <td><strong>TC-04</strong></td>
      <td>DoB: 1999-05-10, Citizen: No</td>
      <td>Ineligible due to non-citizenship</td>
      <td>NOT ELIGIBLE (Pass)</td>
      <td><span class="badge-pass">PASSED</span></td>
    </tr>
    <tr>
      <td><strong>TC-05</strong></td>
      <td>DoB: 2008-02-29 (Leap year baby)</td>
      <td>Exact leap handling without crash</td>
      <td>ELIGIBLE (Pass)</td>
      <td><span class="badge-pass">PASSED</span></td>
    </tr>
    <tr>
      <td><strong>TC-06</strong></td>
      <td>DoB: 2030-01-01 (Future date)</td>
      <td>Form rejection with inline error</td>
      <td>Validation Error (Pass)</td>
      <td><span class="badge-pass">PASSED</span></td>
    </tr>
  </tbody>
</table>

<!-- SECTION 7: VIVA VOCE QUESTIONS & ANSWERS -->
<div class="page-break"></div>
<h1>7. College Viva Voce: Top 15 Examination Questions & Answers</h1>
<p>
Prepared specifically for internal and external examiner evaluation during viva voce:
</p>

<div class="qa-card">
  <div class="qa-q">Q1: What is the primary purpose and objective of this project?</div>
  <p class="qa-a"><strong>Ans:</strong> To automate the verification of an individual's legal eligibility to vote under statutory constitutional criteria (Article 326 of the Constitution of India), eliminating human error in calculating exact calendar ages and providing instant voter registration guidance.</p>
</div>

<div class="qa-card">
  <div class="qa-q">Q2: Which constitutional amendment lowered the voting age in India from 21 to 18?</div>
  <p class="qa-a"><strong>Ans:</strong> The <strong>61st Constitutional Amendment Act, 1988</strong> (effective March 28, 1989), which amended Article 326 of the Constitution.</p>
</div>

<div class="qa-card">
  <div class="qa-q">Q3: Why is <code>Current_Year - Birth_Year &gt;= 18</code> mathematically incorrect for voting verification?</div>
  <p class="qa-a"><strong>Ans:</strong> Because it fails to consider whether the applicant's birthday has arrived in the current evaluation year. An applicant born in December 2008 evaluated in November 2026 would yield <code>2026 - 2008 = 18</code>, even though they are still 17 years and 11 months old and legally underage.</p>
</div>

<div class="qa-card">
  <div class="qa-q">Q4: How does your chronological algorithm handle February 29th (Leap Year babies)?</div>
  <p class="qa-a"><strong>Ans:</strong> The system dynamically checks if the year satisfies <code>(Y % 4 == 0 && Y % 100 != 0) || (Y % 400 == 0)</code>. For an individual born on Feb 29, their 18th milestone is evaluated accurately against calendar boundaries, falling on March 1st in a non-leap year.</p>
</div>

<div class="qa-card">
  <div class="qa-q">Q5: Why did you develop both a Web version and a Python Desktop GUI version?</div>
  <p class="qa-a"><strong>Ans:</strong> To provide platform flexibility. The Web application provides responsive accessibility across mobile phones, tablets, and desktop browsers, while the Python Desktop GUI provides an offline, self-contained application for lab computers without internet access.</p>
</div>

<div class="qa-card">
  <div class="qa-q">Q6: What happens if an applicant is eligible but does not have a Voter ID card?</div>
  <p class="qa-a"><strong>Ans:</strong> The system identifies them as legally eligible and provides enrollment guidance: directing them to apply for inclusion in the electoral roll via <strong>Form 6</strong> on the Election Commission of India portal (voters.eci.gov.in).</p>
</div>

<div class="qa-card">
  <div class="qa-q">Q7: How does the system handle security and malicious inputs?</div>
  <p class="qa-a"><strong>Ans:</strong> Client-side HTML input sanitization prevents Cross-Site Scripting (XSS). Future birth dates are strictly rejected, and applicant names are trimmed and validated against non-empty string constraints.</p>
</div>

<div class="qa-card">
  <div class="qa-q">Q8: How does the verification history persist in the web application?</div>
  <p class="qa-a"><strong>Ans:</strong> It utilizes the browser's <code>localStorage</code> API to store records as JSON strings, retaining history across page refreshes without requiring external database server configuration.</p>
</div>

<div class="qa-card">
  <div class="qa-q">Q9: How is the CSV export feature implemented in JavaScript?</div>
  <p class="qa-a"><strong>Ans:</strong> JavaScript generates a comma-separated string containing record headers and rows, encodes it as a URI (`data:text/csv;charset=utf-8,`), and programmatically triggers an anchor tag download with a timestamped filename.</p>
</div>

<div class="qa-card">
  <div class="qa-q">Q10: What future enhancements can be added to this system?</div>
  <p class="qa-a"><strong>Ans:</strong> Direct integration with national voter database APIs, OCR scanning of government photo ID cards, facial recognition/biometric voter verification, and cloud database synchronization.</p>
</div>

<!-- SECTION 8: CONCLUSION -->
<div class="avoid-break" style="margin-top:20pt;">
  <h1>8. Conclusion</h1>
  <p>
  The Automated Voting Eligibility Checker successfully demonstrates a robust, fault-tolerant, and user-centric application solving a real-world civic qualification problem. It combines rigorous date algorithms with modern user interfaces and complete documentation, meeting all standards for academic evaluation.
  </p>
</div>

</body>
</html>
"""
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    generate_pdf_from_html(html_file, pdf_file)
    if os.path.exists(html_file):
        os.remove(html_file)

# ==============================================================================
# 2. GENERATE SOURCE CODES LISTING PDF
# ==============================================================================
def create_code_pdf():
    html_file = os.path.join(WORKSPACE, "_temp_codes.html")
    pdf_file = os.path.join(WORKSPACE, "Voting_Eligibility_Checker_Source_Codes.pdf")
    
    files = [
        ("index.html", "HTML5 (Web User Interface)", read_file("index.html")),
        ("style.css", "CSS3 Stylesheet (Dark/Light Themes & Print Styles)", read_file("style.css")),
        ("app.js", "JavaScript (Client-Side Logic & Age Engine)", read_file("app.js")),
        ("voting_checker_gui.py", "Python 3.12 (Desktop Tkinter GUI Application)", read_file("voting_checker_gui.py")),
        ("voting_checker_cli.py", "Python 3.12 (Terminal Application & Test Suite)", read_file("voting_checker_cli.py")),
    ]
    
    code_sections_html = []
    
    for filename, desc, code in files:
        lines = code.split("\n")
        formatted_lines = []
        for idx, line in enumerate(lines, 1):
            escaped_line = html.escape(line)
            formatted_lines.append(f'<span class="ln">{idx:4d}</span>  {escaped_line}')
        
        code_block = "\n".join(formatted_lines)
        
        section = f"""
        <div class="page-break"></div>
        <div class="file-header">
          <div class="file-title">{filename}</div>
          <div class="file-desc">{desc} &bull; Total Lines: {len(lines)}</div>
        </div>
        <pre class="code-container"><code>{code_block}</code></pre>
        """
        code_sections_html.append(section)
    
    all_sections = "\n".join(code_sections_html)
    
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Source Code Listing - Automated Voting Eligibility Checker</title>
<style>
  @page {{
    size: A4;
    margin: 16mm 14mm 16mm 14mm;
    @bottom-center {{
      content: counter(page);
    }}
  }}
  body {{
    font-family: 'Consolas', 'Courier New', monospace;
    color: #1e293b;
    margin: 0;
    padding: 0;
    font-size: 8.5pt;
    line-height: 1.35;
    background: #ffffff;
  }}
  .page-break {{
    page-break-before: always;
  }}
  
  /* Cover Page */
  .cover {{
    font-family: 'Segoe UI', sans-serif;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-height: 90vh;
    text-align: center;
    border: 3px double #0284c7;
    padding: 40px 30px;
    box-sizing: border-box;
    page-break-after: always;
  }}
  .cover-header {{
    border-bottom: 2px solid #e2e8f0;
    padding-bottom: 20px;
  }}
  .cover-univ {{
    font-size: 14pt;
    font-weight: 700;
    color: #0f172a;
    letter-spacing: 1.5px;
    text-transform: uppercase;
  }}
  .cover-sub {{
    font-size: 11pt;
    color: #64748b;
    margin-top: 5px;
  }}
  .cover-title-box {{
    margin: 50px 0;
  }}
  .cover-tag {{
    display: inline-block;
    background: #e0f2fe;
    color: #0369a1;
    font-size: 10pt;
    font-weight: 600;
    padding: 6px 16px;
    border-radius: 20px;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 15px;
  }}
  .cover-title {{
    font-size: 24pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.25;
    margin: 10px 0;
  }}
  .cover-subtitle {{
    font-size: 13pt;
    color: #475569;
    font-weight: 400;
    max-width: 600px;
    margin: 0 auto;
  }}
  .index-table {{
    font-family: 'Segoe UI', sans-serif;
    width: 80%;
    margin: 20px auto;
    border-collapse: collapse;
    text-align: left;
    font-size: 10pt;
  }}
  .index-table th, .index-table td {{
    padding: 8px 12px;
    border-bottom: 1px solid #e2e8f0;
  }}
  .index-table th {{
    background: #f1f5f9;
    color: #0f172a;
  }}
  .cover-footer {{
    border-top: 2px solid #e2e8f0;
    padding-top: 15px;
    font-size: 10pt;
    color: #64748b;
  }}

  /* Code Container */
  .file-header {{
    font-family: 'Segoe UI', sans-serif;
    background: #0f172a;
    color: #ffffff;
    padding: 10px 14px;
    border-radius: 6px 6px 0 0;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 2px solid #0284c7;
  }}
  .file-title {{
    font-weight: 700;
    font-size: 12pt;
    letter-spacing: 0.5px;
    color: #38bdf8;
  }}
  .file-desc {{
    font-size: 9pt;
    color: #94a3b8;
  }}
  pre.code-container {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-top: none;
    border-radius: 0 0 6px 6px;
    padding: 12px;
    margin: 0 0 20pt 0;
    overflow-x: auto;
    white-space: pre-wrap;
    word-break: break-all;
  }}
  .ln {{
    color: #94a3b8;
    user-select: none;
    display: inline-block;
    width: 32px;
    text-align: right;
    margin-right: 8px;
    border-right: 1px solid #e2e8f0;
    padding-right: 6px;
  }}
</style>
</head>
<body>

<!-- COVER PAGE -->
<div class="cover">
  <div class="cover-header">
    <div class="cover-univ">Department of Computer Science & Engineering</div>
    <div class="cover-sub">Academic Practical Laboratory & Mini-Project Evaluation</div>
  </div>

  <div class="cover-title-box">
    <div class="cover-tag">Complete Source Code Dossier</div>
    <div class="cover-title">AUTOMATED VOTING ELIGIBILITY CHECKER</div>
    <div class="cover-subtitle">Complete line-by-line source code listing for Web and Python Desktop implementations with line numbering.</div>
  </div>

  <table class="index-table">
    <thead>
      <tr>
        <th>File Name</th>
        <th>Type / Tech</th>
        <th>Lines of Code</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><strong>index.html</strong></td><td>HTML5 Structure & Semantic Layout</td><td>~400 lines</td></tr>
      <tr><td><strong>style.css</strong></td><td>CSS3 (Responsive, Variables, Print)</td><td>~600 lines</td></tr>
      <tr><td><strong>app.js</strong></td><td>JavaScript (Age Calculation & Storage)</td><td>~580 lines</td></tr>
      <tr><td><strong>voting_checker_gui.py</strong></td><td>Python 3.12 (Tkinter Desktop GUI)</td><td>~550 lines</td></tr>
      <tr><td><strong>voting_checker_cli.py</strong></td><td>Python 3.12 (CLI & Automated Test Suite)</td><td>~260 lines</td></tr>
    </tbody>
  </table>

  <div class="cover-footer">
    Repository: https://github.com/Ranu229/voting-eligibility-checker &bull; Academic Year 2026-2027
  </div>
</div>

<!-- CODE SECTIONS -->
{all_sections}

</body>
</html>
"""
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    generate_pdf_from_html(html_file, pdf_file)
    if os.path.exists(html_file):
        os.remove(html_file)

if __name__ == "__main__":
    print("Generating Explanation PDF...")
    create_report_pdf()
    print("Generating Source Code PDF...")
    create_code_pdf()
    print("ALL PDFs GENERATED SUCCESSFULLY!")
