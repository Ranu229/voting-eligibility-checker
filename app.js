/**
 * Voting Eligibility Checker - Core Application Script
 * Features:
 *  - Accurate chronological age evaluation (years, months, days)
 *  - Multi-factor statutory verification (age, citizenship, legal status)
 *  - Underage countdown to 18th birthday
 *  - Printable official verification slip
 *  - Local storage record log with CSV export
 *  - Dark/Light mode toggle
 *  - Live system clock
 */

document.addEventListener('DOMContentLoaded', () => {
  // Elements
  const voterForm = document.getElementById('voterForm');
  const fullNameInput = document.getElementById('fullName');
  const dobInput = document.getElementById('dob');
  const genderInput = document.getElementById('gender');
  const citizenshipInput = document.getElementById('citizenship');
  const stateInput = document.getElementById('state');
  const voterIdInput = document.getElementById('voterId');
  const legalSoundMindCheck = document.getElementById('legalSoundMind');
  const noCriminalCheck = document.getElementById('noCriminalDisqualification');

  // Action Buttons
  const btnSample = document.getElementById('btnSample');
  const btnReset = document.getElementById('btnReset');
  const btnTheme = document.getElementById('themeToggle');
  const liveClockEl = document.getElementById('liveClock');

  // Results Elements
  const emptyState = document.getElementById('emptyState');
  const evaluationContent = document.getElementById('evaluationContent');
  const statusBanner = document.getElementById('statusBanner');
  const statusIcon = document.getElementById('statusIcon');
  const statusTitle = document.getElementById('statusTitle');
  const statusDesc = document.getElementById('statusDesc');

  const ageYearsEl = document.getElementById('ageYears');
  const ageMonthsEl = document.getElementById('ageMonths');
  const ageDaysEl = document.getElementById('ageDays');
  const dobNoteEl = document.getElementById('dobNote');

  const criterionAge = document.getElementById('criterionAge');
  const criterionAgeText = document.getElementById('criterionAgeText');
  const criterionCitizenship = document.getElementById('criterionCitizenship');
  const criterionCitizenshipText = document.getElementById('criterionCitizenshipText');
  const criterionLegal = document.getElementById('criterionLegal');
  const criterionLegalText = document.getElementById('criterionLegalText');

  const underageNotice = document.getElementById('underageNotice');
  const countdownText = document.getElementById('countdownText');

  const recommendationTitle = document.getElementById('recommendationTitle');
  const recommendationList = document.getElementById('recommendationList');
  const btnPrintSlip = document.getElementById('btnPrintSlip');

  // History & Table
  const historyTableBody = document.getElementById('historyTableBody');
  const btnClearHistory = document.getElementById('btnClearHistory');
  const btnExportCSV = document.getElementById('btnExportCSV');

  // Modal Elements
  const slipModal = document.getElementById('slipModal');
  const btnExecutePrint = document.getElementById('btnExecutePrint');
  const btnCloseSlip = document.getElementById('btnCloseSlip');

  const slipName = document.getElementById('slipName');
  const slipDate = document.getElementById('slipDate');
  const slipDob = document.getElementById('slipDob');
  const slipAge = document.getElementById('slipAge');
  const slipCitizenship = document.getElementById('slipCitizenship');
  const slipState = document.getElementById('slipState');
  const slipVoterId = document.getElementById('slipVoterId');
  const slipOutcome = document.getElementById('slipOutcome');
  const slipSummaryText = document.getElementById('slipSummaryText');

  // Validation Error Fields
  const nameError = document.getElementById('nameError');
  const dobError = document.getElementById('dobError');
  const genderError = document.getElementById('genderError');
  const stateError = document.getElementById('stateError');

  // Max selectable date is today
  const today = new Date();
  const yyyy = today.getFullYear();
  const mm = String(today.getMonth() + 1).padStart(2, '0');
  const dd = String(today.getDate()).padStart(2, '0');
  dobInput.setAttribute('max', `${yyyy}-${mm}-${dd}`);

  // Current evaluation cache for print slip
  let currentResult = null;
  let sampleIndex = 0;

  // ----------------------------------------------------
  // 1. Live Clock & Theme Management
  // ----------------------------------------------------
  function updateClock() {
    const now = new Date();
    const options = {
      weekday: 'short',
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit'
    };
    liveClockEl.textContent = '🕒 ' + now.toLocaleDateString('en-US', options);
  }
  setInterval(updateClock, 1000);
  updateClock();

  // Dark Mode init
  if (localStorage.getItem('theme') === 'dark') {
    document.body.classList.add('dark-theme');
  }
  btnTheme.addEventListener('click', () => {
    document.body.classList.toggle('dark-theme');
    const isDark = document.body.classList.contains('dark-theme');
    localStorage.setItem('theme', isDark ? 'dark' : 'light');
  });

  // ----------------------------------------------------
  // 2. Exact Chronological Age Calculation
  // ----------------------------------------------------
  function calculateChronologicalAge(birthDate, referenceDate = new Date()) {
    let bYear = birthDate.getFullYear();
    let bMonth = birthDate.getMonth();
    let bDay = birthDate.getDate();

    let rYear = referenceDate.getFullYear();
    let rMonth = referenceDate.getMonth();
    let rDay = referenceDate.getDate();

    let years = rYear - bYear;
    let months = rMonth - bMonth;
    let days = rDay - bDay;

    if (days < 0) {
      // Borrow days from previous month
      months -= 1;
      // Days in previous month
      const prevMonth = new Date(rYear, rMonth, 0);
      days += prevMonth.getDate();
    }

    if (months < 0) {
      years -= 1;
      months += 12;
    }

    // Exact 18th Birthday
    const eighteenthBirthday = new Date(bYear + 18, bMonth, bDay);
    const msPerDay = 1000 * 60 * 60 * 24;
    const daysUntil18 = Math.ceil((eighteenthBirthday.getTime() - referenceDate.getTime()) / msPerDay);

    return {
      years,
      months,
      days,
      isAtLeast18: years >= 18,
      eighteenthBirthday,
      daysUntil18: Math.max(0, daysUntil18)
    };
  }

  // ----------------------------------------------------
  // 3. Form Validation & Eligibility Evaluation
  // ----------------------------------------------------
  function clearErrors() {
    nameError.textContent = '';
    dobError.textContent = '';
    genderError.textContent = '';
    stateError.textContent = '';
  }

  voterForm.addEventListener('submit', (e) => {
    e.preventDefault();
    clearErrors();

    const name = fullNameInput.value.trim();
    const dobValue = dobInput.value;
    const gender = genderInput.value;
    const citizenship = citizenshipInput.value;
    const state = stateInput.value;
    const voterId = voterIdInput.value.trim();
    const isSoundMind = legalSoundMindCheck.checked;
    const noCriminal = noCriminalCheck.checked;

    let hasError = false;

    if (!name) {
      nameError.textContent = 'Please enter full name.';
      hasError = true;
    }

    if (!dobValue) {
      dobError.textContent = 'Please select a valid date of birth.';
      hasError = true;
    } else {
      const birthDate = new Date(dobValue + 'T00:00:00');
      const now = new Date();
      now.setHours(23, 59, 59, 999);
      if (birthDate > now) {
        dobError.textContent = 'Date of birth cannot be in the future.';
        hasError = true;
      }
    }

    if (!gender) {
      genderError.textContent = 'Please select gender.';
      hasError = true;
    }

    if (!state) {
      stateError.textContent = 'Please select state / province.';
      hasError = true;
    }

    if (hasError) return;

    // Proceed to evaluation
    const birthDate = new Date(dobValue + 'T00:00:00');
    const ageResult = calculateChronologicalAge(birthDate);

    // Multi-factor eligibility determination
    const agePassed = ageResult.isAtLeast18;
    const citizenshipPassed = citizenship === 'Citizen';
    const legalPassed = isSoundMind && noCriminal;

    const isFullyEligible = agePassed && citizenshipPassed && legalPassed;

    // Build criteria messages
    const reasons = [];
    if (!agePassed) {
      reasons.push(`Under minimum age requirement (Current age: ${ageResult.years} yrs, ${ageResult.months} mos). Must be at least 18 years.`);
    }
    if (!citizenshipPassed) {
      reasons.push(`Non-citizens or foreign nationals are not permitted to vote under statutory electoral rules.`);
    }
    if (!legalPassed) {
      reasons.push(`Applicant does not meet mandatory legal sanity or electoral qualification criteria.`);
    }

    currentResult = {
      id: Date.now(),
      timestamp: new Date().toLocaleString(),
      name,
      dob: dobValue,
      gender,
      citizenship,
      state,
      voterId: voterId || 'None (New Applicant)',
      ageResult,
      isFullyEligible,
      reasons,
      agePassed,
      citizenshipPassed,
      legalPassed
    };

    renderEvaluation(currentResult);
    saveToHistory(currentResult);
  });

  // ----------------------------------------------------
  // 4. Render Evaluation Results to UI
  // ----------------------------------------------------
  function renderEvaluation(res) {
    emptyState.classList.add('hidden');
    evaluationContent.classList.remove('hidden');

    // Update Status Banner
    statusBanner.className = 'status-banner ' + (res.isFullyEligible ? 'eligible' : 'not-eligible');
    statusIcon.textContent = res.isFullyEligible ? '✅' : '❌';
    statusTitle.textContent = res.isFullyEligible ? 'ELIGIBLE TO VOTE' : 'NOT CURRENTLY ELIGIBLE';
    statusDesc.textContent = res.isFullyEligible
      ? 'Applicant fulfills all constitutional and statutory criteria to vote in general & state elections.'
      : 'Applicant failed one or more statutory eligibility criteria for electoral franchise.';

    // Chronological Age Counters
    animateValue(ageYearsEl, 0, res.ageResult.years, 600);
    animateValue(ageMonthsEl, 0, res.ageResult.months, 600);
    animateValue(ageDaysEl, 0, res.ageResult.days, 600);
    dobNoteEl.textContent = `Born on: ${res.dob} • Reference: Today (${today.toDateString()})`;

    // Criteria Breakdown
    updateCriteriaItem(
      criterionAge,
      criterionAgeText,
      res.agePassed,
      res.agePassed
        ? `Passed: Applicant is ${res.ageResult.years} years old (meets the 18+ threshold).`
        : `Failed: Applicant is ${res.ageResult.years} years old (requires 18 years minimum).`
    );

    updateCriteriaItem(
      criterionCitizenship,
      criterionCitizenshipText,
      res.citizenshipPassed,
      res.citizenshipPassed
        ? `Passed: Verified citizen of India / host nation.`
        : `Failed: Current status is "${res.citizenship}". Voting restricted to recognized citizens.`
    );

    updateCriteriaItem(
      criterionLegal,
      criterionLegalText,
      res.legalPassed,
      res.legalPassed
        ? `Passed: Satisfies mental competence and no disqualification declarations.`
        : `Failed: Marked as legally disqualified or of unsound mind.`
    );

    // Underage Countdown Card
    if (!res.agePassed) {
      underageNotice.classList.remove('hidden');
      const bDateStr = res.ageResult.eighteenthBirthday.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      });
      countdownText.innerHTML = `Applicant will turn 18 on <strong>${bDateStr}</strong> (in approximately <strong>${res.ageResult.daysUntil18} days</strong>).`;
    } else {
      underageNotice.classList.add('hidden');
    }

    // Recommendations & Next Steps
    recommendationList.innerHTML = '';
    if (res.isFullyEligible) {
      recommendationTitle.textContent = '🎉 Recommended Action / Next Steps:';
      if (res.voterId && res.voterId !== 'None (New Applicant)') {
        addListItem(recommendationList, 'You already have a registered Voter ID/EPIC. Verify your name in the active Electoral Roll.');
        addListItem(recommendationList, 'Find your assigned Polling Booth and Constituency on the official Election Commission portal.');
        addListItem(recommendationList, 'Remember to carry your Voter ID or alternative official government photo ID on polling day.');
      } else {
        addListItem(recommendationList, 'First-Time Voter: Fill out Form 6 online via the National Voter Services Portal (voters.eci.gov.in).');
        addListItem(recommendationList, 'Upload proof of age (birth certificate/Aadhaar) and proof of residence to complete registration.');
        addListItem(recommendationList, 'Download or print your Eligibility Verification Slip below for personal documentation.');
      }
    } else {
      recommendationTitle.textContent = '⚠️ Remedial Guidance:';
      res.reasons.forEach(reason => addListItem(recommendationList, reason));
      if (!res.agePassed) {
        addListItem(recommendationList, 'Advance Application: Under recent electoral reforms, youth who are 17+ can submit advance applications for voter roll enrollment.');
      }
      if (!res.citizenshipPassed) {
        addListItem(recommendationList, 'Consult nationality and naturalization guidelines with the Ministry of Home Affairs / Embassy.');
      }
    }

    // Scroll smoothly to result on smaller screens
    if (window.innerWidth < 900) {
      evaluationContent.scrollIntoView({ behavior: 'smooth' });
    }
  }

  function updateCriteriaItem(element, textElement, isPassed, message) {
    element.className = 'criteria-item ' + (isPassed ? 'pass' : 'fail');
    textElement.textContent = message;
  }

  function addListItem(parentUl, text) {
    const li = document.createElement('li');
    li.textContent = text;
    parentUl.appendChild(li);
  }

  function animateValue(obj, start, end, duration) {
    if (start === end) {
      obj.textContent = end;
      return;
    }
    let startTimestamp = null;
    const step = (timestamp) => {
      if (!startTimestamp) startTimestamp = timestamp;
      const progress = Math.min((timestamp - startTimestamp) / duration, 1);
      obj.textContent = Math.floor(progress * (end - start) + start);
      if (progress < 1) {
        window.requestAnimationFrame(step);
      } else {
        obj.textContent = end;
      }
    };
    window.requestAnimationFrame(step);
  }

  // ----------------------------------------------------
  // 5. Sample Data Preset Loader (For quick viva/demo)
  // ----------------------------------------------------
  const sampleProfiles = [
    {
      name: 'Aarav Patel',
      dob: '2004-05-14',
      gender: 'Male',
      citizenship: 'Citizen',
      state: 'Maharashtra',
      voterId: 'IND8492041'
    },
    {
      name: 'Priya Sharma (Underage Candidate)',
      dob: '2009-08-20',
      gender: 'Female',
      citizenship: 'Citizen',
      state: 'Delhi',
      voterId: ''
    },
    {
      name: 'John Miller (Foreign National)',
      dob: '1998-11-03',
      gender: 'Male',
      citizenship: 'Non-Citizen',
      state: 'Karnataka',
      voterId: ''
    },
    {
      name: 'Sneha Reddy (Turning 18 this month)',
      dob: `${yyyy - 18}-${mm}-01`,
      gender: 'Female',
      citizenship: 'Citizen',
      state: 'Telangana',
      voterId: ''
    }
  ];

  btnSample.addEventListener('click', () => {
    const sample = sampleProfiles[sampleIndex % sampleProfiles.length];
    sampleIndex++;

    fullNameInput.value = sample.name;
    dobInput.value = sample.dob;
    genderInput.value = sample.gender;
    citizenshipInput.value = sample.citizenship;
    stateInput.value = sample.state;
    voterIdInput.value = sample.voterId;
    legalSoundMindCheck.checked = true;
    noCriminalCheck.checked = true;

    clearErrors();
    voterForm.dispatchEvent(new Event('submit'));
  });

  // Reset form
  btnReset.addEventListener('click', () => {
    voterForm.reset();
    clearErrors();
    emptyState.classList.remove('hidden');
    evaluationContent.classList.add('hidden');
    currentResult = null;
  });

  // ----------------------------------------------------
  // 6. Printable Slip Modal
  // ----------------------------------------------------
  btnPrintSlip.addEventListener('click', () => {
    if (!currentResult) return;

    slipName.textContent = currentResult.name;
    slipDate.textContent = currentResult.timestamp;
    slipDob.textContent = currentResult.dob;
    slipAge.textContent = `${currentResult.ageResult.years} Years, ${currentResult.ageResult.months} Months, ${currentResult.ageResult.days} Days`;
    slipCitizenship.textContent = currentResult.citizenship;
    slipState.textContent = currentResult.state;
    slipVoterId.textContent = currentResult.voterId;

    slipOutcome.textContent = currentResult.isFullyEligible ? 'ELIGIBLE' : 'NOT ELIGIBLE';
    slipOutcome.style.color = currentResult.isFullyEligible ? '#059669' : '#dc2626';

    slipSummaryText.textContent = currentResult.isFullyEligible
      ? `Applicant has been evaluated as FULLY ELIGIBLE to exercise democratic voting rights under universal adult suffrage criteria.`
      : `Applicant is NOT ELIGIBLE at current evaluation. Disqualification summary: ${currentResult.reasons.join(' | ')}`;

    slipModal.classList.remove('hidden');
  });

  btnCloseSlip.addEventListener('click', () => {
    slipModal.classList.add('hidden');
  });

  slipModal.addEventListener('click', (e) => {
    if (e.target === slipModal) {
      slipModal.classList.add('hidden');
    }
  });

  btnExecutePrint.addEventListener('click', () => {
    window.print();
  });

  // ----------------------------------------------------
  // 7. History & LocalStorage Management
  // ----------------------------------------------------
  const STORAGE_KEY = 'voting_eligibility_records';

  function getHistory() {
    try {
      const data = localStorage.getItem(STORAGE_KEY);
      return data ? JSON.parse(data) : [];
    } catch {
      return [];
    }
  }

  function saveToHistory(record) {
    const history = getHistory();
    // Keep max 25 records
    history.unshift(record);
    if (history.length > 25) history.pop();
    localStorage.setItem(STORAGE_KEY, JSON.stringify(history));
    renderHistoryTable();
  }

  function deleteRecord(id) {
    let history = getHistory();
    history = history.filter(r => r.id !== id);
    localStorage.setItem(STORAGE_KEY, JSON.stringify(history));
    renderHistoryTable();
  }

  function renderHistoryTable() {
    const history = getHistory();
    historyTableBody.innerHTML = '';

    if (history.length === 0) {
      historyTableBody.innerHTML = `
        <tr class="no-records">
          <td colspan="8" style="text-align: center; color: var(--text-muted); padding: 1.5rem;">
            No verification records in this session yet. Check an applicant above to log history!
          </td>
        </tr>`;
      return;
    }

    history.forEach(item => {
      const tr = document.createElement('tr');
      const badgeClass = item.isFullyEligible ? 'pass' : 'fail';
      const badgeText = item.isFullyEligible ? 'Eligible' : 'Not Eligible';

      tr.innerHTML = `
        <td><small>${item.timestamp}</small></td>
        <td><strong>${escapeHtml(item.name)}</strong></td>
        <td>${item.dob}</td>
        <td>${item.ageResult.years}y ${item.ageResult.months}m</td>
        <td>${item.citizenship}</td>
        <td>${item.state}</td>
        <td><span class="badge-tag ${badgeClass}">${badgeText}</span></td>
        <td>
          <button class="btn-del-record" data-id="${item.id}" title="Delete Record">✖</button>
        </td>
      `;
      historyTableBody.appendChild(tr);
    });

    // Attach delete listeners
    document.querySelectorAll('.btn-del-record').forEach(btn => {
      btn.addEventListener('click', (e) => {
        const id = parseInt(e.currentTarget.getAttribute('data-id'), 10);
        deleteRecord(id);
      });
    });
  }

  btnClearHistory.addEventListener('click', () => {
    if (confirm('Are you sure you want to clear all verification logs in this session?')) {
      localStorage.removeItem(STORAGE_KEY);
      renderHistoryTable();
    }
  });

  // Export CSV feature
  btnExportCSV.addEventListener('click', () => {
    const history = getHistory();
    if (history.length === 0) {
      alert('No verification history available to export.');
      return;
    }

    let csvContent = 'data:text/csv;charset=utf-8,';
    csvContent += 'Timestamp,Applicant Name,Date of Birth,Age Years,Age Months,Citizenship,State,Voter ID,Eligible\n';

    history.forEach(r => {
      const row = [
        `"${r.timestamp}"`,
        `"${r.name.replace(/"/g, '""')}"`,
        `"${r.dob}"`,
        r.ageResult.years,
        r.ageResult.months,
        `"${r.citizenship}"`,
        `"${r.state}"`,
        `"${r.voterId}"`,
        r.isFullyEligible ? 'ELIGIBLE' : 'NOT ELIGIBLE'
      ].join(',');
      csvContent += row + '\n';
    });

    const encodedUri = encodeURI(csvContent);
    const link = document.createElement('a');
    link.setAttribute('href', encodedUri);
    link.setAttribute('download', `voter_verification_log_${yyyy}${mm}${dd}.csv`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  });

  function escapeHtml(str) {
    return str
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#039;');
  }

  // Initial render of existing history
  renderHistoryTable();
});
