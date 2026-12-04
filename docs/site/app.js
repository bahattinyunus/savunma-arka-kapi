(() => {
  'use strict';

  const DATA_URL = './companies.json';
  const STORAGE_KEY = 'savunma-arka-kapi-shortlist-v1';
  const MAX_TECH_CHIPS = 18;

  const CATEGORY_META = {
    'ai-autonomy': { emoji: '🤖', badge: 'Yapay Zeka & Otonomi', color: '#10b981' },
    'ew-rf-comms': { emoji: '📡', badge: 'Elektronik Harp, RF & Haberleşme', color: '#06b6d4' },
    'embedded-avionics': { emoji: '⚙️', badge: 'Gömülü Sistemler & Aviyonik', color: '#f59e0b' },
    'naval-space-aerospace': { emoji: '🚀', badge: 'Deniz, Uzay & Havacılık', color: '#8b5cf6' },
    'robotics-mechatronics-power': { emoji: '🦾', badge: 'Robotik, Mekatronik & Güç', color: '#ec4899' },
    'cyber-simulation-software': { emoji: '🔐', badge: 'Siber Güvenlik & Simülasyon', color: '#3b82f6' },
    'optics-laser-sensors': { emoji: '🔦', badge: 'Elektro-Optik, Lazer & Sensör', color: '#f43f5e' },
    'land-systems-testing': { emoji: '🛡️', badge: 'Kara Sistemleri & Test', color: '#14b8a6' },
  };

  const CSV_COLUMNS = [
    'id',
    'name',
    'category_name',
    'city',
    'location_detail',
    'size',
    'remote_policy',
    'focus_areas',
    'tech_stack',
    'website',
    'why_listed',
    'culture',
  ];

  function loadShortlist() {
    try {
      const raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return new Set();
      const parsed = JSON.parse(raw);
      return Array.isArray(parsed) ? new Set(parsed.map(String)) : new Set();
    } catch {
      return new Set();
    }
  }

  function saveShortlist(set) {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(Array.from(set)));
    } catch {
      // ignore storage quota / private mode restrictions
    }
  }

  const state = {
    catalog: null,
    companies: [],
    categories: [],
    query: '',
    category: 'all',
    city: '',
    remote: '',
    sort: 'default',
    selectedTechs: new Set(),
    userSkillsInput: '',
    shortlist: loadShortlist(),
    onlyShortlist: false,
    compareIds: [],
    activeModalCompanyId: null,
  };

  const dom = {
    kpiCompanies: document.getElementById('kpi-companies'),
    kpiCategories: document.getElementById('kpi-categories'),
    kpiCities: document.getElementById('kpi-cities'),
    kpiTechs: document.getElementById('kpi-techs'),
    searchInput: document.getElementById('search-input'),
    searchClear: document.getElementById('search-clear'),
    skillMatcherInput: document.getElementById('skill-matcher-input'),
    skillMatcherClear: document.getElementById('skill-matcher-clear'),
    cityFilter: document.getElementById('city-filter'),
    remoteFilter: document.getElementById('remote-filter'),
    sortFilter: document.getElementById('sort-filter'),
    categoryPills: document.getElementById('category-pills'),
    techFilterBlock: document.getElementById('tech-filter-block'),
    techChips: document.getElementById('tech-chips'),
    resultsSummary: document.getElementById('results-summary'),
    shortlistToggleBtn: document.getElementById('shortlist-toggle-btn'),
    shortlistCount: document.getElementById('shortlist-count'),
    copyMarkdownBtn: document.getElementById('copy-markdown-btn'),
    resetFiltersBtn: document.getElementById('reset-filters-btn'),
    exportCsvBtn: document.getElementById('export-csv-btn'),
    categoryTelemetry: document.getElementById('category-telemetry'),
    telemetryTotal: document.getElementById('telemetry-total'),
    telemetryTrack: document.getElementById('telemetry-track'),
    telemetryLegend: document.getElementById('telemetry-legend'),
    loadingState: document.getElementById('loading-state'),
    errorState: document.getElementById('error-state'),
    errorTitle: document.getElementById('error-title'),
    errorMessage: document.getElementById('error-message'),
    errorCodeBlock: document.getElementById('error-code-block'),
    errorCommand: document.getElementById('error-command'),
    copyCommandBtn: document.getElementById('copy-command-btn'),
    retryBtn: document.getElementById('retry-btn'),
    emptyState: document.getElementById('empty-state'),
    emptyResetBtn: document.getElementById('empty-reset-btn'),
    companiesGrid: document.getElementById('companies-grid'),
    generatedAt: document.getElementById('generated-at'),
    modal: document.getElementById('company-modal'),
    modalCategory: document.getElementById('modal-category'),
    modalTitle: document.getElementById('modal-title'),
    modalBadges: document.getElementById('modal-badges'),
    modalDetails: document.getElementById('modal-details'),
    modalOutreachText: document.getElementById('modal-outreach-text'),
    modalCopyOutreach: document.getElementById('modal-copy-outreach'),
    modalShortlistBtn: document.getElementById('modal-shortlist-btn'),
    modalVisitLink: document.getElementById('modal-visit-link'),
    compareDock: document.getElementById('compare-dock'),
    compareDockChips: document.getElementById('compare-dock-chips'),
    compareOpenBtn: document.getElementById('compare-open-btn'),
    compareClearBtn: document.getElementById('compare-clear-btn'),
    compareModal: document.getElementById('compare-modal'),
    compareTableWrap: document.getElementById('compare-table-wrap'),
  };

  function normalizeText(value) {
    if (!value) return '';
    return String(value)
      .toLocaleLowerCase('tr-TR')
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .replace(/ı/g, 'i')
      .trim();
  }

  function escapeHtml(value) {
    return String(value ?? '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function safeUrl(url) {
    if (!url || typeof url !== 'string') return '';
    const trimmed = url.trim();
    if (/^https?:\/\//i.test(trimmed)) return trimmed;
    return '';
  }

  function getCategoryEmoji(categoryId) {
    return CATEGORY_META[categoryId]?.emoji || '🛡️';
  }

  function getCategoryColor(categoryId) {
    return CATEGORY_META[categoryId]?.color || '#10b981';
  }

  function hydrateStateFromUrl() {
    try {
      const params = new URLSearchParams(window.location.search);
      const q = params.get('q');
      const cat = params.get('cat');
      const city = params.get('city');
      const remote = params.get('remote');
      const saved = params.get('saved');
      const skills = params.get('skills');
      if (q) {
        state.query = q;
        dom.searchInput.value = q;
      }
      if (skills && dom.skillMatcherInput) {
        state.userSkillsInput = skills;
        dom.skillMatcherInput.value = skills;
      }
      if (cat && (cat === 'all' || state.categories.some((c) => c.id === cat))) {
        state.category = cat;
      }
      if (city && Array.from(dom.cityFilter.options).some((opt) => opt.value === city)) {
        state.city = city;
        dom.cityFilter.value = city;
      }
      if (remote && Array.from(dom.remoteFilter.options).some((opt) => opt.value === remote)) {
        state.remote = remote;
        dom.remoteFilter.value = remote;
      }
      if (saved === '1') {
        state.onlyShortlist = true;
      }
    } catch {
      // ignore malformed URL params
    }
  }

  function syncUrlFromState() {
    try {
      const params = new URLSearchParams();
      if (state.query.trim()) params.set('q', state.query.trim());
      if (state.category !== 'all') params.set('cat', state.category);
      if (state.city) params.set('city', state.city);
      if (state.remote) params.set('remote', state.remote);
      if (state.onlyShortlist) params.set('saved', '1');
      if (state.userSkillsInput.trim()) params.set('skills', state.userSkillsInput.trim());
      const qs = params.toString();
      const nextUrl = qs ? `${window.location.pathname}?${qs}` : window.location.pathname;
      window.history.replaceState(null, '', nextUrl);
    } catch {
      // ignore history errors under file://
    }
  }

  function escapeCsvCell(value) {
    let text = '';
    if (Array.isArray(value)) {
      text = value.map((item) => String(item ?? '').trim()).filter(Boolean).join('; ');
    } else if (value !== null && value !== undefined) {
      text = String(value).replace(/\r?\n/g, ' ').trim();
    }
    if (/[",\r\n]/.test(text)) {
      return `"${text.replace(/"/g, '""')}"`;
    }
    return text;
  }

  function exportFilteredCsv() {
    const filtered = getFilteredCompanies();
    if (filtered.length === 0) return;

    const lines = [CSV_COLUMNS.join(',')];
    filtered.forEach((company) => {
      const row = CSV_COLUMNS.map((col) => escapeCsvCell(company[col]));
      lines.push(row.join(','));
    });

    const csvContent = `\uFEFF${lines.join('\r\n')}\r\n`;
    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = state.onlyShortlist
      ? 'savunma-arka-kapi-hedef-listem.csv'
      : hasActiveFilters()
        ? 'savunma-arka-kapi-filtreli.csv'
        : 'savunma-arka-kapi-sirketler.csv';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    window.setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  async function copyFilteredMarkdown() {
    const filtered = getFilteredCompanies();
    if (filtered.length === 0 || !dom.copyMarkdownBtn) return;

    const header = '| Şirket | Kategori | Şehir | Teknoloji Yığını | Durum |\n| :--- | :--- | :--- | :--- | :---: |';
    const rows = filtered.map((c) => {
      const name = c.website ? `[${c.name}](${c.website})` : c.name;
      const techs = (Array.isArray(c.tech_stack) ? c.tech_stack.slice(0, 4) : []).join(', ');
      return `| ${name} | ${c.category_name || c.category} | ${c.city || ''} | ${techs} | ⬜ Bekliyor |`;
    });
    const markdown = `${header}\n${rows.join('\n')}\n`;

    const original = dom.copyMarkdownBtn.textContent;
    try {
      await navigator.clipboard.writeText(markdown);
      dom.copyMarkdownBtn.textContent = `✓ ${filtered.length} Satır Kopyalandı`;
      window.setTimeout(() => {
        dom.copyMarkdownBtn.textContent = original;
      }, 2000);
    } catch {
      dom.copyMarkdownBtn.textContent = 'Pano İzni Gerekli';
      window.setTimeout(() => {
        dom.copyMarkdownBtn.textContent = original;
      }, 2000);
    }
  }

  function buildOutreachDraft(company) {
    const focus = (Array.isArray(company.focus_areas) ? company.focus_areas.slice(0, 2) : []).join(' ve ') || 'savunma teknolojileri';
    const stack = (Array.isArray(company.tech_stack) ? company.tech_stack.slice(0, 3) : []).join(', ') || 'C++ / Python';
    return [
      `Merhaba [Teknik Lider / Takım Lideri Adı] Bey/Hanım,`,
      ``,
      `${company.name} ekibinin ${focus} alanındaki çalışmalarını yakından takip ediyorum.`,
      ``,
      `CV ve klasik İK filtresi yerine doğrudan çalışan işlerimle ulaşmak istedim: ${stack} ekseninde geliştirdiğim açık kaynak projemi ve test sonuçlarını şurada paylaştım → [GitHub Repo veya 60 sn Demo Video Linki]`,
      ``,
      `Eğer ${company.name} bünyesinde ${focus} tarafında elini taşın altına koyacak bir mühendis arayışınız varsa 10 dakikalık kısa bir teknik tanışma yapmak isterim.`,
      ``,
      `İyi çalışmalar,`,
      `[Adınız Soyadınız] | [GitHub Profil Linkiniz]`,
    ].join('\n');
  }

  function openCompanyModal(companyId) {
    const company = state.companies.find((c) => c.id === companyId);
    if (!company || !dom.modal) return;

    state.activeModalCompanyId = company.id;
    const emoji = getCategoryEmoji(company.category);
    dom.modalCategory.textContent = `${emoji} ${company.category_name || company.category}`;
    dom.modalTitle.textContent = company.name;

    const locationText = [company.city, company.location_detail].filter(Boolean).join(' · ');
    const remoteClass = getRemoteBadgeClass(company.remote_policy);
    dom.modalBadges.innerHTML = [
      locationText ? `<span class="meta-badge">📍 ${escapeHtml(locationText)}</span>` : '',
      company.size ? `<span class="meta-badge">👥 ${escapeHtml(company.size)}</span>` : '',
      company.remote_policy ? `<span class="meta-badge ${remoteClass}">🛰️ ${escapeHtml(company.remote_policy)}</span>` : '',
    ].filter(Boolean).join('');

    dom.modalDetails.innerHTML = [
      company.why_listed
        ? `<div class="callout"><span class="callout__title">Neden Bu Listede?</span><p class="callout__body">${escapeHtml(company.why_listed)}</p></div>`
        : '',
      company.culture
        ? `<div class="callout callout--culture"><span class="callout__title">Kültür &amp; Mühendislik</span><p class="callout__body">${escapeHtml(company.culture)}</p></div>`
        : '',
    ].filter(Boolean).join('');

    dom.modalOutreachText.value = buildOutreachDraft(company);
    updateModalShortlistButton();

    const url = safeUrl(company.website);
    if (url) {
      dom.modalVisitLink.href = url;
      dom.modalVisitLink.hidden = false;
    } else {
      dom.modalVisitLink.hidden = true;
    }

    dom.modal.hidden = false;
    document.body.style.overflow = 'hidden';
  }

  function updateModalShortlistButton() {
    if (!dom.modalShortlistBtn || !state.activeModalCompanyId) return;
    const saved = state.shortlist.has(state.activeModalCompanyId);
    dom.modalShortlistBtn.classList.toggle('is-active', saved);
    dom.modalShortlistBtn.textContent = saved ? '★ Hedef Listemde' : '☆ Hedef Listeme Ekle';
  }

  function closeCompanyModal() {
    if (!dom.modal || dom.modal.hidden) return;
    dom.modal.hidden = true;
    state.activeModalCompanyId = null;
    document.body.style.overflow = '';
  }

  function toggleShortlist(companyId) {
    if (!companyId) return;
    if (state.shortlist.has(companyId)) {
      state.shortlist.delete(companyId);
    } else {
      state.shortlist.add(companyId);
    }
    saveShortlist(state.shortlist);
    updateModalShortlistButton();
    render();
  }

  function getRemoteBadgeClass(remotePolicy) {
    const normalized = normalizeText(remotePolicy);
    if (normalized.includes('uzaktan') || normalized.includes('remote')) {
      return 'meta-badge--remote';
    }
    if (normalized.includes('hibrit') || normalized.includes('hybrid')) {
      return 'meta-badge--hybrid';
    }
    if (normalized.includes('ofis') || normalized.includes('yerinde') || normalized.includes('on-site')) {
      return 'meta-badge--onsite';
    }
    return '';
  }

  function formatDateTr(isoString) {
    if (!isoString) return '';
    const date = new Date(isoString);
    if (Number.isNaN(date.getTime())) return '';
    return new Intl.DateTimeFormat('tr-TR', {
      year: 'numeric',
      month: 'short',
      day: '2-digit',
    }).format(date);
  }

  function buildSearchIndex(company) {
    const parts = [
      company.name,
      company.city,
      company.location_detail,
      company.category_name,
      company.why_listed,
      company.culture,
      company.size,
      company.remote_policy,
      ...(Array.isArray(company.focus_areas) ? company.focus_areas : []),
      ...(Array.isArray(company.tech_stack) ? company.tech_stack : []),
    ];
    return normalizeText(parts.filter(Boolean).join(' '));
  }

  function deriveCategories(catalog, companies) {
    if (Array.isArray(catalog.categories) && catalog.categories.length > 0) {
      return catalog.categories.map((cat) => ({
        id: String(cat.id),
        name: String(cat.name || cat.id),
        count: typeof cat.count === 'number'
          ? cat.count
          : companies.filter((c) => c.category === cat.id).length,
      }));
    }

    const map = new Map();
    companies.forEach((company) => {
      const id = company.category || 'diger';
      const existing = map.get(id);
      if (existing) {
        existing.count += 1;
      } else {
        map.set(id, {
          id,
          name: company.category_name || id,
          count: 1,
        });
      }
    });
    return Array.from(map.values()).sort((a, b) => b.count - a.count);
  }

  function populateKpis() {
    const totalCompanies = state.companies.length;
    const totalCategories = state.categories.length;
    const uniqueCities = new Set(
      state.companies.map((c) => (c.city || '').trim()).filter(Boolean)
    );
    const uniqueTechs = new Set();
    state.companies.forEach((c) => {
      if (Array.isArray(c.tech_stack)) {
        c.tech_stack.forEach((tech) => {
          const clean = String(tech || '').trim();
          if (clean) uniqueTechs.add(clean);
        });
      }
    });

    dom.kpiCompanies.textContent = String(totalCompanies);
    dom.kpiCategories.textContent = String(totalCategories);
    dom.kpiCities.textContent = String(uniqueCities.size);
    dom.kpiTechs.textContent = String(uniqueTechs.size);
  }

  function populateSelectOptions() {
    const cityCounts = new Map();
    const remoteCounts = new Map();

    state.companies.forEach((company) => {
      const city = (company.city || '').trim();
      if (city) cityCounts.set(city, (cityCounts.get(city) || 0) + 1);

      const remote = (company.remote_policy || '').trim();
      if (remote) remoteCounts.set(remote, (remoteCounts.get(remote) || 0) + 1);
    });

    const sortedCities = Array.from(cityCounts.entries()).sort((a, b) =>
      a[0].localeCompare(b[0], 'tr-TR')
    );
    dom.cityFilter.innerHTML = '<option value="">Tüm Şehirler</option>';
    sortedCities.forEach(([city, count]) => {
      const opt = document.createElement('option');
      opt.value = city;
      opt.textContent = `${city} (${count})`;
      dom.cityFilter.appendChild(opt);
    });

    const sortedRemotes = Array.from(remoteCounts.entries()).sort((a, b) => b[1] - a[1]);
    dom.remoteFilter.innerHTML = '<option value="">Tüm Modeller</option>';
    sortedRemotes.forEach(([policy, count]) => {
      const opt = document.createElement('option');
      opt.value = policy;
      opt.textContent = `${policy} (${count})`;
      dom.remoteFilter.appendChild(opt);
    });
  }

  function renderCategoryPills() {
    const fragment = document.createDocumentFragment();

    const allBtn = document.createElement('button');
    allBtn.type = 'button';
    allBtn.className = `filter-pill${state.category === 'all' ? ' is-active' : ''}`;
    allBtn.dataset.category = 'all';
    allBtn.setAttribute('aria-pressed', String(state.category === 'all'));
    allBtn.innerHTML = `<span>Tümü</span><span class="filter-pill__count">${state.companies.length}</span>`;
    fragment.appendChild(allBtn);

    state.categories.forEach((cat) => {
      const isActive = state.category === cat.id;
      const emoji = getCategoryEmoji(cat.id);
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = `filter-pill${isActive ? ' is-active' : ''}`;
      btn.dataset.category = cat.id;
      btn.setAttribute('aria-pressed', String(isActive));
      btn.innerHTML = `<span aria-hidden="true">${emoji}</span><span>${escapeHtml(cat.name)}</span><span class="filter-pill__count">${cat.count}</span>`;
      fragment.appendChild(btn);
    });

    dom.categoryPills.innerHTML = '';
    dom.categoryPills.appendChild(fragment);
  }

  function renderTechChips() {
    const techCounts = new Map();
    state.companies.forEach((company) => {
      if (!Array.isArray(company.tech_stack)) return;
      const seenInCompany = new Set();
      company.tech_stack.forEach((raw) => {
        const tech = String(raw || '').trim();
        if (!tech || seenInCompany.has(tech)) return;
        seenInCompany.add(tech);
        techCounts.set(tech, (techCounts.get(tech) || 0) + 1);
      });
    });

    const topTechs = Array.from(techCounts.entries())
      .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0], 'tr-TR'))
      .slice(0, MAX_TECH_CHIPS);

    state.selectedTechs.forEach((selected) => {
      if (!topTechs.some(([name]) => name === selected)) {
        topTechs.unshift([selected, techCounts.get(selected) || 1]);
      }
    });

    if (topTechs.length === 0) {
      dom.techFilterBlock.hidden = true;
      return;
    }

    dom.techFilterBlock.hidden = false;
    const fragment = document.createDocumentFragment();
    topTechs.forEach(([tech, count]) => {
      const isActive = state.selectedTechs.has(tech);
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = `tech-chip${isActive ? ' is-active' : ''}`;
      btn.dataset.tech = tech;
      btn.setAttribute('aria-pressed', String(isActive));
      btn.innerHTML = `<span>${escapeHtml(tech)}</span><span class="tech-chip__count">${count}</span>`;
      fragment.appendChild(btn);
    });

    dom.techChips.innerHTML = '';
    dom.techChips.appendChild(fragment);
  }

  function renderTelemetry(filtered) {
    if (!dom.categoryTelemetry) return;
    if (filtered.length === 0) {
      dom.categoryTelemetry.hidden = true;
      return;
    }

    const counts = new Map();
    filtered.forEach((c) => {
      const id = c.category || 'diger';
      counts.set(id, (counts.get(id) || 0) + 1);
    });

    const entries = Array.from(counts.entries()).sort((a, b) => b[1] - a[1]);
    dom.telemetryTotal.textContent = `${filtered.length} hedef · ${entries.length} kategori`;

    dom.telemetryTrack.innerHTML = entries
      .map(([catId, cnt]) => {
        const pct = (cnt / filtered.length) * 100;
        const color = getCategoryColor(catId);
        const label = CATEGORY_META[catId]?.badge || catId;
        return `<span class="telemetry-seg" style="width:${pct.toFixed(2)}%;background:${color};" title="${escapeHtml(label)}: ${cnt}"></span>`;
      })
      .join('');

    dom.telemetryLegend.innerHTML = entries
      .map(([catId, cnt]) => {
        const color = getCategoryColor(catId);
        const emoji = getCategoryEmoji(catId);
        const label = CATEGORY_META[catId]?.badge || catId;
        return `<span class="telemetry-legend-item"><span class="telemetry-legend-swatch" style="background:${color};"></span><span>${emoji} ${escapeHtml(label)} (<strong>${cnt}</strong>)</span></span>`;
      })
      .join('');

    dom.categoryTelemetry.hidden = false;
  }

  function parseUserSkills() {
    return state.userSkillsInput
      .split(',')
      .map((item) => item.trim())
      .filter(Boolean);
  }

  function computeSkillMatch(company, userSkills) {
    if (!userSkills.length) return { score: 0, matched: [] };
    const stackBlob = normalizeText((company.tech_stack || []).join(' '));
    const focusBlob = normalizeText((company.focus_areas || []).join(' '));
    const whyBlob = normalizeText(company.why_listed || '');

    let weighted = 0;
    const matched = [];
    userSkills.forEach((skill) => {
      const norm = normalizeText(skill);
      if (!norm) return;
      if (stackBlob.includes(norm)) {
        weighted += 1.0;
        matched.push(skill);
      } else if (focusBlob.includes(norm)) {
        weighted += 0.85;
        matched.push(skill);
      } else if (whyBlob.includes(norm)) {
        weighted += 0.65;
        matched.push(skill);
      }
    });

    if (weighted === 0) return { score: 0, matched: [] };
    return {
      score: Math.min(100, Math.round((weighted / userSkills.length) * 100)),
      matched,
    };
  }

  function toggleCompare(companyId) {
    if (!companyId) return;
    const idx = state.compareIds.indexOf(companyId);
    if (idx !== -1) {
      state.compareIds.splice(idx, 1);
    } else if (state.compareIds.length < 3) {
      state.compareIds.push(companyId);
    } else {
      state.compareIds.shift();
      state.compareIds.push(companyId);
    }
    render();
  }

  function renderCompareDock() {
    if (!dom.compareDock || !dom.compareDockChips || !dom.compareOpenBtn) return;
    if (state.compareIds.length === 0) {
      dom.compareDock.hidden = true;
      return;
    }

    const selected = state.compareIds
      .map((id) => state.companies.find((c) => c.id === id))
      .filter(Boolean);

    dom.compareDockChips.innerHTML = selected
      .map(
        (c) =>
          `<span class="compare-chip"><span>${escapeHtml(c.name)}</span><button type="button" class="compare-chip__remove" data-remove-compare="${escapeHtml(c.id)}" aria-label="${escapeHtml(c.name)} çıkar">✕</button></span>`
      )
      .join('');

    dom.compareOpenBtn.textContent = `⚖️ Karşılaştır (${selected.length}/3)`;
    dom.compareOpenBtn.disabled = selected.length < 2;
    dom.compareDock.hidden = false;
  }

  function openCompareModal() {
    if (!dom.compareModal || !dom.compareTableWrap || state.compareIds.length < 2) return;
    const selected = state.compareIds
      .map((id) => state.companies.find((c) => c.id === id))
      .filter(Boolean);
    if (selected.length < 2) return;

    const rows = [
      ['Kategori', (c) => `${getCategoryEmoji(c.category)} ${escapeHtml(c.category_name || c.category)}`],
      ['Konum', (c) => escapeHtml([c.city, c.location_detail].filter(Boolean).join(' · '))],
      ['Ekip Ölçeği', (c) => escapeHtml(c.size || '—')],
      ['Çalışma Modeli', (c) => escapeHtml(c.remote_policy || '—')],
      ['Odak Alanları', (c) => (c.focus_areas || []).map((a) => `<span class="focus-pill">${escapeHtml(a)}</span>`).join(' ')],
      ['Teknoloji Yığını', (c) => (c.tech_stack || []).map((t) => `<span class="stack-chip">${escapeHtml(t)}</span>`).join(' ')],
      ['Neden Bu Listede?', (c) => escapeHtml(c.why_listed || '—')],
      ['Kültür', (c) => escapeHtml(c.culture || '—')],
      ['Web Sitesi', (c) => {
        const u = safeUrl(c.website);
        return u ? `<a class="footer__link" href="${escapeHtml(u)}" target="_blank" rel="noopener noreferrer">${escapeHtml(u)} ↗</a>` : '—';
      }],
    ];

    const thead = `<thead><tr><th>Kriter</th>${selected.map((c) => `<th>${escapeHtml(c.name)}</th>`).join('')}</tr></thead>`;
    const tbody = `<tbody>${rows.map(([label, fn]) => `<tr><th>${label}</th>${selected.map((c) => `<td>${fn(c)}</td>`).join('')}</tr>`).join('')}</tbody>`;
    dom.compareTableWrap.innerHTML = `<table class="compare-table">${thead}${tbody}</table>`;

    dom.compareModal.hidden = false;
    document.body.style.overflow = 'hidden';
  }

  function closeCompareModal() {
    if (!dom.compareModal || dom.compareModal.hidden) return;
    dom.compareModal.hidden = true;
    document.body.style.overflow = '';
  }

  function hasActiveFilters() {
    return (
      state.query.trim().length > 0 ||
      state.userSkillsInput.trim().length > 0 ||
      state.category !== 'all' ||
      state.city !== '' ||
      state.remote !== '' ||
      state.selectedTechs.size > 0 ||
      state.sort !== 'default' ||
      state.onlyShortlist
    );
  }

  function getFilteredCompanies() {
    const queryTokens = normalizeText(state.query)
      .split(/\s+/)
      .filter(Boolean);

    const userSkills = parseUserSkills();
    const filtered = state.companies
      .filter((company) => {
        if (state.onlyShortlist && !state.shortlist.has(company.id)) {
          return false;
        }

        if (state.category !== 'all' && company.category !== state.category) {
          return false;
        }

        if (state.city && (company.city || '').trim() !== state.city) {
          return false;
        }

        if (state.remote && (company.remote_policy || '').trim() !== state.remote) {
          return false;
        }

        if (state.selectedTechs.size > 0) {
          const companyTechs = new Set(
            (Array.isArray(company.tech_stack) ? company.tech_stack : []).map((t) =>
              normalizeText(t)
            )
          );
          for (const tech of state.selectedTechs) {
            if (!companyTechs.has(normalizeText(tech))) {
              return false;
            }
          }
        }

        if (queryTokens.length > 0) {
          for (const token of queryTokens) {
            if (!company._searchIndex.includes(token)) {
              return false;
            }
          }
        }

        return true;
      })
      .map((company) => ({
        ...company,
        _match: computeSkillMatch(company, userSkills),
      }));

    if (state.sort === 'match-desc' || (state.sort === 'default' && userSkills.length > 0)) {
      filtered.sort(
        (a, b) =>
          b._match.score - a._match.score ||
          b._match.matched.length - a._match.matched.length ||
          (a.name || '').localeCompare(b.name || '', 'tr-TR')
      );
    } else if (state.sort === 'name-asc') {
      filtered.sort((a, b) => (a.name || '').localeCompare(b.name || '', 'tr-TR'));
    } else if (state.sort === 'name-desc') {
      filtered.sort((a, b) => (b.name || '').localeCompare(a.name || '', 'tr-TR'));
    } else if (state.sort === 'city-asc') {
      filtered.sort((a, b) => {
        const cityCmp = (a.city || '').localeCompare(b.city || '', 'tr-TR');
        return cityCmp !== 0
          ? cityCmp
          : (a.name || '').localeCompare(b.name || '', 'tr-TR');
      });
    }

    return filtered;
  }

  function createCompanyCard(company) {
    const article = document.createElement('article');
    article.className = 'company-card';

    const website = safeUrl(company.website);
    const locationParts = [company.city, company.location_detail].filter(Boolean);
    const locationText = locationParts.join(' · ');
    const remoteClass = getRemoteBadgeClass(company.remote_policy);
    const focusAreas = Array.isArray(company.focus_areas) ? company.focus_areas.filter(Boolean) : [];
    const techStack = Array.isArray(company.tech_stack) ? company.tech_stack.filter(Boolean) : [];
    const isSaved = state.shortlist.has(company.id);
    const isComparing = state.compareIds.includes(company.id);
    const matchScore = company._match ? company._match.score : 0;
    const matchedSkills = company._match ? company._match.matched : [];

    const visitHtml = website
      ? `<a class="card__visit" href="${escapeHtml(website)}" target="_blank" rel="noopener noreferrer" aria-label="${escapeHtml(company.name)} web sitesini aç">Web Sitesi <span aria-hidden="true">↗</span></a>`
      : '';

    const matchBadgeHtml =
      matchScore > 0
        ? `<span class="match-badge${matchScore >= 70 ? ' match-badge--high' : ''}" title="Eşleşen yetenekler: ${escapeHtml(matchedSkills.join(', '))}">🎯 %${matchScore} Eşleşme</span>`
        : '';

    const badgesHtml = [
      matchBadgeHtml,
      locationText ? `<span class="meta-badge" title="Konum">📍 ${escapeHtml(locationText)}</span>` : '',
      company.size ? `<span class="meta-badge" title="Ekip Ölçeği">👥 ${escapeHtml(company.size)}</span>` : '',
      company.remote_policy
        ? `<span class="meta-badge ${remoteClass}" title="Çalışma Modeli">🛰️ ${escapeHtml(company.remote_policy)}</span>`
        : '',
    ]
      .filter(Boolean)
      .join('');

    const focusHtml = focusAreas.length > 0
      ? `
        <div class="card__section">
          <span class="card__section-label">Odak Alanları</span>
          <div class="tag-row">
            ${focusAreas.map((area) => `<span class="focus-pill">${escapeHtml(area)}</span>`).join('')}
          </div>
        </div>
      `
      : '';

    const techHtml = techStack.length > 0
      ? `
        <div class="card__section">
          <span class="card__section-label">Teknoloji Yığını</span>
          <div class="tag-row">
            ${techStack
              .map((tech) => {
                const isSelected = state.selectedTechs.has(tech);
                return `<button type="button" class="stack-chip${isSelected ? ' is-selected' : ''}" data-card-tech="${escapeHtml(tech)}" title="Bu teknolojiye göre filtrele">${escapeHtml(tech)}</button>`;
              })
              .join('')}
          </div>
        </div>
      `
      : '';

    const calloutsHtml = [
      company.why_listed
        ? `
          <div class="callout">
            <span class="callout__title">Neden Bu Listede?</span>
            <p class="callout__body">${escapeHtml(company.why_listed)}</p>
          </div>
        `
        : '',
      company.culture
        ? `
          <div class="callout callout--culture">
            <span class="callout__title">Kültür &amp; Mühendislik</span>
            <p class="callout__body">${escapeHtml(company.culture)}</p>
          </div>
        `
        : '',
    ]
      .filter(Boolean)
      .join('');

    const categoryEmoji = getCategoryEmoji(company.category);

    article.innerHTML = `
      <div class="card__top">
        <div class="card__identity">
          ${company.category_name ? `<span class="card__category">${categoryEmoji} ${escapeHtml(company.category_name)}</span>` : ''}
          <h2 class="card__title">${escapeHtml(company.name || 'İsimsiz Şirket')}</h2>
        </div>
        ${visitHtml}
      </div>
      ${badgesHtml ? `<div class="card__badges">${badgesHtml}</div>` : ''}
      ${focusHtml}
      ${techHtml}
      ${calloutsHtml ? `<div class="card__callouts">${calloutsHtml}</div>` : ''}
      <div class="card__actions">
        <button type="button" class="card__action-btn${isSaved ? ' is-saved' : ''}" data-toggle-shortlist="${escapeHtml(company.id)}">
          ${isSaved ? '★ Hedefte' : '☆ Hedefle'}
        </button>
        <button type="button" class="card__action-btn${isComparing ? ' is-comparing' : ''}" data-toggle-compare="${escapeHtml(company.id)}">
          ${isComparing ? '✓ Karşılaştırmada' : '⚖️ Karşılaştır'}
        </button>
        <button type="button" class="card__action-btn" data-open-modal="${escapeHtml(company.id)}">
          ⚡ Arka Kapı Mesajı
        </button>
      </div>
    `;

    return article;
  }

  function render() {
    const filtered = getFilteredCompanies();
    const total = state.companies.length;

    dom.searchClear.hidden = state.query.length === 0;
    if (dom.skillMatcherClear) {
      dom.skillMatcherClear.hidden = state.userSkillsInput.length === 0;
    }
    dom.resetFiltersBtn.hidden = !hasActiveFilters();

    if (dom.shortlistCount) {
      dom.shortlistCount.textContent = String(state.shortlist.size);
    }
    if (dom.shortlistToggleBtn) {
      dom.shortlistToggleBtn.classList.toggle('is-active', state.onlyShortlist);
      dom.shortlistToggleBtn.setAttribute('aria-pressed', String(state.onlyShortlist));
    }
    if (dom.copyMarkdownBtn) {
      dom.copyMarkdownBtn.disabled = filtered.length === 0;
    }
    if (dom.exportCsvBtn) {
      dom.exportCsvBtn.disabled = filtered.length === 0;
      dom.exportCsvBtn.textContent = filtered.length > 0
        ? `📥 CSV İndir (${filtered.length})`
        : '📥 CSV İndir';
    }

    if (total === 0) {
      dom.resultsSummary.textContent = 'Katalogda görüntülenecek şirket bulunamadı.';
    } else if (state.onlyShortlist) {
      dom.resultsSummary.innerHTML = `🎯 Hedef listenizde <strong>${filtered.length}</strong> şirket gösteriliyor.`;
    } else if (filtered.length === total && !hasActiveFilters()) {
      dom.resultsSummary.innerHTML = `Toplam <strong>${total}</strong> şirket listeleniyor.`;
    } else {
      dom.resultsSummary.innerHTML = `<strong>${total}</strong> şirketten <strong>${filtered.length}</strong> sonuç gösteriliyor.`;
    }

    renderCategoryPills();
    renderTechChips();
    renderTelemetry(filtered);
    renderCompareDock();
    syncUrlFromState();

    if (filtered.length === 0) {
      dom.companiesGrid.hidden = true;
      dom.companiesGrid.innerHTML = '';
      dom.emptyState.hidden = false;
      return;
    }

    dom.emptyState.hidden = true;
    dom.companiesGrid.hidden = false;

    const fragment = document.createDocumentFragment();
    filtered.forEach((company) => {
      fragment.appendChild(createCompanyCard(company));
    });

    dom.companiesGrid.innerHTML = '';
    dom.companiesGrid.appendChild(fragment);
  }

  function resetFilters() {
    state.query = '';
    state.userSkillsInput = '';
    state.category = 'all';
    state.city = '';
    state.remote = '';
    state.sort = 'default';
    state.onlyShortlist = false;
    state.selectedTechs.clear();

    dom.searchInput.value = '';
    if (dom.skillMatcherInput) dom.skillMatcherInput.value = '';
    dom.cityFilter.value = '';
    dom.remoteFilter.value = '';
    dom.sortFilter.value = 'default';

    render();
  }

  function showError(err) {
    dom.loadingState.hidden = true;
    dom.companiesGrid.hidden = true;
    dom.emptyState.hidden = true;
    if (dom.categoryTelemetry) dom.categoryTelemetry.hidden = true;
    dom.errorState.hidden = false;

    const isFileProtocol = window.location.protocol === 'file:';

    if (isFileProtocol) {
      dom.errorTitle.textContent = 'Yerel Sunucu Gerekli (file:// Kısıtlaması)';
      dom.errorMessage.textContent =
        'Tarayıcı güvenlik politikaları (CORS), dosya sisteminden doğrudan açılan sayfalarda ./companies.json dosyasının okunmasını engeller. Sayfayı bu klasör içinde küçük bir yerel sunucu ile açabilirsiniz:';
      dom.errorCommand.textContent = 'python -m http.server 8000';
      dom.errorCodeBlock.hidden = false;
    } else {
      dom.errorTitle.textContent = 'Katalog Verisi Yüklenemedi';
      dom.errorMessage.textContent =
        `./companies.json dosyası alınırken bir hata oluştu (${err && err.message ? err.message : 'Bilinmeyen hata'}). Dosyanın üretildiğinden emin olup tekrar deneyin.`;
      dom.errorCodeBlock.hidden = true;
    }

    dom.resultsSummary.textContent = 'Katalog verisi yüklenemedi.';
  }

  async function loadCatalog() {
    dom.loadingState.hidden = false;
    dom.errorState.hidden = true;
    dom.emptyState.hidden = true;
    dom.companiesGrid.hidden = true;

    try {
      const response = await fetch(DATA_URL, { cache: 'no-store' });
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }

      const data = await response.json();
      const rawCompanies = Array.isArray(data.companies) ? data.companies : [];

      state.catalog = data;
      state.companies = rawCompanies.map((company) => ({
        ...company,
        _searchIndex: buildSearchIndex(company),
      }));
      state.categories = deriveCategories(data, state.companies);

      // Prune stale IDs from persisted shortlist
      const validIds = new Set(state.companies.map((c) => c.id));
      let pruned = false;
      state.shortlist.forEach((id) => {
        if (!validIds.has(id)) {
          state.shortlist.delete(id);
          pruned = true;
        }
      });
      if (pruned) saveShortlist(state.shortlist);

      populateKpis();
      populateSelectOptions();
      hydrateStateFromUrl();

      const formattedDate = formatDateTr(data.generated_at);
      if (formattedDate) {
        dom.generatedAt.textContent = `Son güncelleme: ${formattedDate}`;
      }

      dom.loadingState.hidden = true;
      render();
    } catch (err) {
      showError(err);
    }
  }

  function bindEvents() {
    dom.searchInput.addEventListener('input', (event) => {
      state.query = event.target.value;
      render();
    });

    dom.searchClear.addEventListener('click', () => {
      state.query = '';
      dom.searchInput.value = '';
      dom.searchInput.focus();
      render();
    });

    if (dom.skillMatcherInput) {
      dom.skillMatcherInput.addEventListener('input', (event) => {
        state.userSkillsInput = event.target.value;
        render();
      });
    }

    if (dom.skillMatcherClear) {
      dom.skillMatcherClear.addEventListener('click', () => {
        state.userSkillsInput = '';
        if (dom.skillMatcherInput) {
          dom.skillMatcherInput.value = '';
          dom.skillMatcherInput.focus();
        }
        render();
      });
    }

    dom.cityFilter.addEventListener('change', (event) => {
      state.city = event.target.value;
      render();
    });

    dom.remoteFilter.addEventListener('change', (event) => {
      state.remote = event.target.value;
      render();
    });

    dom.sortFilter.addEventListener('change', (event) => {
      state.sort = event.target.value;
      render();
    });

    dom.categoryPills.addEventListener('click', (event) => {
      const btn = event.target.closest('button[data-category]');
      if (!btn) return;
      state.category = btn.dataset.category;
      render();
    });

    dom.techChips.addEventListener('click', (event) => {
      const btn = event.target.closest('button[data-tech]');
      if (!btn) return;
      const tech = btn.dataset.tech;
      if (state.selectedTechs.has(tech)) {
        state.selectedTechs.delete(tech);
      } else {
        state.selectedTechs.add(tech);
      }
      render();
    });

    dom.companiesGrid.addEventListener('click', (event) => {
      const techBtn = event.target.closest('button[data-card-tech]');
      if (techBtn) {
        const tech = techBtn.dataset.cardTech;
        if (state.selectedTechs.has(tech)) {
          state.selectedTechs.delete(tech);
        } else {
          state.selectedTechs.add(tech);
        }
        render();
        return;
      }

      const saveBtn = event.target.closest('button[data-toggle-shortlist]');
      if (saveBtn) {
        toggleShortlist(saveBtn.dataset.toggleShortlist);
        return;
      }

      const compareBtn = event.target.closest('button[data-toggle-compare]');
      if (compareBtn) {
        toggleCompare(compareBtn.dataset.toggleCompare);
        return;
      }

      const modalBtn = event.target.closest('button[data-open-modal]');
      if (modalBtn) {
        openCompanyModal(modalBtn.dataset.openModal);
      }
    });

    if (dom.shortlistToggleBtn) {
      dom.shortlistToggleBtn.addEventListener('click', () => {
        state.onlyShortlist = !state.onlyShortlist;
        render();
      });
    }

    if (dom.copyMarkdownBtn) {
      dom.copyMarkdownBtn.addEventListener('click', copyFilteredMarkdown);
    }

    dom.resetFiltersBtn.addEventListener('click', resetFilters);
    if (dom.exportCsvBtn) {
      dom.exportCsvBtn.addEventListener('click', exportFilteredCsv);
    }
    dom.emptyResetBtn.addEventListener('click', resetFilters);
    dom.retryBtn.addEventListener('click', loadCatalog);

    if (dom.modal) {
      dom.modal.addEventListener('click', (event) => {
        if (event.target.closest('[data-modal-close]')) {
          closeCompanyModal();
        }
      });
    }

    if (dom.compareDockChips) {
      dom.compareDockChips.addEventListener('click', (event) => {
        const rmBtn = event.target.closest('button[data-remove-compare]');
        if (rmBtn) toggleCompare(rmBtn.dataset.removeCompare);
      });
    }

    if (dom.compareOpenBtn) {
      dom.compareOpenBtn.addEventListener('click', openCompareModal);
    }

    if (dom.compareClearBtn) {
      dom.compareClearBtn.addEventListener('click', () => {
        state.compareIds = [];
        render();
      });
    }

    if (dom.compareModal) {
      dom.compareModal.addEventListener('click', (event) => {
        if (event.target.closest('[data-compare-close]')) {
          closeCompareModal();
        }
      });
    }

    if (dom.modalShortlistBtn) {
      dom.modalShortlistBtn.addEventListener('click', () => {
        if (state.activeModalCompanyId) {
          toggleShortlist(state.activeModalCompanyId);
        }
      });
    }

    if (dom.modalCopyOutreach) {
      dom.modalCopyOutreach.addEventListener('click', async () => {
        const text = dom.modalOutreachText.value;
        try {
          await navigator.clipboard.writeText(text);
          dom.modalCopyOutreach.textContent = '✓ Kopyalandı';
          window.setTimeout(() => {
            dom.modalCopyOutreach.textContent = '📋 Mesajı Kopyala';
          }, 1800);
        } catch {
          dom.modalOutreachText.select();
        }
      });
    }

    dom.copyCommandBtn.addEventListener('click', async () => {
      const cmd = dom.errorCommand.textContent || 'python -m http.server 8000';
      try {
        await navigator.clipboard.writeText(cmd);
        dom.copyCommandBtn.textContent = 'Kopyalandı ✓';
        window.setTimeout(() => {
          dom.copyCommandBtn.textContent = 'Kopyala';
        }, 1800);
      } catch {
        dom.copyCommandBtn.textContent = 'Seçip Kopyalayın';
      }
    });

    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && dom.compareModal && !dom.compareModal.hidden) {
        closeCompareModal();
        return;
      }

      if (event.key === 'Escape' && dom.modal && !dom.modal.hidden) {
        closeCompanyModal();
        return;
      }

      if (
        event.key === '/' &&
        document.activeElement !== dom.searchInput &&
        !['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement?.tagName)
      ) {
        event.preventDefault();
        dom.searchInput.focus();
      } else if (event.key === 'Escape' && document.activeElement === dom.searchInput) {
        if (state.query) {
          state.query = '';
          dom.searchInput.value = '';
          render();
        } else {
          dom.searchInput.blur();
        }
      }
    });
  }

  bindEvents();
  loadCatalog();
})();
