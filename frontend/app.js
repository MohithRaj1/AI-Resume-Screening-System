/**
 * CareerLens AI — Frontend Interactive Application Controller
 */

// Application State
const state = {
  currentResume: null,
  parsedResume: null,
  sampleResumes: [],
  sampleJobs: [],
  selectedFile: null,
  currentMatchResult: null,
  currentRoadmap: null
};

// DOM Elements
const elements = {
  navTabs: document.querySelectorAll('.nav-tab'),
  tabPanels: document.querySelectorAll('.tab-panel'),
  navProfileBtn: document.getElementById('nav-profile-btn'),
  navMatchBtn: document.getElementById('nav-match-btn'),
  navRecommendBtn: document.getElementById('nav-recommend-btn'),
  navRoadmapBtn: document.getElementById('nav-roadmap-btn'),

  // Upload elements
  dropzoneArea: document.getElementById('dropzone-area'),
  fileInput: document.getElementById('file-input'),
  browseBtn: document.getElementById('browse-btn'),
  fileSelectedBadge: document.getElementById('file-selected-badge'),
  selectedFilename: document.getElementById('selected-filename'),
  removeFileBtn: document.getElementById('remove-file-btn'),
  pasteToggleBtn: document.getElementById('paste-toggle-btn'),
  pasteAccordionBody: document.getElementById('paste-accordion-body'),
  rawResumeText: document.getElementById('raw-resume-text'),
  parseResumeBtn: document.getElementById('parse-resume-btn'),
  parseSpinner: document.getElementById('parse-spinner'),
  sampleResumesList: document.getElementById('sample-resumes-list'),

  // Profile elements
  candAvatar: document.getElementById('cand-avatar'),
  candName: document.getElementById('cand-name'),
  candExpLevel: document.getElementById('cand-exp-level'),
  candEmail: document.getElementById('cand-email'),
  candPhone: document.getElementById('cand-phone'),
  candLinkedin: document.getElementById('cand-linkedin'),
  candGithub: document.getElementById('cand-github'),
  candSummary: document.getElementById('cand-summary'),
  atsGaugeCircle: document.getElementById('ats-gauge-circle'),
  atsGaugeText: document.getElementById('ats-gauge-text'),
  candCategorizedSkills: document.getElementById('cand-categorized-skills'),
  candTotalSkillsCount: document.getElementById('cand-total-skills-count'),
  candExpYears: document.getElementById('cand-exp-years'),
  candDetectedRoles: document.getElementById('cand-detected-roles'),
  candEducationList: document.getElementById('cand-education-list'),
  candCertificationsList: document.getElementById('cand-certifications-list'),

  // Match elements
  presetJobSelect: document.getElementById('preset-job-select'),
  customJobTitle: document.getElementById('custom-job-title'),
  customJobExp: document.getElementById('custom-job-exp'),
  customJobDesc: document.getElementById('custom-job-desc'),
  runMatchBtn: document.getElementById('run-match-btn'),
  matchGaugeCircle: document.getElementById('match-gauge-circle'),
  matchGaugeText: document.getElementById('match-gauge-text'),
  matchVerdictBadge: document.getElementById('match-verdict-badge'),
  matchedTargetTitle: document.getElementById('matched-target-title'),
  matchSummaryDesc: document.getElementById('match-summary-desc'),
  barSkillVal: document.getElementById('bar-skill-val'),
  barSkillFill: document.getElementById('bar-skill-fill'),
  barTfidfVal: document.getElementById('bar-tfidf-val'),
  barTfidfFill: document.getElementById('bar-tfidf-fill'),
  barExpVal: document.getElementById('bar-exp-val'),
  barExpFill: document.getElementById('bar-exp-fill'),
  matchedSkillsCount: document.getElementById('matched-skills-count'),
  matchedSkillsPills: document.getElementById('matched-skills-pills'),
  missingSkillsCount: document.getElementById('missing-skills-count'),
  missingSkillsPills: document.getElementById('missing-skills-pills'),
  matchStrengthsList: document.getElementById('match-strengths-list'),

  // Recommendations elements
  recommendationsContainer: document.getElementById('recommendations-container'),
  recommendationsCount: document.getElementById('recommendations-count'),

  // Roadmap elements
  roadmapSummaryText: document.getElementById('roadmap-summary-text'),
  roadmapEstTime: document.getElementById('roadmap-est-time'),
  roadmapPrioritySkills: document.getElementById('roadmap-priority-skills'),
  roadmapPhasesTimeline: document.getElementById('roadmap-phases-timeline'),
  roadmapProjectsList: document.getElementById('roadmap-projects-list'),
  roadmapResumeTips: document.getElementById('roadmap-resume-tips'),

  // Toast
  toastContainer: document.getElementById('toast-container')
};

// Initialize Application
document.addEventListener('DOMContentLoaded', () => {
  setupEventListeners();
  loadSampleResumes();
  loadSampleJobs();
});

// Setup All UI Event Handlers
function setupEventListeners() {
  // Navigation Tabs
  elements.navTabs.forEach(tab => {
    tab.addEventListener('click', () => {
      const tabTarget = tab.dataset.tab;
      switchTab(tabTarget);
    });
  });

  // Drag & Drop
  elements.dropzoneArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    elements.dropzoneArea.classList.add('dragover');
  });

  elements.dropzoneArea.addEventListener('dragleave', () => {
    elements.dropzoneArea.classList.remove('dragover');
  });

  elements.dropzoneArea.addEventListener('drop', (e) => {
    e.preventDefault();
    elements.dropzoneArea.classList.remove('dragover');
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFileSelected(e.dataTransfer.files[0]);
    }
  });

  elements.browseBtn.addEventListener('click', () => {
    elements.fileInput.click();
  });

  elements.fileInput.addEventListener('change', (e) => {
    if (e.target.files && e.target.files[0]) {
      handleFileSelected(e.target.files[0]);
    }
  });

  elements.removeFileBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    state.selectedFile = null;
    elements.fileInput.value = '';
    elements.fileSelectedBadge.style.display = 'none';
  });

  // Paste Text Accordion Toggle
  elements.pasteToggleBtn.addEventListener('click', () => {
    const isHidden = elements.pasteAccordionBody.style.display === 'none';
    elements.pasteAccordionBody.style.display = isHidden ? 'block' : 'none';
  });

  // Analyze Resume Button
  elements.parseResumeBtn.addEventListener('click', handleParseResume);

  // Preset Job Selection
  elements.presetJobSelect.addEventListener('change', handlePresetJobChange);

  // Run Match Button
  elements.runMatchBtn.addEventListener('click', handleRunMatch);
}

// Switch Active Tab
function switchTab(tabId) {
  elements.navTabs.forEach(tab => {
    if (tab.dataset.tab === tabId) {
      tab.classList.add('active');
    } else {
      tab.classList.remove('active');
    }
  });

  elements.tabPanels.forEach(panel => {
    if (panel.id === tabId) {
      panel.classList.add('active');
    } else {
      panel.classList.remove('active');
    }
  });

  window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Show Toast Notification
function showToast(message, type = 'info') {
  const toast = document.createElement('div');
  toast.className = `toast ${type}`;
  toast.innerHTML = `<span>${message}</span>`;
  elements.toastContainer.appendChild(toast);

  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateX(50px)';
    setTimeout(() => toast.remove(), 300);
  }, 4000);
}

// File Selection Handler
function handleFileSelected(file) {
  state.selectedFile = file;
  elements.selectedFilename.textContent = file.name;
  elements.fileSelectedBadge.style.display = 'inline-flex';
  elements.rawResumeText.value = ''; // clear text if file selected
}

// Fetch Sample Resumes from API
async function loadSampleResumes() {
  try {
    const res = await fetch('/api/sample-resumes');
    const data = await res.json();
    if (data.samples) {
      state.sampleResumes = data.samples;
      renderSampleResumeCards();
    }
  } catch (err) {
    console.error('Error fetching sample resumes:', err);
  }
}

// Render 1-Click Demo Profiles
function renderSampleResumeCards() {
  elements.sampleResumesList.innerHTML = '';
  state.sampleResumes.forEach((sample, idx) => {
    const card = document.createElement('div');
    card.className = 'sample-card-item';
    
    let iconClass = 'ai-gradient';
    let iconText = 'AI';
    if (sample.filename.includes('full_stack')) {
      iconClass = 'web-gradient';
      iconText = 'FS';
    } else if (sample.filename.includes('data_analyst')) {
      iconClass = 'data-gradient';
      iconText = 'DA';
    }

    card.innerHTML = `
      <div class="sample-icon ${iconClass}">${iconText}</div>
      <div class="sample-meta">
        <div class="sample-name">${sample.title}</div>
        <div class="sample-skills">Click to test instant screening</div>
      </div>
      <button class="btn btn-sm btn-outline">Load</button>
    `;

    card.addEventListener('click', () => {
      loadSampleProfileDirectly(sample);
    });

    elements.sampleResumesList.appendChild(card);
  });
}

// Instant Load Sample Profile
async function loadSampleProfileDirectly(sample) {
  elements.rawResumeText.value = sample.text;
  elements.pasteAccordionBody.style.display = 'block';
  elements.selectedFilename.textContent = sample.filename;
  elements.fileSelectedBadge.style.display = 'inline-flex';
  state.selectedFile = null; // use text
  showToast(`Loaded ${sample.title}. Analyzing now...`, 'info');
  await handleParseResume();
}

// Fetch Industry Preset Jobs from API
async function loadSampleJobs() {
  try {
    const res = await fetch('/api/sample-jobs');
    const data = await res.json();
    if (data.jobs) {
      state.sampleJobs = data.jobs;
      populatePresetJobsSelect();
    }
  } catch (err) {
    console.error('Error fetching sample jobs:', err);
  }
}

// Populate Preset Jobs Select Dropdown
function populatePresetJobsSelect() {
  elements.presetJobSelect.innerHTML = '<option value="">-- Choose an Industry Preset Job Role --</option>';
  state.sampleJobs.forEach(job => {
    const opt = document.createElement('option');
    opt.value = job.id;
    opt.textContent = `${job.title} — ${job.company} (${job.location})`;
    elements.presetJobSelect.appendChild(opt);
  });
}

// Handle Preset Job Select change
function handlePresetJobChange() {
  const jobId = elements.presetJobSelect.value;
  if (!jobId) return;

  const job = state.sampleJobs.find(j => j.id === jobId);
  if (job) {
    elements.customJobTitle.value = job.title;
    elements.customJobExp.value = job.min_experience_years || 2;
    elements.customJobDesc.value = `${job.description}\n\nRequired Skills: ${job.required_skills.join(', ')}`;
  }
}

// Parse Resume API Call
async function handleParseResume() {
  const file = state.selectedFile;
  const rawText = elements.rawResumeText.value.trim();

  if (!file && !rawText) {
    showToast('Please upload a resume file or paste resume text.', 'error');
    return;
  }

  // UI Loading State
  elements.parseSpinner.style.display = 'inline-block';
  elements.parseResumeBtn.disabled = true;

  try {
    const formData = new FormData();
    if (file) {
      formData.append('file', file);
    } else {
      formData.append('raw_text', rawText);
    }

    const res = await fetch('/api/parse-resume', {
      method: 'POST',
      body: formData
    });

    const data = await res.json();
    if (!res.ok) {
      throw new Error(data.detail || 'Failed to parse resume');
    }

    state.parsedResume = data.parsed_resume;
    showToast('Resume parsed successfully!', 'success');

    // Unlock Tabs
    elements.navProfileBtn.disabled = false;
    elements.navMatchBtn.disabled = false;
    elements.navRecommendBtn.disabled = false;
    elements.navRoadmapBtn.disabled = false;

    // Render Profile UI
    renderCandidateProfile(state.parsedResume);

    // Automatically trigger recommendations
    fetchAndRenderRecommendations();

    // If preset job is not set, select the first job and run match
    if (!elements.presetJobSelect.value && state.sampleJobs.length > 0) {
      elements.presetJobSelect.value = state.sampleJobs[0].id;
      handlePresetJobChange();
    }
    handleRunMatch();

    // Switch to Profile Tab
    switchTab('tab-profile');

  } catch (err) {
    console.error(err);
    showToast(err.message, 'error');
  } finally {
    elements.parseSpinner.style.display = 'none';
    elements.parseResumeBtn.disabled = false;
  }
}

// Render Candidate Profile Data
function renderCandidateProfile(profile) {
  const pInfo = profile.personal_info || {};
  const exp = profile.experience || {};
  const skills = profile.skills || {};

  // Name & Avatar
  const name = pInfo.name || 'Candidate';
  elements.candName.textContent = name;
  const initials = name.split(' ').map(n => n[0]).join('').substring(0, 2).toUpperCase();
  elements.candAvatar.textContent = initials || 'CR';

  // Contact Chips
  elements.candEmail.innerHTML = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path><polyline points="22,6 12,13 2,6"></polyline></svg> ${pInfo.email || 'Not provided'}`;
  elements.candPhone.innerHTML = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path></svg> ${pInfo.phone || 'Not provided'}`;
  elements.candLinkedin.innerHTML = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path><rect x="2" y="9" width="4" height="12"></rect><circle cx="4" cy="4" r="2"></circle></svg> ${pInfo.linkedin || 'LinkedIn'}`;
  elements.candGithub.innerHTML = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"></path></svg> ${pInfo.github || 'GitHub'}`;

  // Experience level badge & Summary
  elements.candExpLevel.textContent = exp.experience_level || 'Professional';
  elements.candSummary.textContent = profile.summary || 'Summary extracted from resume.';

  // ATS Readiness Gauge
  const atsScore = profile.ats_readiness_score || 75;
  elements.atsGaugeText.textContent = `${atsScore}%`;
  elements.atsGaugeCircle.setAttribute('stroke-dasharray', `${atsScore}, 100`);

  // Categorized Skills
  elements.candTotalSkillsCount.textContent = skills.total_skills_count || 0;
  elements.candCategorizedSkills.innerHTML = '';

  const catDict = skills.categorized || {};
  for (const [catName, skillList] of Object.entries(catDict)) {
    const block = document.createElement('div');
    block.className = 'skill-category-block';
    
    const pillsHtml = skillList.map(s => `<span class="skill-pill">${s}</span>`).join('');
    block.innerHTML = `
      <div class="skill-cat-title">
        <span>${catName}</span>
        <span class="cat-count">${skillList.length} skills</span>
      </div>
      <div class="pills-container">${pillsHtml}</div>
    `;
    elements.candCategorizedSkills.appendChild(block);
  }

  // Experience & Detected Roles
  elements.candExpYears.textContent = exp.estimated_years || 0;
  elements.candDetectedRoles.innerHTML = '';
  (exp.roles_detected || []).forEach(role => {
    const tag = document.createElement('span');
    tag.className = 'role-tag';
    tag.textContent = role;
    elements.candDetectedRoles.appendChild(tag);
  });

  // Education
  elements.candEducationList.innerHTML = '';
  const eduList = profile.education || [];
  if (eduList.length === 0) {
    elements.candEducationList.innerHTML = '<p class="empty-hint">No explicit degrees parsed.</p>';
  } else {
    eduList.forEach(edu => {
      const item = document.createElement('div');
      item.className = 'education-item';
      item.innerHTML = `
        <div class="edu-degree">${edu.degree}</div>
        <div class="edu-inst">${edu.institution}</div>
        <div class="edu-year">${edu.year}</div>
      `;
      elements.candEducationList.appendChild(item);
    });
  }

  // Certifications & Projects
  elements.candCertificationsList.innerHTML = '';
  const certs = profile.certifications || [];
  const projs = profile.projects || [];

  if (certs.length === 0 && projs.length === 0) {
    elements.candCertificationsList.innerHTML = '<p class="empty-hint">No certificates or key projects detected.</p>';
  } else {
    certs.forEach(c => {
      const cItem = document.createElement('div');
      cItem.className = 'cert-item';
      cItem.innerHTML = `<div class="edu-degree">🎖 ${c}</div>`;
      elements.candCertificationsList.appendChild(cItem);
    });
    projs.forEach(p => {
      const pItem = document.createElement('div');
      pItem.className = 'cert-item';
      pItem.innerHTML = `
        <div class="edu-degree">🚀 ${p.title}</div>
        <div class="edu-inst">${p.description}</div>
      `;
      elements.candCertificationsList.appendChild(pItem);
    });
  }
}

// Run AI Match Simulator
async function handleRunMatch() {
  if (!state.parsedResume) {
    showToast('Please analyze a resume first.', 'error');
    return;
  }

  const jobTitle = elements.customJobTitle.value.trim() || 'Target Job Role';
  const jobDesc = elements.customJobDesc.value.trim();
  const minExp = parseInt(elements.customJobExp.value, 10) || 0;

  if (!jobDesc) {
    showToast('Please enter or select a job description.', 'error');
    return;
  }

  elements.runMatchBtn.disabled = true;

  try {
    const res = await fetch('/api/match-job', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        parsed_resume: state.parsedResume,
        job_title: jobTitle,
        job_description: jobDesc,
        min_experience_years: minExp
      })
    });

    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Match evaluation failed');

    state.currentMatchResult = data.match_results;
    renderMatchResults(jobTitle, data.match_results);

    // Also trigger roadmap generation for missing skills
    const missingSkills = data.match_results.skill_analysis.missing_skills || [];
    fetchAndRenderRoadmap(missingSkills, jobTitle);

  } catch (err) {
    console.error(err);
    showToast(err.message, 'error');
  } finally {
    elements.runMatchBtn.disabled = false;
  }
}

// Render Match Simulator Results
function renderMatchResults(jobTitle, match) {
  const overallScore = match.overall_match_score || 0;
  elements.matchGaugeText.textContent = `${overallScore}%`;
  elements.matchGaugeCircle.setAttribute('stroke-dasharray', `${overallScore}, 100`);

  // Verdict Badge
  elements.matchVerdictBadge.textContent = match.verdict;
  elements.matchVerdictBadge.className = `badge badge-lg badge-${match.verdict_badge}`;
  elements.matchedTargetTitle.textContent = `${jobTitle} Fit Analysis`;
  elements.matchSummaryDesc.textContent = `Overall fit evaluated at ${overallScore}%. Calculated from skill intersection, text similarity, and experience criteria.`;

  // Sub-scores
  const sub = match.sub_scores || {};
  elements.barSkillVal.textContent = `${sub.skill_match || 0}%`;
  elements.barSkillFill.style.width = `${sub.skill_match || 0}%`;

  elements.barTfidfVal.textContent = `${sub.content_similarity || 0}%`;
  elements.barTfidfFill.style.width = `${sub.content_similarity || 0}%`;

  elements.barExpVal.textContent = `${sub.experience_fit || 0}%`;
  elements.barExpFill.style.width = `${sub.experience_fit || 0}%`;

  // Matched Skills Pills
  const matched = match.skill_analysis.matched_skills || [];
  elements.matchedSkillsCount.textContent = matched.length;
  elements.matchedSkillsPills.innerHTML = matched.length === 0
    ? '<span class="empty-hint">No direct matching skills found.</span>'
    : matched.map(s => `<span class="skill-pill match-pill">✓ ${s}</span>`).join('');

  // Missing Skills Pills
  const missing = match.skill_analysis.missing_skills || [];
  elements.missingSkillsCount.textContent = missing.length;
  elements.missingSkillsPills.innerHTML = missing.length === 0
    ? '<span class="empty-hint text-success">Zero skill gaps detected! Fully matched.</span>'
    : missing.map(s => `<span class="skill-pill missing-pill">✕ ${s}</span>`).join('');

  // Candidate Strengths
  elements.matchStrengthsList.innerHTML = '';
  const strengths = match.candidate_strengths || [];
  if (strengths.length === 0) {
    elements.matchStrengthsList.innerHTML = '<li>Profile meets entry-level criteria.</li>';
  } else {
    strengths.forEach(s => {
      const li = document.createElement('li');
      li.textContent = s;
      elements.matchStrengthsList.appendChild(li);
    });
  }
}

// Fetch and Render Job Recommendations
async function fetchAndRenderRecommendations() {
  if (!state.parsedResume) return;

  try {
    const res = await fetch('/api/recommend-jobs', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(state.parsedResume)
    });

    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Failed to fetch recommendations');

    renderRecommendations(data.recommendations || []);
  } catch (err) {
    console.error('Recommendations error:', err);
  }
}

// Render Recommendations Grid
function renderRecommendations(jobs) {
  elements.recommendationsContainer.innerHTML = '';
  elements.recommendationsCount.textContent = `Showing ${jobs.length} ranked job opportunities`;

  jobs.forEach(job => {
    const card = document.createElement('div');
    card.className = 'card glass-card job-card';

    let badgeClass = 'badge-success';
    if (job.match_score < 60) badgeClass = 'badge-danger';
    else if (job.match_score < 75) badgeClass = 'badge-warning';

    const matchedPills = (job.matched_skills || []).slice(0, 5).map(s => `<span class="skill-pill match-pill">${s}</span>`).join('');
    const missingPills = (job.missing_skills || []).slice(0, 3).map(s => `<span class="skill-pill missing-pill">${s}</span>`).join('');

    card.innerHTML = `
      <div>
        <div class="job-card-header">
          <div>
            <h3 class="job-card-title">${job.title}</h3>
            <div class="job-card-company">${job.company}</div>
          </div>
          <span class="badge ${badgeClass} job-match-badge-score">${job.match_score}%</span>
        </div>

        <div class="job-meta-row">
          <span>📍 ${job.location}</span>
          <span>💰 ${job.salary_range}</span>
          <span>💼 ${job.seniority}</span>
        </div>

        <p class="job-card-desc">${job.description}</p>

        <div class="job-skills-section">
          <div class="job-skills-title">Matching Strengths:</div>
          <div class="pills-container">${matchedPills || '<span class="empty-hint">None</span>'}</div>
        </div>

        ${missingPills ? `
        <div class="job-skills-section">
          <div class="job-skills-title">Skills to Acquire:</div>
          <div class="pills-container">${missingPills}</div>
        </div>` : ''}
      </div>

      <div class="job-card-footer">
        <button class="btn btn-outline btn-block simulate-job-btn" data-job-id="${job.job_id}">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
          Simulate Detailed Match & Roadmap
        </button>
      </div>
    `;

    card.querySelector('.simulate-job-btn').addEventListener('click', () => {
      elements.presetJobSelect.value = job.job_id;
      handlePresetJobChange();
      handleRunMatch();
      switchTab('tab-match');
    });

    elements.recommendationsContainer.appendChild(card);
  });
}

// Fetch and Render Phased Career Learning Roadmap
async function fetchAndRenderRoadmap(missingSkills, targetRole) {
  try {
    const res = await fetch('/api/learning-roadmap', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        missing_skills: missingSkills,
        target_role: targetRole
      })
    });

    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Failed to generate roadmap');

    renderRoadmap(data.roadmap);
  } catch (err) {
    console.error('Roadmap error:', err);
  }
}

// Render Phased Roadmap in UI
function renderRoadmap(roadmap) {
  elements.roadmapSummaryText.textContent = roadmap.summary;
  elements.roadmapEstTime.textContent = roadmap.estimated_time_to_ready;

  // Priority Skills Badges
  elements.roadmapPrioritySkills.innerHTML = '';
  const skills = roadmap.priority_skills_to_learn || [];
  if (skills.length === 0) {
    elements.roadmapPrioritySkills.innerHTML = '<span class="empty-hint text-success">No critical skill gaps for this position!</span>';
  } else {
    skills.forEach(s => {
      const pill = document.createElement('span');
      pill.className = 'priority-pill';
      pill.textContent = `★ ${s}`;
      elements.roadmapPrioritySkills.appendChild(pill);
    });
  }

  // Phased Milestones Timeline
  elements.roadmapPhasesTimeline.innerHTML = '';
  (roadmap.phases || []).forEach(p => {
    const phaseItem = document.createElement('div');
    phaseItem.className = 'timeline-phase-item';
    
    const actionsHtml = (p.action_items || []).map(a => `<li>${a}</li>`).join('');
    const focusPills = (p.focus_skills || []).map(fs => `<span class="skill-pill extra-pill">${fs}</span>`).join(' ');

    phaseItem.innerHTML = `
      <div class="phase-header-row">
        <h4 class="phase-title">Phase ${p.phase_number}: ${p.phase_title}</h4>
        <span class="phase-duration">${p.duration}</span>
      </div>
      <div style="margin: 8px 0;"><strong>Core Focus:</strong> ${focusPills}</div>
      <ul class="phase-action-list">${actionsHtml}</ul>
    `;
    elements.roadmapPhasesTimeline.appendChild(phaseItem);
  });

  // Recommended Projects
  elements.roadmapProjectsList.innerHTML = '';
  (roadmap.recommended_projects || []).forEach(proj => {
    const pItem = document.createElement('div');
    pItem.className = 'project-blueprint-item';
    pItem.innerHTML = `<strong>Project Blueprint:</strong> ${proj}`;
    elements.roadmapProjectsList.appendChild(pItem);
  });

  // ATS Resume Tips
  elements.roadmapResumeTips.innerHTML = '';
  (roadmap.resume_tips || []).forEach(tip => {
    const li = document.createElement('li');
    li.textContent = tip;
    elements.roadmapResumeTips.appendChild(li);
  });
}
