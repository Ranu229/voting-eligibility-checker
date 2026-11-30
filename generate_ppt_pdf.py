import os
import subprocess

WORKSPACE = r"C:\Users\HP\OneDrive\Desktop\Voting eligibility checker"
EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

def create_ppt_pdf():
    html_file = os.path.join(WORKSPACE, "_temp_ppt.html")
    pdf_file = os.path.join(WORKSPACE, "Voting_Eligibility_Checker_Presentation_Slides.pdf")

    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Project Presentation - Automated Voting Eligibility Checker</title>
<style>
  @page {
    size: 297mm 210mm; /* A4 Landscape (16:9 Presentation proportion) */
    margin: 0;
  }
  * {
    box-sizing: border-box;
  }
  body {
    margin: 0;
    padding: 0;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    color: #1e293b;
    background: #f1f5f9;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }
  .slide {
    width: 297mm;
    height: 210mm;
    position: relative;
    background: #ffffff;
    padding: 30mm 28mm 24mm 28mm;
    page-break-after: always;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    overflow: hidden;
  }
  
  /* Slide Top Accent Bar */
  .slide::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 8mm;
    background: linear-gradient(90deg, #0284c7 0%, #0369a1 50%, #0f172a 100%);
  }

  /* Slide Footer */
  .slide-footer {
    position: absolute;
    bottom: 8mm;
    left: 28mm;
    right: 28mm;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-top: 1px solid #e2e8f0;
    padding-top: 4mm;
    font-size: 9pt;
    color: #64748b;
  }

  /* Slide Typography */
  .slide-header {
    margin-bottom: 7mm;
  }
  .slide-category {
    font-size: 10pt;
    font-weight: 700;
    color: #0284c7;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 2mm;
  }
  .slide-title {
    font-size: 22pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.2;
    margin: 0;
  }
  .slide-subtitle {
    font-size: 11pt;
    color: #475569;
    margin-top: 1.5mm;
  }

  /* Slide 1: Title Slide Specifics */
  .title-slide {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 60%, #0369a1 100%);
    color: #ffffff;
    justify-content: center;
    align-items: flex-start;
    padding: 35mm;
  }
  .title-slide::before {
    display: none;
  }
  .title-badge {
    background: rgba(14, 165, 233, 0.2);
    border: 1px solid #38bdf8;
    color: #38bdf8;
    font-size: 11pt;
    font-weight: 700;
    padding: 6px 16px;
    border-radius: 20px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 20px;
  }
  .title-main {
    font-size: 32pt;
    font-weight: 900;
    line-height: 1.2;
    margin: 0 0 15px 0;
    color: #ffffff;
    max-width: 900px;
  }
  .title-sub {
    font-size: 14pt;
    color: #94a3b8;
    line-height: 1.5;
    max-width: 800px;
    margin-bottom: 35px;
  }
  .title-meta {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    width: 100%;
    max-width: 850px;
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 10px;
    padding: 16px 24px;
  }
  .meta-col .meta-label {
    font-size: 9pt;
    text-transform: uppercase;
    color: #38bdf8;
    font-weight: 700;
    letter-spacing: 1px;
  }
  .meta-col .meta-val {
    font-size: 11pt;
    font-weight: 600;
    color: #f8fafc;
    margin-top: 4px;
  }

  /* Grid Layouts for Content Slides */
  .grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8mm;
    height: 100%;
  }
  .grid-3 {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 6mm;
    height: 100%;
  }
  .grid-4 {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 5mm;
  }

  /* Content Cards */
  .card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 5mm 6mm;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
  }
  .card-blue {
    background: #f0f9ff;
    border-color: #bae6fd;
  }
  .card-green {
    background: #f0fdf4;
    border-color: #bbf7d0;
  }
  .card-amber {
    background: #fffbeb;
    border-color: #fde68a;
  }
  .card-title {
    font-size: 12pt;
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 3mm;
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .card-title-blue { color: #0284c7; }
  .card-title-green { color: #16a34a; }
  .card-desc {
    font-size: 10pt;
    color: #334155;
    line-height: 1.5;
    margin: 0;
  }
  .card-desc ul {
    margin: 2mm 0 0 0;
    padding-left: 5mm;
  }
  .card-desc li {
    margin-bottom: 2mm;
  }

  /* Big Metric Callouts */
  .metric-box {
    text-align: center;
    padding: 6mm;
    background: #ffffff;
    border: 2px solid #e2e8f0;
    border-radius: 10px;
  }
  .metric-val {
    font-size: 28pt;
    font-weight: 800;
    color: #0284c7;
    line-height: 1;
    margin-bottom: 2mm;
  }
  .metric-label {
    font-size: 10pt;
    font-weight: 600;
    color: #475569;
  }

  /* Presentation Table */
  table.ppt-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 9.5pt;
    margin-top: 2mm;
  }
  table.ppt-table th {
    background: #0f172a;
    color: #ffffff;
    text-align: left;
    padding: 3mm 4mm;
    font-weight: 600;
  }
  table.ppt-table td {
    padding: 2.5mm 4mm;
    border-bottom: 1px solid #e2e8f0;
    color: #1e293b;
  }
  table.ppt-table tr:nth-child(even) td {
    background: #f8fafc;
  }
  .badge-p {
    display: inline-block;
    background: #dcfce7;
    color: #15803d;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 4px;
    font-size: 8.5pt;
  }

  /* Flow Diagram Presentation */
  .flow-step {
    background: #ffffff;
    border: 2px solid #0284c7;
    border-radius: 8px;
    padding: 4mm;
    text-align: center;
    margin-bottom: 3mm;
    box-shadow: 0 2px 4px rgba(0,0,0,0.04);
  }
  .flow-arrow {
    text-align: center;
    font-size: 14pt;
    color: #0284c7;
    margin: -1mm 0 2mm 0;
  }

  /* Code snippet block */
  pre.code-box {
    background: #0f172a;
    color: #38bdf8;
    padding: 4mm 5mm;
    border-radius: 6px;
    font-family: 'Consolas', monospace;
    font-size: 9pt;
    line-height: 1.4;
    margin: 0;
  }
</style>
</head>
<body>

<!-- SLIDE 1: COVER SLIDE -->
<div class="slide title-slide">
  <div class="title-badge">Academic Project Presentation</div>
  <div class="title-main">Automated Voting Eligibility Checker & Age Verification System</div>
  <div class="title-sub">A computerized multi-factor statutory verification system incorporating exact chronological date algorithms, interactive web presentation, and offline desktop GUI.</div>
  
  <div class="title-meta">
    <div class="meta-col">
      <div class="meta-label">Domain</div>
      <div class="meta-val">Full-Stack & Python Systems</div>
    </div>
    <div class="meta-col">
      <div class="meta-label">Academic Session</div>
      <div class="meta-val">2026 – 2027</div>
    </div>
    <div class="meta-col">
      <div class="meta-label">Source Code & Demo</div>
      <div class="meta-val">GitHub & Vercel Cloud</div>
    </div>
  </div>
</div>

<!-- SLIDE 2: PROBLEM STATEMENT & NEED -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-category">Project Overview & Background</div>
    <h1 class="slide-title">Problem Statement & Need for Automation</h1>
    <div class="slide-subtitle">Why traditional manual age scrutiny and naive software calculations fail</div>
  </div>

  <div class="grid-2">
    <div class="card card-amber">
      <div class="card-title">🚨 The Problem in Manual & Naive Scrutiny</div>
      <div class="card-desc">
        <ul>
          <li><strong>Naive Year Subtraction Bug:</strong> Simple calculations like <code>CurrentYear - BirthYear &ge; 18</code> cause false approvals for applicants whose birthdays haven't yet arrived in the current year.</li>
          <li><strong>Leap Year Boundary Errors:</strong> Inaccurate date handling of February 29th births leads to legal ambiguity.</li>
          <li><strong>Delays & High Human Error:</strong> Manual checking of paper applications is slow, inconsistent, and lacks an automated audit trail.</li>
          <li><strong>Lack of Guidance:</strong> Underage citizens are rejected without being informed of their exact remaining wait time or registration steps.</li>
        </ul>
      </div>
    </div>

    <div class="card card-green">
      <div class="card-title">💡 The Automated Solution</div>
      <div class="card-desc">
        <ul>
          <li><strong>Exact Chronological Delta:</strong> Calculates exact age down to Years, Months, and Days using day-borrowing leap-year logic.</li>
          <li><strong>Multi-Factor Legal Verification:</strong> Assesses age, recognized citizenship, and mental/legal competence simultaneously.</li>
          <li><strong>Dynamic Countdown Engine:</strong> Computes exact days remaining until the 18th milestone for underage citizens.</li>
          <li><strong>Printable Official Verification Slip:</strong> Generates instant printable evaluation certificates with QR/verification stamp styling.</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="slide-footer">
    <span>Automated Voting Eligibility Checker System</span>
    <span>Slide 2</span>
  </div>
</div>

<!-- SLIDE 3: LEGAL & STATUTORY FRAMEWORK -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-category">Statutory Compliance</div>
    <h1 class="slide-title">Constitutional & Statutory Legal Framework</h1>
    <div class="slide-subtitle">Algorithmic alignment with constitutional election laws</div>
  </div>

  <div class="grid-3">
    <div class="card card-blue">
      <div class="card-title card-title-blue">📜 Article 326 of Constitution</div>
      <div class="card-desc">
        Establishes <strong>Universal Adult Suffrage</strong> in India for elections to the Lok Sabha and State Legislative Assemblies for every citizen possessing qualifying age.
      </div>
    </div>

    <div class="card card-blue">
      <div class="card-title card-title-blue">⚖️ 61st Amendment Act, 1988</div>
      <div class="card-desc">
        Lowered the constitutional minimum voting age in India from <strong>21 years to 18 years</strong> (enacted March 28, 1989), creating the benchmark used in this engine.
      </div>
    </div>

    <div class="card card-blue">
      <div class="card-title card-title-blue">🛡️ RPA Act 1950 & Disqualifications</div>
      <div class="card-desc">
        Section 19 governs electoral roll enrollment. Disqualifies individuals declared to be of <strong>unsound mind</strong> by a competent court or guilty of corrupt practices.
      </div>
    </div>
  </div>

  <div style="margin-top: 6mm;">
    <div class="card">
      <div class="card-title">🏛️ Direct Electoral Integration Guidance (Form 6)</div>
      <div class="card-desc">
        For applicants aged &ge; 18 who are eligible but lack a Voter ID card, the application provides direct statutory guidance to enroll on the <strong>National Voter Services Portal (voters.eci.gov.in)</strong> via <strong>Form 6</strong>.
      </div>
    </div>
  </div>

  <div class="slide-footer">
    <span>Automated Voting Eligibility Checker System</span>
    <span>Slide 3</span>
  </div>
</div>

<!-- SLIDE 4: SYSTEM ARCHITECTURE & LOGIC PIPELINE -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-category">System Architecture</div>
    <h1 class="slide-title">System Workflow & Evaluation Pipeline</h1>
    <div class="slide-subtitle">Three-tier architecture from raw applicant input to official decision</div>
  </div>

  <div class="grid-3" style="align-items: center;">
    <div>
      <div class="flow-step">
        <div style="font-weight:700; color:#0f172a;">Tier 1: Input & Sanitization</div>
        <div style="font-size:9pt; color:#64748b; margin-top:2px;">Name, DoB, Citizenship, State</div>
      </div>
      <div class="flow-arrow">&darr;</div>
      <div class="flow-step" style="border-color:#eab308; background:#fefce8;">
        <div style="font-weight:700; color:#854d0e;">Sanitization Guard</div>
        <div style="font-size:9pt; color:#a16207; margin-top:2px;">Rejects future dates & empty inputs</div>
      </div>
    </div>

    <div>
      <div class="flow-step" style="border-color:#0284c7; background:#f0f9ff;">
        <div style="font-weight:700; color:#0369a1;">Tier 2: Chronological Engine</div>
        <div style="font-size:9pt; color:#0284c7; margin-top:2px;">Calculates exact &Delta;Y, &Delta;M, &Delta;D with leap month borrow logic</div>
      </div>
      <div class="flow-arrow">&darr;</div>
      <div class="flow-step" style="border-color:#6366f1; background:#eef2ff;">
        <div style="font-weight:700; color:#4338ca;">Statutory Gate</div>
        <div style="font-size:9pt; color:#4f46e5; margin-top:2px;">Age &ge; 18 AND Citizen AND Sound Mind</div>
      </div>
    </div>

    <div>
      <div class="flow-step" style="border-color:#16a34a; background:#f0fdf4;">
        <div style="font-weight:700; color:#15803d;">Tier 3: Output & Persistence</div>
        <div style="font-size:9pt; color:#166534; margin-top:2px;">Instant UI Badges + Form 6 / Countdown</div>
      </div>
      <div class="flow-arrow">&darr;</div>
      <div class="flow-step">
        <div style="font-weight:700; color:#0f172a;">Audit & Export</div>
        <div style="font-size:9pt; color:#64748b; margin-top:2px;">Printable Slip + LocalStorage + CSV Download</div>
      </div>
    </div>
  </div>

  <div class="slide-footer">
    <span>Automated Voting Eligibility Checker System</span>
    <span>Slide 4</span>
  </div>
</div>

<!-- SLIDE 5: CHRONOLOGICAL ENGINE ALGORITHM -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-category">Core Algorithm</div>
    <h1 class="slide-title">Exact Chronological Age Delta Algorithm</h1>
    <div class="slide-subtitle">Mathematical formulation for fault-tolerant age verification</div>
  </div>

  <div class="grid-2">
    <div>
      <pre class="code-box">
// Core Chronological Algorithm Logic
let deltaY = refDate.getFullYear() - birthDate.getFullYear();
let deltaM = refDate.getMonth() - birthDate.getMonth();
let deltaD = refDate.getDate() - birthDate.getDate();

// Day borrow handling with leap year evaluation
if (deltaD &lt; 0) {
    deltaM--;
    const prevMonthDays = daysInMonth(refYear, refMonth - 1);
    deltaD += prevMonthDays;
}

// Month borrow handling
if (deltaM &lt; 0) {
    deltaY--;
    deltaM += 12;
}

const isEligible = (deltaY &gt;= 18) && isCitizen && isSoundMind;
      </pre>
    </div>

    <div class="card card-blue">
      <div class="card-title card-title-blue">Key Algorithmic Strengths</div>
      <div class="card-desc">
        <ul>
          <li><strong>Leap Year Precision:</strong> Implements <code>(Y%4==0 && Y%100!=0) || (Y%400==0)</code>. Handles February 29th leap babies seamlessly without crashing.</li>
          <li><strong>Day-Borrow Precision:</strong> Inspects the preceding month's exact calendar length (28, 29, 30, or 31 days) instead of using an inaccurate 30.4-day average.</li>
          <li><strong>Countdown Milestone:</strong> For ineligible applicants, computes <code>D_18 = Date(BirthYear + 18, BirthMonth, BirthDay)</code> and presents the countdown in exact days.</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="slide-footer">
    <span>Automated Voting Eligibility Checker System</span>
    <span>Slide 5</span>
  </div>
</div>

<!-- SLIDE 6: DUAL-STACK IMPLEMENTATION -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-category">System Modules</div>
    <h1 class="slide-title">Dual-Stack Software Implementation</h1>
    <div class="slide-subtitle">Delivered across both Web and Desktop GUI environments</div>
  </div>

  <div class="grid-2">
    <div class="card">
      <div class="card-title card-title-blue">🌐 Module A: Modern Web Application</div>
      <div class="card-desc">
        <ul>
          <li><strong>Technologies:</strong> Semantic HTML5, CSS3 Variables & Media Queries, Vanilla ES6 JavaScript.</li>
          <li><strong>Zero Dependencies:</strong> No heavy frameworks (React/Angular). Loads instantaneously in any web browser.</li>
          <li><strong>Features:</strong> Dark/Light mode theme switcher, live animated clock, print-optimized certificate modal, and CSV spreadsheet export.</li>
          <li><strong>Client-Side Storage:</strong> Caches evaluation logs in browser <code>localStorage</code> across sessions.</li>
        </ul>
      </div>
    </div>

    <div class="card">
      <div class="card-title card-title-green">🖥️ Module B: Python Desktop Application</div>
      <div class="card-desc">
        <ul>
          <li><strong>Technologies:</strong> Python 3.12, standard <code>tkinter</code> and <code>ttk</code> widget libraries.</li>
          <li><strong>Offline Standalone:</strong> Runs without active internet or pip dependencies on any evaluation lab computer.</li>
          <li><strong>Structured Inputs:</strong> Safe Day/Month/Year dropdown combo-boxes eliminating free-form typing errors.</li>
          <li><strong>CLI Automated Suite:</strong> Integrated <code>voting_checker_cli.py --test</code> command for immediate examiner verification.</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="slide-footer">
    <span>Automated Voting Eligibility Checker System</span>
    <span>Slide 6</span>
  </div>
</div>

<!-- SLIDE 7: KEY USER INTERFACE FEATURES -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-category">User Experience & UI Features</div>
    <h1 class="slide-title">Application Features & Innovations</h1>
    <div class="slide-subtitle">Engineered for accessibility, auditability, and ease of demonstration</div>
  </div>

  <div class="grid-4" style="margin-bottom: 5mm;">
    <div class="metric-box">
      <div class="metric-val">&lt; 1 sec</div>
      <div class="metric-label">Evaluation Latency</div>
    </div>
    <div class="metric-box">
      <div class="metric-val">0</div>
      <div class="metric-label">External Dependencies</div>
    </div>
    <div class="metric-box">
      <div class="metric-val">100%</div>
      <div class="metric-label">Pass Rate on Boundary Tests</div>
    </div>
    <div class="metric-box">
      <div class="metric-val">2</div>
      <div class="metric-label">Working Stacks (Web + GUI)</div>
    </div>
  </div>

  <div class="grid-3">
    <div class="card">
      <div class="card-title">🖨️ Printable Voter Slip</div>
      <div class="card-desc">Dedicated CSS <code>@media print</code> rule produces an official verification slip with applicant photo frame, seal, and signature line.</div>
    </div>
    <div class="card">
      <div class="card-title">📊 Session CSV Export</div>
      <div class="card-desc">Allows election officers and lab examiners to export all evaluated applicant records into Excel-compatible CSV files.</div>
    </div>
    <div class="card">
      <div class="card-title">🌓 Dark / Light Themes</div>
      <div class="card-desc">Fluid CSS custom properties provide comfortable visual contrast in any lighting environment.</div>
    </div>
  </div>

  <div class="slide-footer">
    <span>Automated Voting Eligibility Checker System</span>
    <span>Slide 7</span>
  </div>
</div>

<!-- SLIDE 8: TEST CASES & EXPERIMENTAL RESULTS -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-category">Testing & Verification</div>
    <h1 class="slide-title">Test Cases & Experimental Verification</h1>
    <div class="slide-subtitle">Rigorous validation across boundary, leap, and negative conditions</div>
  </div>

  <table class="ppt-table">
    <thead>
      <tr>
        <th style="width:12%;">Test ID</th>
        <th>Input Parameters</th>
        <th>Expected Output</th>
        <th>Actual Output</th>
        <th style="width:12%;">Status</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>TC-01</strong></td>
        <td>DoB: 2000-01-15, Citizen: Yes, Legal: Yes</td>
        <td>Age: 26 yrs, Eligible</td>
        <td>ELIGIBLE (Green Badge)</td>
        <td><span class="badge-p">PASSED</span></td>
      </tr>
      <tr>
        <td><strong>TC-02</strong></td>
        <td>DoB: 2008-11-30, Ref: 2026-11-30</td>
        <td>Exact 18 yrs boundary</td>
        <td>ELIGIBLE (Pass)</td>
        <td><span class="badge-p">PASSED</span></td>
      </tr>
      <tr>
        <td><strong>TC-03</strong></td>
        <td>DoB: 2008-12-01, Ref: 2026-11-30</td>
        <td>17 yrs 11 mos 29 days, Ineligible</td>
        <td>NOT ELIGIBLE (Countdown active)</td>
        <td><span class="badge-p">PASSED</span></td>
      </tr>
      <tr>
        <td><strong>TC-04</strong></td>
        <td>DoB: 1999-05-10, Citizen: No</td>
        <td>Ineligible due to non-citizenship</td>
        <td>NOT ELIGIBLE (Pass)</td>
        <td><span class="badge-p">PASSED</span></td>
      </tr>
      <tr>
        <td><strong>TC-05</strong></td>
        <td>DoB: 2008-02-29 (Leap day birth)</td>
        <td>Accurate leap milestone calculation</td>
        <td>ELIGIBLE (Pass)</td>
        <td><span class="badge-p">PASSED</span></td>
      </tr>
      <tr>
        <td><strong>TC-06</strong></td>
        <td>DoB: 2030-01-01 (Future date)</td>
        <td>Form error: date cannot be future</td>
        <td>Validation Error (Rejected)</td>
        <td><span class="badge-p">PASSED</span></td>
      </tr>
    </tbody>
  </table>

  <div class="slide-footer">
    <span>Automated Voting Eligibility Checker System</span>
    <span>Slide 8</span>
  </div>
</div>

<!-- SLIDE 9: DEPLOYMENT & REPOSITORY -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-category">Cloud & Version Control</div>
    <h1 class="slide-title">Deployment & Open-Source Repository</h1>
    <div class="slide-subtitle">Cloud hosted for global accessibility with active GitHub integration</div>
  </div>

  <div class="grid-2">
    <div class="card card-blue">
      <div class="card-title card-title-blue">🐙 GitHub Repository</div>
      <div class="card-desc">
        <ul>
          <li><strong>Repository URL:</strong> <a href="https://github.com/Ranu229/voting-eligibility-checker" style="color:#0284c7; text-decoration:none; font-weight:700;">github.com/Ranu229/voting-eligibility-checker</a></li>
          <li><strong>Branch:</strong> <code>main</code> (Production)</li>
          <li><strong>Version History:</strong> Clean git commit history with structured commit messages.</li>
          <li><strong>Included Assets:</strong> Code dossiers, technical report, CLI suite, and build configs.</li>
        </ul>
      </div>
    </div>

    <div class="card card-green">
      <div class="card-title card-title-green">⚡ Vercel Cloud Hosting</div>
      <div class="card-desc">
        <ul>
          <li><strong>Live URL:</strong> <code>voting-eligibility-checker.vercel.app</code></li>
          <li><strong>CI/CD Pipeline:</strong> Continuous deployment configured directly from GitHub <code>main</code> branch.</li>
          <li><strong>Edge CDN:</strong> Globally cached with sub-second response times worldwide.</li>
          <li><strong>Mobile Optimized:</strong> Instant access via smartphone browsers for field testing.</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="slide-footer">
    <span>Automated Voting Eligibility Checker System</span>
    <span>Slide 9</span>
  </div>
</div>

<!-- SLIDE 10: FUTURE SCOPE -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-category">System Roadmap</div>
    <h1 class="slide-title">Future Scope & Proposed Enhancements</h1>
    <div class="slide-subtitle">Pathways for scaling into production national electoral systems</div>
  </div>

  <div class="grid-3">
    <div class="card">
      <div class="card-title card-title-blue">1. ECI API Integration</div>
      <div class="card-desc">Direct linkage with Election Commission of India databases to automatically verify existing EPIC (Voter ID) registration status in real time.</div>
    </div>
    <div class="card">
      <div class="card-title card-title-blue">2. Biometric Verification</div>
      <div class="card-desc">Incorporating face recognition and fingerprint biometric authentication to prevent duplicate and proxy voting fraud.</div>
    </div>
    <div class="card">
      <div class="card-title card-title-blue">3. OCR Document Scanning</div>
      <div class="card-desc">Integration of Tesseract OCR to automatically parse birth certificates, passports, and Aadhaar cards for automatic field population.</div>
    </div>
  </div>

  <div class="slide-footer">
    <span>Automated Voting Eligibility Checker System</span>
    <span>Slide 10</span>
  </div>
</div>

<!-- SLIDE 11: CONCLUSION & THANK YOU -->
<div class="slide" style="background: linear-gradient(135deg, #0f172a 0%, #1e293b 60%, #0369a1 100%); color:#ffffff; justify-content:center; align-items:center; text-align:center;">
  <div class="title-badge" style="margin-bottom:15px;">Evaluation Ready</div>
  <h1 style="font-size:30pt; font-weight:800; margin:0 0 10px 0; color:#ffffff;">Thank You!</h1>
  <div style="font-size:14pt; color:#94a3b8; max-width:600px; margin-bottom:25px;">
    The Automated Voting Eligibility Checker is ready for viva voce questions and live demonstration.
  </div>

  <div style="background:rgba(255,255,255,0.08); border:1px solid rgba(255,255,255,0.15); border-radius:10px; padding:15px 30px; font-size:11pt; color:#e2e8f0;">
    <strong>Live Demo:</strong> voting-eligibility-checker.vercel.app &bull; <strong>GitHub:</strong> Ranu229 / voting-eligibility-checker
  </div>
</div>

</body>
</html>
"""
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    cmd = [
        EDGE_PATH,
        "--headless",
        "--disable-gpu",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={pdf_file}",
        html_file
    ]
    subprocess.run(cmd, check=True)
    print(f"Generated Presentation PDF: {pdf_file} (Size: {os.path.getsize(pdf_file):,} bytes)")

    if os.path.exists(html_file):
        os.remove(html_file)

if __name__ == "__main__":
    create_ppt_pdf()
