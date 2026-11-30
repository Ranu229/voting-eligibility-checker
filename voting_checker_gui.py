#!/usr/bin/env python3
"""
=============================================================================
Project Title: Voting Eligibility Checker (Desktop GUI Edition)
Technology: Python 3.12 + Tkinter / TTK (Zero external dependencies)
Academic Submission: College Practical / Mini-Project
=============================================================================
"""

import sys
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import date, datetime

# Configure standard console stdout encoding
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

MINIMUM_VOTING_AGE = 18

MONTH_NAMES = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

STATES = [
    "Delhi (NCT)", "Maharashtra", "Karnataka", "Uttar Pradesh",
    "Tamil Nadu", "Gujarat", "West Bengal", "Rajasthan",
    "Punjab", "Telangana", "Kerala", "Madhya Pradesh",
    "Bihar", "Haryana", "Andhra Pradesh", "Odisha", "Other"
]

class VotingCheckerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Automated Voting Eligibility Checker - College Project")
        self.root.geometry("860x720")
        self.root.minsize(780, 640)
        self.root.configure(bg="#f1f5f9")

        self.current_result = None
        self.sample_index = 0

        self._configure_styles()
        self._build_ui()

    def _configure_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        # Fonts & Colors
        style.configure(".", font=("Segoe UI", 10))
        style.configure("Header.TFrame", background="#1e3a8a")
        style.configure("Card.TFrame", background="#ffffff", relief="flat")
        
        style.configure("Primary.TButton",
                        font=("Segoe UI", 10, "bold"),
                        background="#2563eb",
                        foreground="#ffffff",
                        padding=6)
        style.map("Primary.TButton",
                  background=[("active", "#1d4ed8"), ("pressed", "#1e40af")])

        style.configure("Secondary.TButton",
                        font=("Segoe UI", 9),
                        background="#e2e8f0",
                        foreground="#0f172a",
                        padding=5)
        style.map("Secondary.TButton",
                  background=[("active", "#cbd5e1")])

        style.configure("Success.TButton",
                        font=("Segoe UI", 9, "bold"),
                        background="#10b981",
                        foreground="#ffffff",
                        padding=5)
        style.map("Success.TButton",
                  background=[("active", "#059669")])

    def _build_ui(self):
        # 1. Header Banner
        header = tk.Frame(self.root, bg="#1e3a8a", height=80)
        header.pack(fill="x", side="top")

        lbl_badge = tk.Label(header, text="E-GOVERNANCE SIMULATION PORTAL",
                             font=("Segoe UI", 8, "bold"),
                             fg="#bfdbfe", bg="#1e3a8a")
        lbl_badge.pack(anchor="w", padx=25, pady=(10, 0))

        lbl_title = tk.Label(header, text="Voting Eligibility & Verification System",
                             font=("Segoe UI", 16, "bold"),
                             fg="#ffffff", bg="#1e3a8a")
        lbl_title.pack(anchor="w", padx=25, pady=(0, 2))

        lbl_subtitle = tk.Label(header,
                                text="Statutory verification based on Article 326 of Constitution / Universal Adult Franchise",
                                font=("Segoe UI", 8),
                                fg="#93c5fd", bg="#1e3a8a")
        lbl_subtitle.pack(anchor="w", padx=25, pady=(0, 10))

        # 2. Main Content Split (Panels)
        main_container = tk.Frame(self.root, bg="#f1f5f9")
        main_container.pack(fill="both", expand=True, padx=20, pady=15)

        # Left Column: Form Card
        left_card = tk.LabelFrame(main_container, text=" Applicant Information Form ",
                                  font=("Segoe UI", 11, "bold"),
                                  bg="#ffffff", fg="#1e3a8a",
                                  padx=15, pady=12, relief="groove")
        left_card.pack(side="left", fill="both", expand=True, padx=(0, 10))

        # Full Name
        tk.Label(left_card, text="Full Name *", font=("Segoe UI", 9, "bold"), bg="#ffffff", fg="#334155").pack(anchor="w", pady=(2, 2))
        self.entry_name = ttk.Entry(left_card, font=("Segoe UI", 10))
        self.entry_name.pack(fill="x", pady=(0, 10))

        # Date of Birth
        tk.Label(left_card, text="Date of Birth *", font=("Segoe UI", 9, "bold"), bg="#ffffff", fg="#334155").pack(anchor="w", pady=(2, 2))
        dob_frame = tk.Frame(left_card, bg="#ffffff")
        dob_frame.pack(fill="x", pady=(0, 10))

        # Day combobox
        self.cb_day = ttk.Combobox(dob_frame, values=[str(d) for d in range(1, 32)], width=4, state="readonly")
        self.cb_day.set("1")
        self.cb_day.pack(side="left", padx=(0, 5))

        # Month combobox
        self.cb_month = ttk.Combobox(dob_frame, values=MONTH_NAMES, width=12, state="readonly")
        self.cb_month.set("January")
        self.cb_month.pack(side="left", padx=(0, 5))

        # Year combobox
        curr_year = date.today().year
        self.cb_year = ttk.Combobox(dob_frame, values=[str(y) for y in range(curr_year, 1919, -1)], width=7, state="readonly")
        self.cb_year.set("2000")
        self.cb_year.pack(side="left")

        # Citizenship
        tk.Label(left_card, text="Citizenship Status *", font=("Segoe UI", 9, "bold"), bg="#ffffff", fg="#334155").pack(anchor="w", pady=(2, 2))
        self.cb_citizen = ttk.Combobox(left_card,
                                       values=["Citizen of India (or Host Nation)", "Non-Citizen / Foreign National"],
                                       state="readonly")
        self.cb_citizen.set("Citizen of India (or Host Nation)")
        self.cb_citizen.pack(fill="x", pady=(0, 10))

        # State / Province
        tk.Label(left_card, text="State / Constituency *", font=("Segoe UI", 9, "bold"), bg="#ffffff", fg="#334155").pack(anchor="w", pady=(2, 2))
        self.cb_state = ttk.Combobox(left_card, values=STATES, state="readonly")
        self.cb_state.set("Delhi (NCT)")
        self.cb_state.pack(fill="x", pady=(0, 10))

        # Existing Voter ID
        tk.Label(left_card, text="Existing Voter ID / EPIC (Optional)", font=("Segoe UI", 9, "bold"), bg="#ffffff", fg="#334155").pack(anchor="w", pady=(2, 2))
        self.entry_voter_id = ttk.Entry(left_card, font=("Segoe UI", 10))
        self.entry_voter_id.pack(fill="x", pady=(0, 10))

        # Declarations
        dec_frame = tk.LabelFrame(left_card, text=" Legal Declarations ", font=("Segoe UI", 8, "bold"),
                                  bg="#f8fafc", fg="#64748b", padx=8, pady=5)
        dec_frame.pack(fill="x", pady=(5, 12))

        self.var_sound_mind = tk.BooleanVar(value=True)
        chk1 = tk.Checkbutton(dec_frame, text="Applicant is of sound mind and legally competent",
                              variable=self.var_sound_mind, bg="#f8fafc", font=("Segoe UI", 8))
        chk1.pack(anchor="w")

        self.var_not_disqualified = tk.BooleanVar(value=True)
        chk2 = tk.Checkbutton(dec_frame, text="Applicant is not barred by corrupt election practices",
                              variable=self.var_not_disqualified, bg="#f8fafc", font=("Segoe UI", 8))
        chk2.pack(anchor="w")

        # Action Buttons inside Form
        btn_frame = tk.Frame(left_card, bg="#ffffff")
        btn_frame.pack(fill="x", pady=(5, 0))

        btn_check = ttk.Button(btn_frame, text="Check Eligibility", style="Primary.TButton", command=self.check_eligibility)
        btn_check.pack(fill="x", pady=(0, 6))

        btn_sample = ttk.Button(btn_frame, text="🎲 Load Sample Data", style="Secondary.TButton", command=self.load_sample)
        btn_sample.pack(side="left", fill="x", expand=True, padx=(0, 4))

        btn_reset = ttk.Button(btn_frame, text="🔄 Reset Form", style="Secondary.TButton", command=self.reset_form)
        btn_reset.pack(side="right", fill="x", expand=True, padx=(4, 0))

        # Right Column: Result Panel
        right_card = tk.LabelFrame(main_container, text=" Verification Outcome & Breakdown ",
                                   font=("Segoe UI", 11, "bold"),
                                   bg="#ffffff", fg="#1e3a8a",
                                   padx=15, pady=12, relief="groove")
        right_card.pack(side="right", fill="both", expand=True, padx=(10, 0))

        # Status Banner Box
        self.lbl_status_banner = tk.Label(right_card, text="[READY FOR EVALUATION]\nEnter applicant details and click 'Check Eligibility'",
                                          font=("Segoe UI", 11, "bold"),
                                          bg="#e2e8f0", fg="#334155",
                                          padx=12, pady=12, relief="ridge")
        self.lbl_status_banner.pack(fill="x", pady=(0, 10))

        # Chronological Age Card
        age_box = tk.LabelFrame(right_card, text=" Calculated Age Breakdown ",
                                font=("Segoe UI", 8, "bold"), bg="#f8fafc", fg="#475569", padx=10, pady=8)
        age_box.pack(fill="x", pady=(0, 10))

        self.lbl_age_display = tk.Label(age_box, text="-- Years : -- Months : -- Days",
                                        font=("Segoe UI", 14, "bold"),
                                        bg="#f8fafc", fg="#2563eb")
        self.lbl_age_display.pack()

        self.lbl_dob_note = tk.Label(age_box, text="Reference: " + date.today().strftime("%d-%b-%Y"),
                                     font=("Segoe UI", 8), bg="#f8fafc", fg="#64748b")
        self.lbl_dob_note.pack()

        # Detailed Breakdown / Checklist
        chk_box = tk.LabelFrame(right_card, text=" Statutory Checklist ",
                                font=("Segoe UI", 8, "bold"), bg="#ffffff", fg="#475569", padx=10, pady=6)
        chk_box.pack(fill="x", pady=(0, 10))

        self.lbl_chk_age = tk.Label(chk_box, text="* Age (18+ requirement): Pending",
                                    font=("Segoe UI", 9), bg="#ffffff", fg="#475569", anchor="w")
        self.lbl_chk_age.pack(fill="x", pady=2)

        self.lbl_chk_citizen = tk.Label(chk_box, text="* Citizenship status: Pending",
                                        font=("Segoe UI", 9), bg="#ffffff", fg="#475569", anchor="w")
        self.lbl_chk_citizen.pack(fill="x", pady=2)

        self.lbl_chk_legal = tk.Label(chk_box, text="* Legal sanity & qualification: Pending",
                                      font=("Segoe UI", 9), bg="#ffffff", fg="#475569", anchor="w")
        self.lbl_chk_legal.pack(fill="x", pady=2)

        # Underage countdown label
        self.lbl_countdown = tk.Label(right_card, text="",
                                      font=("Segoe UI", 9, "bold"),
                                      bg="#fffbeb", fg="#b45309", padx=8, pady=5, relief="solid", bd=1)

        # Recommendations / Notes
        tk.Label(right_card, text="Summary & Recommendations:", font=("Segoe UI", 9, "bold"),
                 bg="#ffffff", fg="#1e3a8a").pack(anchor="w", pady=(5, 2))
        
        self.txt_notes = tk.Text(right_card, height=6, font=("Segoe UI", 9), wrap="word",
                                 bg="#f8fafc", relief="solid", bd=1)
        self.txt_notes.pack(fill="both", expand=True, pady=(0, 10))
        self.txt_notes.insert("end", "System is idle. Click 'Check Eligibility' or 'Load Sample Data' to proceed.")
        self.txt_notes.configure(state="disabled")

        # Save / Export button
        self.btn_save_slip = ttk.Button(right_card, text="💾 Save Verification Report (.txt)",
                                        style="Success.TButton",
                                        command=self.save_report, state="disabled")
        self.btn_save_slip.pack(fill="x")

        # 3. Status Bar
        status_bar = tk.Frame(self.root, bg="#e2e8f0", height=24)
        status_bar.pack(fill="x", side="bottom")
        tk.Label(status_bar, text="College Practical Project Submission • Python Tkinter Module",
                 font=("Segoe UI", 8), bg="#e2e8f0", fg="#475569").pack(side="left", padx=15)
        tk.Label(status_bar, text="Status: Ready",
                 font=("Segoe UI", 8), bg="#e2e8f0", fg="#475569").pack(side="right", padx=15)

    def calculate_exact_age(self, birth_date, ref_date):
        years = ref_date.year - birth_date.year
        months = ref_date.month - birth_date.month
        days = ref_date.day - birth_date.day

        if days < 0:
            months -= 1
            prev_m = 12 if ref_date.month == 1 else ref_date.month - 1
            prev_y = ref_date.year - 1 if ref_date.month == 1 else ref_date.year
            if prev_m in [1, 3, 5, 7, 8, 10, 12]:
                days_in_prev = 31
            elif prev_m in [4, 6, 9, 11]:
                days_in_prev = 30
            else:
                is_leap = (prev_y % 4 == 0 and prev_y % 100 != 0) or (prev_y % 400 == 0)
                days_in_prev = 29 if is_leap else 28
            days += days_in_prev

        if months < 0:
            years -= 1
            months += 12

        try:
            bday18 = date(birth_date.year + MINIMUM_VOTING_AGE, birth_date.month, birth_date.day)
        except ValueError:
            bday18 = date(birth_date.year + MINIMUM_VOTING_AGE, 3, 1)

        days_left = (bday18 - ref_date).days if bday18 > ref_date else 0

        return {
            "years": years,
            "months": months,
            "days": days,
            "eighteenth_birthday": bday18,
            "days_left": days_left,
            "is_age_eligible": years >= MINIMUM_VOTING_AGE
        }

    def check_eligibility(self):
        name = self.entry_name.get().strip()
        if not name:
            messagebox.showwarning("Validation Error", "Please enter applicant's full name.")
            self.entry_name.focus_set()
            return

        # Parse DoB
        try:
            day = int(self.cb_day.get())
            month = MONTH_NAMES.index(self.cb_month.get()) + 1
            year = int(self.cb_year.get())
            birth_date = date(year, month, day)
        except ValueError:
            messagebox.showerror("Invalid Date", "The selected date of birth is invalid (e.g., Feb 30). Please choose a valid calendar date.")
            return

        today = date.today()
        if birth_date > today:
            messagebox.showerror("Invalid Date", "Date of birth cannot be in the future.")
            return

        is_citizen = (self.cb_citizen.get() == "Citizen of India (or Host Nation)")
        state = self.cb_state.get()
        voter_id = self.entry_voter_id.get().strip()
        is_legal = self.var_sound_mind.get() and self.var_not_disqualified.get()

        age_info = self.calculate_exact_age(birth_date, today)
        age_passed = age_info["is_age_eligible"]
        is_fully_eligible = age_passed and is_citizen and is_legal

        self.current_result = {
            "name": name,
            "dob": birth_date,
            "age_info": age_info,
            "is_citizen": is_citizen,
            "state": state,
            "voter_id": voter_id or "Not Provided / New Applicant",
            "is_legal": is_legal,
            "is_fully_eligible": is_fully_eligible
        }

        # Update UI Banner
        if is_fully_eligible:
            self.lbl_status_banner.config(
                text="[ELIGIBLE TO VOTE] - PASSED\nApplicant meets all constitutional & statutory criteria.",
                bg="#dcfce7", fg="#15803d"
            )
        else:
            self.lbl_status_banner.config(
                text="[NOT CURRENTLY ELIGIBLE] - FAILED\nApplicant did not satisfy one or more legal requirements.",
                bg="#fee2e2", fg="#b91c1c"
            )

        # Update Age Display
        self.lbl_age_display.config(
            text=f"{age_info['years']} Years : {age_info['months']} Months : {age_info['days']} Days"
        )
        self.lbl_dob_note.config(
            text=f"Born: {birth_date.strftime('%d-%b-%Y')} • As of: {today.strftime('%d-%b-%Y')}"
        )

        # Update Checklist
        if age_passed:
            self.lbl_chk_age.config(text=f"[PASS] Age Requirement: {age_info['years']} yrs (>= 18 yrs)", fg="#15803d")
        else:
            self.lbl_chk_age.config(text=f"[FAIL] Age Requirement: {age_info['years']} yrs (Must be >= 18)", fg="#b91c1c")

        if is_citizen:
            self.lbl_chk_citizen.config(text="[PASS] Citizenship: Verified Citizen", fg="#15803d")
        else:
            self.lbl_chk_citizen.config(text="[FAIL] Citizenship: Foreign National / Non-Citizen", fg="#b91c1c")

        if is_legal:
            self.lbl_chk_legal.config(text="[PASS] Legal Competence: Sound Mind & Not Disqualified", fg="#15803d")
        else:
            self.lbl_chk_legal.config(text="[FAIL] Legal Competence: Disqualified under electoral statute", fg="#b91c1c")

        # Underage notice
        if not age_passed:
            bday_str = age_info["eighteenth_birthday"].strftime("%d-%b-%Y")
            self.lbl_countdown.config(
                text=f"Applicant turns 18 on {bday_str} ({age_info['days_left']} days remaining)."
            )
            self.lbl_countdown.pack(fill="x", pady=(0, 8), before=self.txt_notes)
        else:
            self.lbl_countdown.pack_forget()

        # Update Notes
        self.txt_notes.configure(state="normal")
        self.txt_notes.delete("1.0", "end")

        if is_fully_eligible:
            notes = (
                f"Applicant {name} is fully qualified to participate in elections.\n\n"
                f"- Electoral Constituency: {state}\n"
                f"- Voter Card Status: {voter_id if voter_id else 'New applicant (Submit Form 6 on NVSP)'}\n"
                f"- Recommendation: Check name in electoral roll and download voter slip."
            )
        else:
            disq = []
            if not age_passed:
                disq.append(f"Underage by {18 - age_info['years']} year(s)")
            if not is_citizen:
                disq.append("Non-citizen status")
            if not is_legal:
                disq.append("Statutory disqualification / legal incompetence")
            notes = (
                f"Applicant is disqualified due to:\n" +
                "\n".join([f" • {d}" for d in disq]) +
                "\n\nRemedial Action: Review electoral criteria or submit advance application if near 18."
            )

        self.txt_notes.insert("end", notes)
        self.txt_notes.configure(state="disabled")
        self.btn_save_slip.configure(state="normal")

    def load_sample(self):
        samples = [
            ("Aarav Mehta", 15, "August", 2002, "Citizen of India (or Host Nation)", "Maharashtra", "VTR9482103"),
            ("Pooja Nair (Underage 17)", 22, "November", 2009, "Citizen of India (or Host Nation)", "Karnataka", ""),
            ("John Davis (Foreigner)", 10, "April", 1996, "Non-Citizen / Foreign National", "Delhi (NCT)", "")
        ]
        s = samples[self.sample_index % len(samples)]
        self.sample_index += 1

        self.entry_name.delete(0, "end")
        self.entry_name.insert(0, s[0])
        self.cb_day.set(str(s[1]))
        self.cb_month.set(s[2])
        self.cb_year.set(str(s[3]))
        self.cb_citizen.set(s[4])
        self.cb_state.set(s[5])
        self.entry_voter_id.delete(0, "end")
        if s[6]:
            self.entry_voter_id.insert(0, s[6])
        self.var_sound_mind.set(True)
        self.var_not_disqualified.set(True)

        self.check_eligibility()

    def reset_form(self):
        self.entry_name.delete(0, "end")
        self.cb_day.set("1")
        self.cb_month.set("January")
        self.cb_year.set("2000")
        self.cb_citizen.set("Citizen of India (or Host Nation)")
        self.cb_state.set("Delhi (NCT)")
        self.entry_voter_id.delete(0, "end")
        self.var_sound_mind.set(True)
        self.var_not_disqualified.set(True)

        self.lbl_status_banner.config(
            text="[READY FOR EVALUATION]\nEnter applicant details and click 'Check Eligibility'",
            bg="#e2e8f0", fg="#334155"
        )
        self.lbl_age_display.config(text="-- Years : -- Months : -- Days")
        self.lbl_dob_note.config(text="Reference: " + date.today().strftime("%d-%b-%Y"))
        self.lbl_chk_age.config(text="* Age (18+ requirement): Pending", fg="#475569")
        self.lbl_chk_citizen.config(text="* Citizenship status: Pending", fg="#475569")
        self.lbl_chk_legal.config(text="* Legal sanity & qualification: Pending", fg="#475569")
        self.lbl_countdown.pack_forget()

        self.txt_notes.configure(state="normal")
        self.txt_notes.delete("1.0", "end")
        self.txt_notes.insert("end", "System reset. Enter details to begin.")
        self.txt_notes.configure(state="disabled")
        self.btn_save_slip.configure(state="disabled")
        self.current_result = None

    def save_report(self):
        if not self.current_result:
            return

        res = self.current_result
        age_info = res["age_info"]
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Documents", "*.txt"), ("All Files", "*.*")],
            initialfile=f"Voter_Eligibility_{res['name'].replace(' ', '_')}.txt"
        )
        if not filename:
            return

        report_content = f"""===================================================================
         OFFICIAL VOTING ELIGIBILITY EVALUATION SLIP
              E-Governance Simulation College Project
===================================================================
Applicant Name        : {res['name']}
Evaluation Date       : {date.today().strftime('%d-%B-%Y')}
Date of Birth         : {res['dob'].strftime('%d-%B-%Y')}
Chronological Age     : {age_info['years']} Years, {age_info['months']} Months, {age_info['days']} Days
Citizenship Status    : {'Recognized Citizen' if res['is_citizen'] else 'Foreign National'}
State / Constituency  : {res['state']}
Voter ID / EPIC       : {res['voter_id']}
Legal Competence      : {'Satisfied' if res['is_legal'] else 'Disqualified'}
-------------------------------------------------------------------
FINAL RESULT          : {'ELIGIBLE TO VOTE [PASS]' if res['is_fully_eligible'] else 'NOT ELIGIBLE [FAIL]'}
-------------------------------------------------------------------
System Notes:
- Evaluation conducted in accordance with universal adult suffrage rules.
- Article 326 of Constitution of India / Statutory Age 18+.
- Certified computer-generated report for academic project submission.
===================================================================
"""
        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(report_content)
            messagebox.showinfo("Export Successful", f"Verification slip successfully saved to:\n{filename}")
        except Exception as e:
            messagebox.showerror("Export Failed", f"Failed to save file: {str(e)}")


def main():
    root = tk.Tk()
    app = VotingCheckerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
