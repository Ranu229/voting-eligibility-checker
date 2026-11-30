#!/usr/bin/env python3
"""
=============================================================================
Project Title: Automated Voting Eligibility Checker (CLI Edition)
Academic Submission: Practical Lab / Mini-Project
Author: College Project Submission
Tech Stack: Python 3.x (Standard Library - datetime, sys, argparse)
=============================================================================
"""

import sys
from datetime import date, datetime
import argparse

# Configure UTF-8 for Windows console if supported
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

MINIMUM_VOTING_AGE = 18

class VotingEligibilityChecker:
    """
    Evaluates individual voter eligibility under statutory universal adult suffrage criteria:
    1. Minimum age >= 18 years
    2. Citizenship status
    3. Legal capacity & non-disqualification
    """

    def __init__(self, name: str, dob: date, is_citizen: bool = True, is_legally_competent: bool = True, reference_date: date = None):
        self.name = name.strip()
        self.dob = dob
        self.is_citizen = is_citizen
        self.is_legally_competent = is_legally_competent
        self.reference_date = reference_date or date.today()

    def calculate_exact_age(self):
        """
        Calculates exact chronological age (years, months, days)
        accounting for leap years and varying month lengths.
        """
        ref = self.reference_date
        birth = self.dob

        if birth > ref:
            raise ValueError("Date of birth cannot be in the future relative to the reference date.")

        years = ref.year - birth.year
        months = ref.month - birth.month
        days = ref.day - birth.day

        if days < 0:
            months -= 1
            # Days in the previous month of the reference date
            prev_month = 12 if ref.month == 1 else ref.month - 1
            prev_year = ref.year - 1 if ref.month == 1 else ref.year
            # Determine days in prev_month
            if prev_month in [1, 3, 5, 7, 8, 10, 12]:
                days_in_prev = 31
            elif prev_month in [4, 6, 9, 11]:
                days_in_prev = 30
            else:
                # February leap year check
                is_leap = (prev_year % 4 == 0 and prev_year % 100 != 0) or (prev_year % 400 == 0)
                days_in_prev = 29 if is_leap else 28
            days += days_in_prev

        if months < 0:
            years -= 1
            months += 12

        # Exact 18th Birthday
        try:
            eighteenth_bday = date(birth.year + MINIMUM_VOTING_AGE, birth.month, birth.day)
        except ValueError:
            # Handle Feb 29 leap baby turning 18 in non-leap year (March 1)
            eighteenth_bday = date(birth.year + MINIMUM_VOTING_AGE, 3, 1)

        days_until_18 = (eighteenth_bday - ref).days if eighteenth_bday > ref else 0

        return {
            "years": years,
            "months": months,
            "days": days,
            "eighteenth_birthday": eighteenth_bday,
            "days_until_18": days_until_18,
            "is_age_eligible": years >= MINIMUM_VOTING_AGE
        }

    def evaluate(self):
        """
        Evaluates full statutory eligibility and returns a structured dictionary.
        """
        age_info = self.calculate_exact_age()
        age_passed = age_info["is_age_eligible"]
        citizenship_passed = self.is_citizen
        legal_passed = self.is_legally_competent

        is_eligible = age_passed and citizenship_passed and legal_passed

        reasons = []
        if not age_passed:
            reasons.append(f"Underage: Candidate is {age_info['years']} years, {age_info['months']} months old. Minimum required age is {MINIMUM_VOTING_AGE}.")
        if not citizenship_passed:
            reasons.append("Citizenship: Only recognized citizens are eligible to vote.")
        if not legal_passed:
            reasons.append("Legal/Sanity: Disqualified under electoral competence regulations.")

        return {
            "name": self.name,
            "dob": self.dob,
            "reference_date": self.reference_date,
            "age_info": age_info,
            "is_eligible": is_eligible,
            "age_passed": age_passed,
            "citizenship_passed": citizenship_passed,
            "legal_passed": legal_passed,
            "reasons": reasons
        }


def print_banner():
    print("=" * 65)
    print("       [VOTER] AUTOMATED VOTING ELIGIBILITY CHECKER SYSTEM")
    print("         Academic Project for College Evaluation & Viva")
    print("=" * 65)


def display_result(result: dict):
    age_info = result["age_info"]
    print("\n" + "-" * 65)
    print(f" APPLICANT VERIFICATION REPORT: {result['name'].upper()}")
    print("-" * 65)
    print(f"  * Date of Birth    : {result['dob'].strftime('%d-%b-%Y')}")
    print(f"  * Evaluation Date  : {result['reference_date'].strftime('%d-%b-%Y')}")
    print(f"  * Chronological Age: {age_info['years']} Years, {age_info['months']} Months, {age_info['days']} Days")
    print(f"  * Citizenship      : {'Recognized Citizen [PASS]' if result['citizenship_passed'] else 'Non-Citizen [FAIL]'}")
    print(f"  * Legal Sanity     : {'Sound Mind / Qualified [PASS]' if result['legal_passed'] else 'Disqualified [FAIL]'}")
    print("-" * 65)

    if result["is_eligible"]:
        print("  >>> FINAL STATUS: [ELIGIBLE TO VOTE] [PASS]")
        print("  Next Steps: If not yet enrolled in the Electoral Roll, submit Form 6")
        print("              on the National Voter Services Portal (voters.eci.gov.in).")
    else:
        print("  >>> FINAL STATUS: [NOT ELIGIBLE] [FAIL]")
        print("  Disqualification Reasons:")
        for idx, reason in enumerate(result["reasons"], 1):
            print(f"    {idx}. {reason}")
        if not age_info["is_age_eligible"]:
            bday_str = age_info["eighteenth_birthday"].strftime("%d-%b-%Y")
            print(f"  Milestone Notice : Will become eligible on {bday_str}")
            print(f"                     ({age_info['days_until_18']} days remaining)")
    print("-" * 65 + "\n")


def run_interactive_mode():
    print_banner()
    try:
        name = input("\nEnter Applicant Full Name: ").strip()
        while not name:
            print("Name cannot be blank!")
            name = input("Enter Applicant Full Name: ").strip()

        # Date of birth input
        while True:
            dob_str = input("Enter Date of Birth (YYYY-MM-DD or DD/MM/YYYY): ").strip()
            parsed_date = None
            for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
                try:
                    parsed_date = datetime.strptime(dob_str, fmt).date()
                    break
                except ValueError:
                    continue
            if parsed_date:
                if parsed_date > date.today():
                    print("Error: Date of birth cannot be in the future. Try again.")
                else:
                    dob = parsed_date
                    break
            else:
                print("Invalid date format! Please use YYYY-MM-DD (e.g. 2004-08-15).")

        # Citizenship
        citizen_choice = input("Is the applicant a citizen of the country? (y/n, default 'y'): ").strip().lower()
        is_citizen = (citizen_choice != 'n')

        # Legal sanity / Disqualification
        sanity_choice = input("Is the applicant of sound mind & legally qualified? (y/n, default 'y'): ").strip().lower()
        is_competent = (sanity_choice != 'n')

        checker = VotingEligibilityChecker(name, dob, is_citizen, is_competent)
        res = checker.evaluate()
        display_result(res)

    except (KeyboardInterrupt, EOFError):
        print("\n\nOperation cancelled by user. Exiting...")
        sys.exit(0)


def run_test_suite():
    """
    Automated verification suite testing essential edge cases for college evaluation.
    """
    print_banner()
    print("RUNNING AUTOMATED TEST SUITE (Edge Cases & Verification)...")
    print("=" * 65)

    today_ref = date(2026, 11, 30)

    test_cases = [
        {
            "desc": "Case 1: Exactly 18 years old today (Born 2008-11-30)",
            "name": "Arjun Verma",
            "dob": date(2008, 11, 30),
            "is_citizen": True,
            "is_legal": True,
            "expected_eligible": True
        },
        {
            "desc": "Case 2: One day short of 18 (Born 2008-12-01)",
            "name": "Kavita Sen",
            "dob": date(2008, 12, 1),
            "is_citizen": True,
            "is_legal": True,
            "expected_eligible": False
        },
        {
            "desc": "Case 3: Adult (25 years) but Non-Citizen",
            "name": "David Brown",
            "dob": date(2001, 4, 15),
            "is_citizen": False,
            "is_legal": True,
            "expected_eligible": False
        },
        {
            "desc": "Case 4: Senior Citizen (65 years), fully eligible",
            "name": "Suresh Rao",
            "dob": date(1961, 3, 10),
            "is_citizen": True,
            "is_legal": True,
            "expected_eligible": True
        },
        {
            "desc": "Case 5: Leap Day Baby (Born 2008-02-29)",
            "name": "Meera Nair",
            "dob": date(2008, 2, 29),
            "is_citizen": True,
            "is_legal": True,
            "expected_eligible": True
        }
    ]

    all_passed = True
    for tc in test_cases:
        checker = VotingEligibilityChecker(
            name=tc["name"],
            dob=tc["dob"],
            is_citizen=tc["is_citizen"],
            is_legally_competent=tc["is_legal"],
            reference_date=today_ref
        )
        res = checker.evaluate()
        passed = (res["is_eligible"] == tc["expected_eligible"])
        status_label = "[PASS]" if passed else "[FAIL]"
        if not passed:
            all_passed = False

        print(f"{status_label} {tc['desc']}")
        print(f"         Result: {'ELIGIBLE' if res['is_eligible'] else 'NOT ELIGIBLE'} | "
              f"Age: {res['age_info']['years']}y {res['age_info']['months']}m {res['age_info']['days']}d")

    print("=" * 65)
    if all_passed:
        print(">>> ALL 5 TEST CASES PASSED SUCCESSFULLY! Core logic is verified. <<<")
    else:
        print(">>> SOME TESTS FAILED! Check logic. <<<")
    print("=" * 65)


def main():
    parser = argparse.ArgumentParser(description="Automated Voting Eligibility Checker (CLI)")
    parser.add_argument("--test", action="store_true", help="Run automated unit test cases")
    args = parser.parse_args()

    if args.test:
        run_test_suite()
    else:
        run_interactive_mode()


if __name__ == "__main__":
    main()
