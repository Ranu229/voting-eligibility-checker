# ACADEMIC PROJECT REPORT

## PROJECT TITLE:
# AUTOMATED VOTING ELIGIBILITY CHECKER & AGE VERIFICATION SYSTEM

---

### **Course / Degree:** Bachelor of Technology (B.Tech) / BCA / B.Sc (Computer Science / IT)
### **Subject:** Software Engineering / Python Lab / Web Development Mini-Project
### **Academic Year:** 2026 – 2027
### **Status:** Completed & Fully Working

---

## TABLE OF CONTENTS
1. [Abstract](#1-abstract)
2. [Introduction & Background](#2-introduction--background)
3. [Legal & Statutory Framework](#3-legal--statutory-framework)
4. [Problem Statement & Objectives](#4-problem-statement--objectives)
5. [System Requirements Specifications](#5-system-requirements-specifications)
6. [System Architecture & Logic Flow](#6-system-architecture--logic-flow)
7. [Algorithmic Design (Chronological Age Calculation)](#7-algorithmic-design)
8. [Module Description & Implementation](#8-module-description--implementation)
9. [Test Cases & Experimental Results](#9-test-cases--experimental-results)
10. [Advantages & Future Enhancements](#10-advantages--future-enhancements)
11. [Conclusion](#11-conclusion)
12. [College Viva Voce: Top 15 Questions & Answers](#12-college-viva-voce-top-15-questions--answers)

---

## 1. Abstract
The **Automated Voting Eligibility Checker System** is a software solution designed to verify and evaluate an individual's legal eligibility to cast a vote in democratic elections. The project implements multi-tier statutory verification: minimum age threshold calculation (\(\ge 18\) years), citizenship status, and statutory non-disqualification conditions. 

The system features both an **interactive Web Application** (HTML5, CSS3, JavaScript) and a **Desktop GUI Application** (Python 3.12 + Tkinter). Key functionalities include exact chronological age computation down to years, months, and days, dynamic countdowns for underage applicants to their 18th birthday, verification log maintenance via browser local storage with CSV export, and printable official evaluation slips.

---

## 2. Introduction & Background
Democracy relies fundamentally on universal adult franchise. Before any citizen can participate in elections or enroll in the electoral register, their eligibility must be rigorously validated against statutory benchmarks. Manual scrutiny of birth records and electoral qualifications is often prone to human error, delays, and inconsistent calculations across varying month lengths and leap years.

This project delivers an automated, fault-tolerant computerized system to evaluate applicant eligibility instantaneously.

---

## 3. Legal & Statutory Framework
The core algorithmic rules of this application adhere to constitutional and legislative norms:

1. **Article 326 of the Constitution of India**:
   Elections to the House of the People and Legislative Assemblies of States shall be on the basis of adult suffrage.
2. **The Constitution (Sixty-First Amendment) Act, 1988**:
   Lowered the minimum voting age in India from 21 years to **18 years**.
3. **The Representation of the People Act, 1950 (Section 19)**:
   Specifies that every person who is not less than 18 years of age on the qualifying date and is ordinarily resident in a constituency is entitled to be registered in the electoral roll.
4. **Disqualifications**:
   Individuals declared to be of unsound mind by a competent court or disqualified for corrupt electoral practices are barred from franchise.

---

## 4. Problem Statement & Objectives

### Problem Statement:
Determine instantly, transparently, and accurately whether an individual is legally qualified to vote, calculating exact remaining days if underage, and providing actionable enrollment guidance.

### Objectives:
1. Implement a precise chronological age calculation algorithm that accommodates leap years, varying month lengths, and boundary dates.
2. Validate citizenship and statutory mental/legal competence.
3. Provide an intuitive, modern user interface accessible via any web browser.
4. Provide an offline desktop GUI application using Python and Tkinter.
5. Generate an official, printable voter eligibility certificate / verification slip.
6. Provide session logging with CSV export capabilities for record-keeping.

---

## 5. System Requirements Specifications

### 5.1 Software Requirements
* **Operating System**: Windows 10/11, macOS, or Linux.
* **Web Runtime**: Any standard modern web browser (Google Chrome, Mozilla Firefox, Microsoft Edge).
* **Python Runtime**: Python 3.8 to 3.12+ (Standard Library only; zero external pip dependencies).
* **Libraries / Modules Used**:
  * Python: `tkinter`, `ttk`, `datetime`, `sys`, `argparse`.
  * Web: HTML5, CSS3 (CSS Variables, Flexbox/Grid, Print Media), ES6 JavaScript.

### 5.2 Hardware Requirements
* **Processor**: Intel Core i3 / AMD Ryzen 3 or higher.
* **RAM**: 2 GB RAM minimum.
* **Storage**: Under 10 MB free disk space.
* **Display**: Minimum screen resolution of 1024 x 768 pixels.

---

## 6. System Architecture & Logic Flow

```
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
```

---

## 7. Algorithmic Design

### Exact Chronological Age Delta Algorithm
Calculating age simply by `Current_Year - Birth_Year` is mathematically flawed because it ignores whether the applicant's birthday has passed in the current year.

**Algorithm Steps:**
1. Let \(D_{ref}\) be the reference date (Today) and \(D_{birth}\) be the birth date.
2. Initialize:
   $$\Delta \text{Years} = \text{Year}(D_{ref}) - \text{Year}(D_{birth})$$
   $$\Delta \text{Months} = \text{Month}(D_{ref}) - \text{Month}(D_{birth})$$
   $$\Delta \text{Days} = \text{Day}(D_{ref}) - \text{Day}(D_{birth})$$
3. If \(\Delta \text{Days} < 0\):
   * Decrement \(\Delta \text{Months}\) by 1.
   * Add the number of days in the previous month of \(D_{ref}\) to \(\Delta \text{Days}\).
   * Note: If the previous month was February, evaluate leap year status:
     $$\text{IsLeap}(Y) = (Y \pmod 4 == 0 \land Y \pmod{100} \ne 0) \lor (Y \pmod{400} == 0)$$
4. If \(\Delta \text{Months} < 0\):
   * Decrement \(\Delta \text{Years}\) by 1.
   * Add 12 to \(\Delta \text{Months}\).
5. If \(\Delta \text{Years} \ge 18\), set `Age_Eligible = TRUE`, else `FALSE`.
6. If `Age_Eligible == FALSE`, compute 18th birthday date:
   $$D_{18} = \text{Date}(\text{Year}(D_{birth}) + 18, \text{Month}(D_{birth}), \text{Day}(D_{birth}))$$
   $$\text{DaysRemaining} = D_{18} - D_{ref}$$

---

## 8. Module Description & Implementation

### 8.1 Web Application Module (`index.html`, `style.css`, `app.js`)
* **Presentation**: Responsive layout with customizable light/dark themes, semantic cards, and live clock.
* **Validation**: Real-time error handling with inline error messages for missing fields or future dates.
* **Slip Modal**: Generates a printable verification document with official seals, signature fields, and border layout optimized for `@media print`.
* **Session Storage**: Automatically caches records in browser `localStorage` and generates downloadable `.csv` spreadsheets.

### 8.2 Python Desktop Application (`voting_checker_gui.py`)
* Implements Tkinter's native `ttk` widget library.
* Avoids free-form date errors by providing structured Day (1–31), Month (Jan–Dec), and Year dropdowns.
* Generates formatted text reports with a file save dialog.

### 8.3 Python Terminal Application (`voting_checker_cli.py`)
* Implements an automated `--test` runner validating 5 boundary conditions.
* Windows CLI compatible with UTF-8 / safe ASCII rendering.

---

## 9. Test Cases & Experimental Results

| Test ID | Input Parameters | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | DoB: 2000-01-15, Citizen: Yes, Legal: Yes | Age: 26 yrs, Eligible | ELIGIBLE (Pass) | **PASSED** |
| **TC-02** | DoB: 2008-11-30, Reference: 2026-11-30 | Exact 18 yrs, Eligible | ELIGIBLE (Pass) | **PASSED** |
| **TC-03** | DoB: 2008-12-01, Reference: 2026-11-30 | 17 yrs 11 mos 29 days, Ineligible | NOT ELIGIBLE (Pass) | **PASSED** |
| **TC-04** | DoB: 1999-05-10, Citizen: No | Ineligible due to citizenship | NOT ELIGIBLE (Pass) | **PASSED** |
| **TC-05** | DoB: 2008-02-29 (Leap baby) | Age calculated accurately without crash | ELIGIBLE (Pass) | **PASSED** |
| **TC-06** | DoB: 2030-01-01 (Future date) | Validation error: date cannot be future | Rejected with warning | **PASSED** |

---

## 10. Advantages & Future Enhancements

### Key Advantages:
1. **Zero External Dependencies**: Can be demonstrated on any examiner computer running standard Python or any browser without installing packages.
2. **Complete Boundary Handling**: Handles leap years, exact 18-year boundaries, and varying month lengths.
3. **Dual Stack Implementation**: Both Web and Desktop GUI versions available for demonstration.
4. **Audit Trail**: Verification log and export capabilities.

### Future Enhancements:
1. Integration with national electoral database APIs (e.g., ECI Voter API).
2. Face recognition and biometric voter authentication.
3. Cloud database synchronization (PostgreSQL / Firebase).

---

## 11. Conclusion
The Automated Voting Eligibility Checker successfully replaces error-prone manual evaluation with a reliable, mathematically rigorous, and user-friendly software solution. It fulfills all specified functional requirements and is ready for formal college examination and project viva.

---

## 12. College Viva Voce: Top 15 Questions & Answers

### Q1: What is the main objective of this project?
**Ans:** The project automates the verification of an individual's eligibility to vote under constitutional criteria (minimum age of 18, recognized citizenship, and legal mental competence).

### Q2: Under which Constitutional Article is voting eligibility defined in India?
**Ans:** Under **Article 326 of the Constitution of India**, which guarantees Universal Adult Suffrage.

### Q3: When was the voting age reduced from 21 to 18 in India?
**Ans:** By the **61st Constitutional Amendment Act, 1988** (which came into force in March 1989).

### Q4: Why can't we simply subtract the birth year from current year to check if age \(\ge 18\)?
**Ans:** Subtracting only years ignores whether the candidate's birthday has occurred in the current year. For example, if someone was born on December 30, 2008 and today is November 30, 2026, `2026 - 2008 = 18`, but they are actually only 17 years and 11 months old and not yet eligible.

### Q5: How does your algorithm handle leap years and February 29th?
**Ans:** The algorithm checks if `(year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)`. When borrowing days from February during age computation, it dynamically allocates 29 days for leap years and 28 for non-leap years. For someone born on Feb 29, their 18th birthday in a non-leap year is calculated as March 1st.

### Q6: What technologies were used to develop this project?
**Ans:** 
- **Web App**: HTML5, CSS3 (CSS Variables, Flexbox/Grid, Print Styles), Vanilla JavaScript (ES6).
- **Desktop Application**: Python 3.12 utilizing the standard `tkinter` and `ttk` graphical libraries.
- **CLI/Test Runner**: Python `datetime` and `argparse`.

### Q7: Why did you not use heavy external frameworks like React or Django?
**Ans:** By using Vanilla JavaScript and Python's built-in standard library, the application has zero external dependencies. It runs instantly on any evaluation PC or lab computer without needing `npm install` or `pip install`.

### Q8: What happens if an applicant is underage?
**Ans:** The system marks them as "NOT ELIGIBLE", calculates their exact age (Years, Months, Days), and displays a countdown to their 18th birthday along with the exact date they become eligible.

### Q9: What happens if an eligible applicant does not have a Voter ID card?
**Ans:** The system indicates that they are legally eligible to vote and advises them to submit **Form 6** on the National Voter Services Portal (voters.eci.gov.in) to get enrolled in the Electoral Roll.

### Q10: How is data stored in the Web version?
**Ans:** Verification history is stored in the browser's `localStorage` as JSON objects. This persists across page reloads without requiring a backend database.

### Q11: How does the CSV Export feature work?
**Ans:** JavaScript constructs a comma-separated text string with column headers, encodes it as a Data URI (`data:text/csv;charset=utf-8,`), and programmatically triggers an anchor tag download.

### Q12: How did you ensure responsive design?
**Ans:** Through CSS Media Queries (`@media (max-width: 900px)`), CSS Grid with `repeat(auto-fit, minmax(...))`, and Flexbox layouts that adapt smoothly from desktop screens to mobile displays.

### Q13: What security or validation rules did you implement?
**Ans:**
- Prohibition of future dates of birth.
- Mandatory field validations.
- HTML sanitization/escaping before rendering records in the table to prevent XSS (Cross-Site Scripting).

### Q14: How does the print functionality work?
**Ans:** We use a dedicated CSS `@media print` stylesheet. When the user clicks "Print Slip", only the `#slipPrintArea` remains visible while the form, headers, buttons, and backgrounds are hidden.

### Q15: How can this project be extended in the future?
**Ans:** By connecting to an official electoral roll database API, incorporating Aadhaar/biometric verification, and using OCR to automatically scan birth certificates or photo IDs.
