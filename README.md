# Automated Voting Eligibility Checker System 🗳️
> **Academic Mini-Project / Practical Lab Submission**  
> *Developed for College Evaluation, Lab Demonstration, and Viva Voce*

---

## 📌 1. Project Overview

The **Automated Voting Eligibility Checker** is a comprehensive software application designed to verify whether an individual meets statutory requirements to participate in democratic elections.

It implements multi-factor statutory validation rules based on **Article 326 of the Constitution of India** (Universal Adult Suffrage) and the **Representation of the People Act, 1950**:
1. **Age Requirement**: Applicant must be at least **18 years old** on the date of evaluation.
2. **Citizenship Requirement**: Applicant must be a recognized citizen of the host nation.
3. **Legal & Mental Capacity**: Applicant must be of sound mind and not disqualified by law on grounds of corrupt election practices.

The project is built in two distinct, working implementations to accommodate different college lab evaluation formats:
* **Modern Web Application** (`index.html`, `style.css`, `app.js`): Interactive browser-based UI with dark/light themes, print slips, and local session logging.
* **Python Desktop GUI & CLI** (`voting_checker_gui.py`, `voting_checker_cli.py`): Standalone Python application with zero external pip dependencies.

---

## 🚀 2. Quick Start / How to Run

### Method A: Web Application (Easiest - Any Browser)
No installation or server required.
1. Navigate to the project directory:
   ```
   c:\Users\HP\OneDrive\Desktop\Voting eligibility checker
   ```
2. Double-click `index.html` to open it in **Google Chrome**, **Microsoft Edge**, **Firefox**, or **Brave**.
3. *Alternative (Optional local server)*:
   ```bash
   python -m http.server 8000
   ```
   Then open `http://localhost:8000` in your browser.

---

### Method B: Python Desktop GUI (Tkinter)
Runs with standard Python 3.x (no `pip install` required):
```bash
python voting_checker_gui.py
```
* **Features**:
  * Dropdown selectors for Day, Month, and Year to eliminate invalid dates.
  * Instant status banners (Eligible in Green, Ineligible in Red).
  * Milestone countdown for underage applicants.
  * One-click "Save Verification Report (.txt)" to download an official slip.
  * "Load Sample Data" button to demonstrate during viva.

---

### Method C: Python Terminal / CLI Application
```bash
# Run interactive CLI mode:
python voting_checker_cli.py

# Run automated test suite (5 edge cases):
python voting_checker_cli.py --test
```

---

## 📁 3. Project File Structure

```text
Voting eligibility checker/
├── index.html                 # Modern responsive Web application interface
├── style.css                  # UI styling with CSS variables, print layout & dark mode
├── app.js                     # Core JavaScript logic, age delta math, storage & slip export
├── voting_checker_gui.py      # Python Desktop GUI application (Tkinter + TTK)
├── voting_checker_cli.py      # Python Terminal application with automated test runner
├── README.md                  # Project overview, setup instructions & guide
└── PROJECT_REPORT.md          # Complete academic college report with Viva Q&A
```

---

## 💡 4. Key Highlights & Features

| Feature | Description |
| :--- | :--- |
| **Chronological Precision** | Calculates exact age down to **Years, Months, and Days**, accounting for leap years and month length variations. |
| **Underage Countdown** | Displays the exact future date when an underage candidate turns 18 and the countdown of days remaining. |
| **Official Slip Generation** | Generates a printable verification slip formatted for PDF export or physical printing. |
| **History & CSV Export** | Logs all session checks in `localStorage` and supports 1-click **Export to CSV**. |
| **Zero Dependencies** | Python versions use only Python standard libraries (`tkinter`, `datetime`, `sys`, `argparse`). |
| **Dark / Light Mode** | Modern accessible theme toggle with local preference persistence. |
| **Viva Demo Presets** | "Load Sample Data" button allows quick demonstration to professors without manual typing. |

---

## 🧪 5. Test Cases & Verification Scenarios

| Test Case | Candidate Profile | Criteria Tested | Expected Result |
| :--- | :--- | :--- | :--- |
| **TC-01** | Born 2000-05-10, Citizen, Sound Mind | Exact adult age (26 yrs) | **ELIGIBLE** (Pass) |
| **TC-02** | Born exactly 18 years ago today | Boundary condition (Turns 18 today) | **ELIGIBLE** (Pass) |
| **TC-03** | Born 2009-08-20 (17 yrs old) | Underage candidate (< 18 yrs) | **NOT ELIGIBLE** (Shows days left) |
| **TC-04** | Born 1995-03-12, Non-Citizen | Citizenship disqualification | **NOT ELIGIBLE** (Non-Citizen) |
| **TC-05** | Born 2008-02-29 (Leap Day Baby) | Leap year edge case | **ELIGIBLE** (Correct leap year calculation) |

---

## 📚 6. College Submission Guidance

For your formal submission:
1. Print or convert [`PROJECT_REPORT.md`](file:///c:/Users/HP/OneDrive/Desktop/Voting%20eligibility%20checker/PROJECT_REPORT.md) to PDF.
2. Review the **Top 15 Viva Questions & Answers** located at the end of `PROJECT_REPORT.md` before your practical examination.
