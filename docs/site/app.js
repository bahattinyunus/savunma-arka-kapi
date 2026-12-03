(() => {
  'use strict';

  const DATA_URL = './companies.json';
  const MAX_TECH_CHIPS = 18;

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
  };

  const dom = {
    kpiCompanies: document.getElementById('kpi-companies'),
    kpiCategories: document.getElementById('kpi-categories'),
    kpiCities: document.getElementById('kpi-cities'),
    kpiTechs: document.getElementById('kpi-techs'),
    searchInput: document.getElementById('search-input'),
    searchClear: document.getElementById('search-clear'),
    cityFilter: document.getElementById('city-filter'),
    remoteFilter: document.getElementById('remote-filter'),
    sortFilter: document.getElementById('sort-filter'),
    categoryPills: document.getElementById('category-pills'),
    techFilterBlock: document.getElementById('tech-filter-block'),
    techChips: document.getElementById('tech-chips'),
    resultsSummary: document.getElementById('results-summary'),
    resetFiltersBtn: document.getElementById('reset-filters-btn'),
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
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = `filter-pill${isActive ? ' is-active' : ''}`;
      btn.dataset.category = cat.id;
      btn.setAttribute('aria-pressed', String(isActive));
      btn.innerHTML = `<span>${escapeHtml(cat.name)}</span><span class="filter-pill__count">${cat.count}</span>`;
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

  function hasActiveFilters() {
    return (
      state.query.trim().length > 0 ||
      state.category !== 'all' ||
      state.city !== '' ||
      state.remote !== '' ||
      state.selectedTechs.size > 0 ||
      state.sort !== 'default'
    );
  }

  function getFilteredCompanies() {
    const queryTokens = normalizeText(state.query)
      .split(/\s+/)
      .filter(Boolean);

    const filtered = state.companies.filter((company) => {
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
    });

    if (state.sort === 'name-asc') {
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

    const visitHtml = website
      ? `<a class="card__visit" href="${escapeHtml(website)}" target="_blank" rel="noopener noreferrer" aria-label="${escapeHtml(company.name)} web sitesini aç">Web Sitesi <span aria-hidden="true">↗</span></a>`
      : '';

    const badgesHtml = [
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

    article.innerHTML = `
      <div class="card__top">
        <div class="card__identity">
          ${company.category_name ? `<span class="card__category">${escapeHtml(company.category_name)}</span>` : ''}
          <h2 class="card__title">${escapeHtml(company.name || 'İsimsiz Şirket')}</h2>
        </div>
        ${visitHtml}
      </div>
      ${badgesHtml ? `<div class="card__badges">${badgesHtml}</div>` : ''}
      ${focusHtml}
      ${techHtml}
      ${calloutsHtml ? `<div class="card__callouts">${calloutsHtml}</div>` : ''}
    `;

    return article;
  }

  function render() {
    const filtered = getFilteredCompanies();
    const total = state.companies.length;

    dom.searchClear.hidden = state.query.length === 0;
    dom.resetFiltersBtn.hidden = !hasActiveFilters();

    if (total === 0) {
      dom.resultsSummary.textContent = 'Katalogda görüntülenecek şirket bulunamadı.';
    } else if (filtered.length === total && !hasActiveFilters()) {
      dom.resultsSummary.innerHTML = `Toplam <strong>${total}</strong> şirket listeleniyor.`;
    } else {
      dom.resultsSummary.innerHTML = `<strong>${total}</strong> şirketten <strong>${filtered.length}</strong> sonuç gösteriliyor.`;
    }

    renderCategoryPills();
    renderTechChips();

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
    state.category = 'all';
    state.city = '';
    state.remote = '';
    state.sort = 'default';
    state.selectedTechs.clear();

    dom.searchInput.value = '';
    dom.cityFilter.value = '';
    dom.remoteFilter.value = '';
    dom.sortFilter.value = 'default';

    render();
  }

  function showError(err) {
    dom.loadingState.hidden = true;
    dom.companiesGrid.hidden = true;
    dom.emptyState.hidden = true;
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

      populateKpis();
      populateSelectOptions();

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
      const btn = event.target.closest('button[data-card-tech]');
      if (!btn) return;
      const tech = btn.dataset.cardTech;
      if (state.selectedTechs.has(tech)) {
        state.selectedTechs.delete(tech);
      } else {
        state.selectedTechs.add(tech);
      }
      render();
    });

    dom.resetFiltersBtn.addEventListener('click', resetFilters);
    dom.emptyResetBtn.addEventListener('click', resetFilters);
    dom.retryBtn.addEventListener('click', loadCatalog);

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
