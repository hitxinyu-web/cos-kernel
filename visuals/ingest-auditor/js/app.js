/**
 * Ingest Auditor 4.0 — Core Orchestrator, Triage Workflow & Carbon Sign-Off
 * Implements:
 * - Oklab Paper Light default theme with persisted Light/Dark toggle
 * - Immune telemetry bar (Schema, Stems, Budget, Borges, Dangling delta)
 * - Priority triage sidebar with search, filter pills, +add/-del metrics, review progress
 * - Multiple representations (Rendered / Unified Diff / Split Diff / Raw↔L2 Split / Raw)
 * - Contextual [[wikilink]] hover micro-preview popover
 * - One-handed keyboard shortcuts (J/K/R/F/G/S/T/[/]//?)
 * - Per-file inline annotations & structured POST /api/approve sign-off
 */

let manifest = null;
let currentFileKey = '';
let workspaceMode = 'review'; // 'review' | 'graph'
let currentRepMode = 'rendered';
let activeFilter = 'all';
let searchQuery = '';

const reviews = new Map(); // fileKey -> { status: 'unreviewed'|'reviewed'|'flagged', note: '' }
const fileTextCache = new Map(); // relativePath -> text
let popoverTimer = null;

// ==================== Theme Management (Default: Oklab Paper Light) ====================
function initTheme() {
    const saved = localStorage.getItem('auditor-theme');
    const theme = saved === 'dark' ? 'dark' : 'light';
    document.documentElement.setAttribute('data-theme', theme);
}

function toggleTheme() {
    const cur = document.documentElement.getAttribute('data-theme') || 'light';
    const next = cur === 'light' ? 'dark' : 'light';
    document.documentElement.setAttribute('data-theme', next);
    localStorage.setItem('auditor-theme', next);
}

// ==================== Review State Persistence ====================
function reviewStorageKey() {
    return `auditor-reviews:${manifest?.metadata?.generatedAt || 'default'}`;
}

function getReview(key) {
    if (!reviews.has(key)) {
        reviews.set(key, { status: 'unreviewed', note: '' });
    }
    return reviews.get(key);
}

function saveReviewsToSession() {
    try {
        const obj = {};
        reviews.forEach((v, k) => {
            if (v.status !== 'unreviewed' || v.note) obj[k] = v;
        });
        sessionStorage.setItem(reviewStorageKey(), JSON.stringify(obj));
    } catch (_) {}
}

function restoreReviewsFromSession() {
    try {
        const raw = sessionStorage.getItem(reviewStorageKey());
        if (!raw) return;
        const obj = JSON.parse(raw);
        Object.entries(obj).forEach(([k, v]) => reviews.set(k, v));
    } catch (_) {}
}

// ==================== Telemetry & Progress ====================
function renderTelemetry() {
    if (!manifest) return;
    const meta = manifest.metadata || {};
    document.getElementById('dashboard-title').textContent = meta.title || '钱学森与思维科学 — 碳硅双脑协同审计舱';
    document.getElementById('dashboard-subtitle').textContent = meta.subtitle || '碳硅协同知识变更审阅';
    document.getElementById('meta-range').textContent = meta.commitRange || 'WORKING_TREE';
    document.getElementById('meta-date').textContent = meta.date || '';

    const container = document.getElementById('telemetry-pills');
    const tel = meta.telemetry;
    if (!container) return;
    if (!tel || !tel.available) {
        container.innerHTML = `<span class="tel-pill"><span class="tel-dot"></span>遥测未启用</span>`;
        return;
    }

    const pills = [];
    const schemaOk = tel.schemaDrift === 'PASS';
    pills.push(
        `<span class="tel-pill ${schemaOk ? 'ok' : 'err'}" title="GEMINI.md 宪法哈希锁校验"><span class="tel-dot"></span>Schema ${escapeHtml(tel.schemaDrift)}</span>`
    );

    const stemsOk = tel.duplicateStems === 0;
    pills.push(
        `<span class="tel-pill ${stemsOk ? 'ok' : 'err'}" title="全局裸 [[slug]] 重名检测"><span class="tel-dot"></span>Stems ${tel.duplicateStems}</span>`
    );

    const ib = tel.injectionBudget || {};
    const expKb = ((ib.expandedBytes || 0) / 1000).toFixed(1);
    const capKb = ((ib.capBytes || 24000) / 1000).toFixed(0);
    const ibClass = ib.status === 'ERROR' ? 'err' : ib.status === 'WARN' ? 'warn' : 'ok';
    pills.push(
        `<span class="tel-pill ${ibClass}" title="GEMINI.md + memory-hot.md 展开注入预算 (${ib.expandedBytes || 0} / ${ib.capBytes || 24000} B)"><span class="tel-dot"></span>Budget ${expKb}/${capKb}KB</span>`
    );

    const br = tel.borgesRatio || {};
    if (br.globalRatio !== undefined) {
        const brClass = br.globalRatio > 0.65 ? 'warn' : 'ok';
        pills.push(
            `<span class="tel-pill ${brClass}" title="全局 Borges Ratio (wiki ÷ raw)"><span class="tel-dot"></span>Borges ${Number(br.globalRatio).toFixed(2)}x</span>`
        );
    }

    const dl = tel.changedDanglingLinks || 0;
    pills.push(
        `<span class="tel-pill ${dl === 0 ? 'ok' : 'warn'}" title="本次变更文件中的悬空断链增量"><span class="tel-dot"></span>断链 Δ ${dl}</span>`
    );

    container.innerHTML = pills.join('');
}

function updateProgressIndicators() {
    if (!manifest) return;
    const total = manifest.files.length;
    let reviewed = 0;
    let flagged = 0;
    let notes = 0;

    manifest.files.forEach((f) => {
        const r = getReview(f.key);
        if (r.status === 'reviewed') reviewed++;
        if (r.status === 'flagged') flagged++;
        if (r.note && r.note.trim()) notes++;
    });

    const pct = total ? Math.round((reviewed / total) * 100) : 0;
    const label = document.getElementById('progress-label');
    const fill = document.getElementById('progress-fill');
    const flagPill = document.getElementById('flagged-pill');
    const signCounter = document.getElementById('signoff-counter');
    const reqBtn = document.getElementById('btn-request-changes');

    if (label) label.textContent = `已审 ${reviewed} / ${total}`;
    if (fill) fill.style.width = `${pct}%`;
    if (flagPill) {
        flagPill.textContent = `⚑ ${flagged} 待修订`;
        flagPill.classList.toggle('hidden', flagged === 0);
    }
    if (signCounter) {
        signCounter.textContent = `${notes} 批注 · ${flagged} 标红`;
    }
    if (reqBtn) {
        reqBtn.classList.toggle('warn-accent', flagged > 0);
    }
}

// ==================== Sidebar Triage ====================
function getVisibleFiles() {
    if (!manifest) return [];
    const q = searchQuery.trim().toLowerCase();
    return manifest.files.filter((f) => {
        const r = getReview(f.key);
        if (activeFilter === 'unreviewed' && r.status !== 'unreviewed') return false;
        if (activeFilter === 'added' && f.op !== 'added') return false;
        if (activeFilter === 'modified' && f.op !== 'modified') return false;
        if (activeFilter === 'flagged' && r.status !== 'flagged') return false;
        if (q) {
            const hay = `${f.title} ${f.label} ${f.path} ${f.department}`.toLowerCase();
            if (!hay.includes(q)) return false;
        }
        return true;
    });
}

function renderSidebar() {
    const container = document.getElementById('sidebar-container');
    if (!container || !manifest) return;
    container.innerHTML = '';

    const visible = getVisibleFiles();
    if (!visible.length) {
        container.innerHTML = `<div class="empty-state" style="margin:36px 12px;"><p>当前筛选条件下无匹配文件。</p></div>`;
        return;
    }

    const groups = [
        { key: 'synthesis', title: 'L3 综合综述 (Syntheses)' },
        { key: 'summary', title: 'L2 单源概述 (Summaries)' },
        { key: 'concept', title: 'L1 核心概念 (Concepts)' },
        { key: 'entity', title: 'L1 实体与工具 (Entities)' },
        { key: 'meta', title: '系统与元配置 (Meta)' },
    ];

    groups.forEach((grp) => {
        const items = visible.filter((f) => f.type === grp.key);
        if (!items.length) return;

        const sec = document.createElement('div');
        sec.className = 'sidebar-group';
        sec.innerHTML = `
            <div class="sidebar-group-head">
                <span>${grp.title}</span>
                <span class="group-count">${items.length}</span>
            </div>
        `;

        const ul = document.createElement('ul');
        ul.className = 'file-list';

        items.forEach((file) => {
            const rev = getReview(file.key);
            const li = document.createElement('li');
            li.className = `file-item${file.key === currentFileKey ? ' active' : ''}${
                rev.status === 'reviewed' ? ' is-reviewed' : ''
            }${rev.status === 'flagged' ? ' is-flagged' : ''}`;
            li.dataset.fileKey = file.key;

            const dotSymbol = rev.status === 'reviewed' ? '✓' : rev.status === 'flagged' ? '!' : '';
            const metricsHtml = `
                <span class="file-metrics">
                    ${file.additions ? `<span class="m-add">+${file.additions}</span>` : ''}
                    ${file.deletions ? `<span class="m-del">−${file.deletions}</span>` : ''}
                    <span class="op-tag ${file.op === 'added' ? 'add' : 'mod'}">${file.op === 'added' ? 'NEW' : 'MOD'}</span>
                </span>
            `;

            li.innerHTML = `
                <button class="review-dot ${rev.status}" title="切换审阅状态（未审 / 已审 / 标红）" aria-label="审阅状态">${dotSymbol}</button>
                <div class="file-main">
                    <div class="file-title" title="${escapeHtml(file.title)}">${escapeHtml(file.title)}</div>
                    <div class="file-sub">
                        <span class="file-slug" title="${escapeHtml(file.path)}">${escapeHtml(file.label)}</span>
                        ${metricsHtml}
                    </div>
                </div>
            `;

            li.querySelector('.review-dot').addEventListener('click', (e) => {
                e.stopPropagation();
                const order = ['unreviewed', 'reviewed', 'flagged'];
                const next = order[(order.indexOf(rev.status) + 1) % order.length];
                setFileStatus(file.key, next, false);
            });

            li.addEventListener('click', () => selectFile(file.key));
            ul.appendChild(li);
        });

        sec.appendChild(ul);
        container.appendChild(sec);
    });
}

// ==================== File Selection & Representation Rendering ====================
async function fetchFileText(relPath) {
    if (fileTextCache.has(relPath)) return fileTextCache.get(relPath);
    const res = await fetch('../../' + relPath);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const text = await res.text();
    fileTextCache.set(relPath, text);
    return text;
}

function selectFile(key, preferredMode = null) {
    if (!manifest) return;
    const file = manifest.files.find((f) => f.key === key);
    if (!file) return;

    currentFileKey = key;

    // Choose optimal default representation for this file type
    if (preferredMode) {
        currentRepMode = preferredMode;
    } else if (file.op === 'modified' && file.diff) {
        currentRepMode = currentRepMode === 'diff-split' ? 'diff-split' : 'diff-unified';
    } else {
        currentRepMode = 'rendered';
    }

    syncFocusDrawerForFile(file);
    renderSidebar();
    renderEgoGraph(file);
    renderActiveViewport(file);

    // Ensure active item stays visible in sidebar
    const activeEl = document.querySelector(`.file-item[data-file-key="${CSS.escape(key)}"]`);
    if (activeEl) activeEl.scrollIntoView({ block: 'nearest' });
}

function syncFocusDrawerForFile(file) {
    const rev = getReview(file.key);
    const hint = document.getElementById('active-file-hint');
    const tag = document.getElementById('current-file-status');
    const noteEl = document.getElementById('file-note-input');
    const btnApp = document.getElementById('btn-quick-approve');
    const btnFlag = document.getElementById('btn-quick-flag');

    if (hint) hint.textContent = file.path;
    if (tag) {
        tag.className = `file-status-tag ${rev.status}`;
        tag.textContent = rev.status === 'reviewed' ? '✓ 已审' : rev.status === 'flagged' ? '⚑ 待修订' : '未审';
    }
    if (noteEl && noteEl.value !== rev.note) {
        noteEl.value = rev.note || '';
    }
    btnApp?.classList.toggle('active', rev.status === 'reviewed');
    btnFlag?.classList.toggle('active', rev.status === 'flagged');
}

function updateRepresentationTabs(file) {
    const hasDiff = file.op === 'modified' && Boolean(file.diff);
    const hasSource = Boolean(file.originRawPath);

    const tabMap = {
        rendered: document.getElementById('btn-mode-rendered'),
        'diff-unified': document.getElementById('btn-mode-diff-unified'),
        'diff-split': document.getElementById('btn-mode-diff-split'),
        'source-split': document.getElementById('btn-mode-source-split'),
        raw: document.getElementById('btn-mode-raw'),
    };

    tabMap['diff-unified']?.classList.toggle('hidden', !hasDiff);
    tabMap['diff-split']?.classList.toggle('hidden', !hasDiff);
    tabMap['source-split']?.classList.toggle('hidden', !hasSource);
    if (tabMap.rendered) {
        tabMap.rendered.textContent = hasDiff ? '渲染终态' : '渲染阅读';
    }

    Object.entries(tabMap).forEach(([mode, btn]) => {
        if (btn) btn.classList.toggle('active', mode === currentRepMode);
    });
}

function renderToc(headings) {
    const toc = document.getElementById('doc-toc');
    if (!toc) return;
    const filtered = (headings || []).filter((h) => h.level >= 2 && h.level <= 3);
    if (filtered.length < 3 || currentRepMode !== 'rendered') {
        toc.classList.add('hidden');
        toc.innerHTML = '';
        return;
    }
    toc.classList.remove('hidden');
    toc.innerHTML =
        `<span class="toc-label">目录</span>` +
        filtered.map((h) => `<button class="toc-link" data-anchor="${h.id}">${escapeHtml(h.text)}</button>`).join('');

    toc.querySelectorAll('.toc-link').forEach((btn) => {
        btn.addEventListener('click', () => {
            const target = document.getElementById(btn.dataset.anchor);
            if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
    });
}

async function renderActiveViewport(file) {
    const viewportPath = document.getElementById('viewport-path');
    const viewportContent = document.getElementById('viewport-content');
    if (!viewportPath || !viewportContent) return;

    const parts = file.path.split('/');
    viewportPath.innerHTML = parts
        .map((p, idx) => (idx === parts.length - 1 ? `<span class="highlight">${escapeHtml(p)}</span>` : `<span>${escapeHtml(p)}</span><span>/</span>`))
        .join('');

    updateRepresentationTabs(file);
    const fullBleed = currentRepMode !== 'rendered';
    viewportContent.classList.toggle('full-bleed', fullBleed);

    if ((currentRepMode === 'diff-unified' || currentRepMode === 'diff-split') && file.diff) {
        renderToc([]);
        viewportContent.innerHTML = renderDiffView(file.diff, currentRepMode);
        viewportContent.scrollTop = 0;
        return;
    }

    viewportContent.innerHTML = `<div class="empty-state"><h3>正在加载内容…</h3></div>`;

    try {
        if (currentRepMode === 'source-split' && file.originRawPath) {
            renderToc([]);
            const [rawText, l2Text] = await Promise.all([
                fetchFileText(file.originRawPath),
                fetchFileText(file.path),
            ]);
            const rawParsed = parseMarkdownWithObsidian(rawText);
            const l2Parsed = parseMarkdownWithObsidian(l2Text);
            viewportContent.innerHTML = `
                <div class="split-compare">
                    <div class="split-pane">
                        <div class="split-pane-head">
                            <span>原始信源 (raw/)</span>
                            <span style="font-family:var(--font-mono);font-size:11px;">${escapeHtml(file.originRawPath)}</span>
                        </div>
                        <div class="split-pane-body">${rawParsed.html}</div>
                    </div>
                    <div class="split-pane">
                        <div class="split-pane-head">
                            <span>压缩产物 (${escapeHtml(file.tier)})</span>
                            <span style="font-family:var(--font-mono);font-size:11px;">${escapeHtml(file.path)}</span>
                        </div>
                        <div class="split-pane-body">${l2Parsed.html}</div>
                    </div>
                </div>
            `;
            viewportContent.scrollTop = 0;
            return;
        }

        const text = await fetchFileText(file.path);
        if (currentRepMode === 'raw' || !file.path.endsWith('.md')) {
            renderToc([]);
            viewportContent.innerHTML = `<pre class="raw-shell">${escapeHtml(text)}</pre>`;
        } else {
            const parsed = parseMarkdownWithObsidian(text);
            viewportContent.innerHTML = parsed.html;
            renderToc(parsed.headings);
        }
        viewportContent.scrollTop = 0;
    } catch (err) {
        renderToc([]);
        viewportContent.innerHTML = `
            <div class="empty-state">
                <h3>读取文件失败</h3>
                <p>${escapeHtml(file.path)} — ${escapeHtml(err.message)}</p>
            </div>
        `;
    }
}

// ==================== Contextual [[wikilink]] Hover Popover ====================
function showWikilinkPopover(chipEl) {
    const pop = document.getElementById('wikilink-popover');
    if (!pop || !manifest) return;
    const slug = chipEl.dataset.slug;
    if (!slug) return;

    const batchFile = chipEl.dataset.fileKey
        ? manifest.files.find((f) => f.key === chipEl.dataset.fileKey)
        : null;
    const wikiEntry = manifest.wikiIndex ? manifest.wikiIndex[slug] : null;
    if (!batchFile && !wikiEntry) return;

    const tier = batchFile ? `${batchFile.tier} · ${batchFile.op === 'added' ? '新增' : '修改'}` : `${wikiEntry.tier} · 既有节点`;
    const dept = batchFile ? batchFile.department : wikiEntry.department;
    const title = batchFile ? batchFile.title : wikiEntry.title;
    const excerpt = (batchFile && batchFile.excerpt) || (wikiEntry && wikiEntry.excerpt) || '无前置摘要。';

    document.getElementById('pop-tier').textContent = tier;
    document.getElementById('pop-dept').textContent = dept || '';
    document.getElementById('pop-title').textContent = title || slug;
    document.getElementById('pop-excerpt').textContent = excerpt;
    document.getElementById('pop-foot').textContent = batchFile
        ? '点击切换至该变更节点'
        : `路径：${wikiEntry.path}（点击查看只读预览）`;

    pop.classList.remove('hidden');

    const rect = chipEl.getBoundingClientRect();
    const pw = 320;
    const ph = pop.offsetHeight || 150;
    let left = rect.left;
    let top = rect.bottom + 8;
    if (left + pw > window.innerWidth - 14) left = window.innerWidth - pw - 14;
    if (left < 14) left = 14;
    if (top + ph > window.innerHeight - 14) top = rect.top - ph - 8;
    if (top < 14) top = 14;

    pop.style.left = `${left}px`;
    pop.style.top = `${top}px`;
}

function hideWikilinkPopover() {
    clearTimeout(popoverTimer);
    document.getElementById('wikilink-popover')?.classList.add('hidden');
}

async function openExternalPreviewModal(wikiPath, slug) {
    const modal = document.getElementById('signoff-modal');
    if (!modal) return;
    const badge = document.getElementById('signoff-modal-badge');
    const title = document.getElementById('signoff-modal-title');
    const desc = document.getElementById('signoff-modal-desc');
    const box = document.getElementById('signoff-modal-summary');

    badge.className = 'modal-badge';
    badge.textContent = '既有知识只读预览';
    title.textContent = slug;
    desc.textContent = wikiPath;
    box.innerHTML = '正在加载…';
    modal.classList.remove('hidden');

    try {
        const text = await fetchFileText(wikiPath);
        const parsed = parseMarkdownWithObsidian(text);
        box.innerHTML = `<div style="max-height:360px;overflow:auto;">${parsed.html}</div>`;
    } catch (e) {
        box.textContent = `加载失败：${e.message}`;
    }
}

function initWikilinkDelegation() {
    const vp = document.getElementById('viewport-content');
    if (!vp) return;

    vp.addEventListener('mouseover', (e) => {
        const chip = e.target.closest('.wikilink-chip');
        if (!chip || chip.classList.contains('unresolved')) return;
        clearTimeout(popoverTimer);
        popoverTimer = setTimeout(() => showWikilinkPopover(chip), 110);
    });

    vp.addEventListener('mouseout', (e) => {
        if (e.target.closest('.wikilink-chip')) hideWikilinkPopover();
    });

    vp.addEventListener('click', (e) => {
        const chip = e.target.closest('.wikilink-chip');
        if (!chip) return;
        e.preventDefault();
        hideWikilinkPopover();
        if (chip.dataset.fileKey) {
            selectFile(chip.dataset.fileKey);
        } else if (chip.dataset.wikiPath) {
            openExternalPreviewModal(chip.dataset.wikiPath, chip.dataset.slug);
        }
    });
}

// ==================== Review Actions & Navigation ====================
function setFileStatus(key, status, autoAdvance = false) {
    const rev = getReview(key);
    rev.status = status;
    saveReviewsToSession();
    updateProgressIndicators();
    renderSidebar();

    const active = manifest.files.find((f) => f.key === currentFileKey);
    if (active) syncFocusDrawerForFile(active);

    if (autoAdvance && status === 'reviewed') {
        const visible = getVisibleFiles();
        const curIdx = visible.findIndex((f) => f.key === key);
        const nextUnreviewed =
            visible.slice(curIdx + 1).find((f) => getReview(f.key).status === 'unreviewed') ||
            visible.find((f) => getReview(f.key).status === 'unreviewed');
        if (nextUnreviewed) selectFile(nextUnreviewed.key);
    }
}

function stepFile(delta) {
    const visible = getVisibleFiles();
    if (!visible.length) return;
    const idx = visible.findIndex((f) => f.key === currentFileKey);
    const nextIdx = idx === -1 ? 0 : Math.max(0, Math.min(visible.length - 1, idx + delta));
    selectFile(visible[nextIdx].key);
}

function switchWorkspaceMode(mode) {
    workspaceMode = mode;
    const isGraph = mode === 'graph';
    document.getElementById('review-workspace')?.classList.toggle('hidden', isGraph);
    document.getElementById('graph-workspace')?.classList.toggle('hidden', !isGraph);
    document.getElementById('mode-review')?.classList.toggle('active', !isGraph);
    document.getElementById('mode-graph')?.classList.toggle('active', isGraph);
    document.getElementById('mode-review')?.setAttribute('aria-selected', String(!isGraph));
    document.getElementById('mode-graph')?.setAttribute('aria-selected', String(isGraph));
    if (isGraph) {
        renderFullTopology(true);
    }
}

// ==================== Structured Carbon Sign-Off ====================
async function submitSignOff(decision) {
    if (!manifest) return;
    const globalNote = (document.getElementById('carbon-input')?.value || '').trim();
    const fileReviews = [];
    let reviewedCount = 0;

    manifest.files.forEach((f) => {
        const r = getReview(f.key);
        if (r.status === 'reviewed') reviewedCount++;
        if (r.status !== 'unreviewed' || (r.note && r.note.trim())) {
            fileReviews.push({
                key: f.key,
                path: f.path,
                title: f.title,
                status: r.status,
                note: (r.note || '').trim(),
            });
        }
    });

    const payload = {
        decision,
        feedback: globalNote,
        global_feedback: globalNote,
        reviewed_count: reviewedCount,
        total_count: manifest.files.length,
        file_reviews: fileReviews,
        batch_subtitle: manifest.metadata?.subtitle || '',
        commit_range: manifest.metadata?.commitRange || '',
        timestamp: new Date().toISOString(),
    };

    let apiResult = null;
    try {
        const res = await fetch('/api/approve', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload),
        });
        apiResult = await res.json();
    } catch (err) {
        apiResult = { status: 'offline', message: err.message };
    }

    const modal = document.getElementById('signoff-modal');
    const badge = document.getElementById('signoff-modal-badge');
    const title = document.getElementById('signoff-modal-title');
    const desc = document.getElementById('signoff-modal-desc');
    const box = document.getElementById('signoff-modal-summary');

    const isApproved = decision === 'approved';
    badge.className = `modal-badge${isApproved ? '' : ' warn'}`;
    badge.textContent = isApproved ? '✓ 落锁通过 (Approved)' : '⚑ 已标记退回修订 (Changes Requested)';
    title.textContent = isApproved ? '碳基直觉审阅已物理落锁' : '修订意见已写入本地审计反馈';
    desc.textContent =
        apiResult?.status === 'success'
            ? `结构化审计记录已写入 ${apiResult.path}（已审 ${reviewedCount}/${manifest.files.length}，含 ${fileReviews.length} 条文件级记录）。`
            : `当前处于 GitHub Pages 在线只读漫游模式（无本地写盘后端）。如需执行物理落锁，请 Clone 仓库后在本地运行 python3 .agents/skills/wiki-audit/audit-engine.py。`;

    const flaggedItems = fileReviews.filter((r) => r.status === 'flagged' || r.note);
    const lines = [];
    if (globalNote) {
        lines.push(`<div><strong>全局校正：</strong>${escapeHtml(globalNote)}</div>`);
    }
    if (flaggedItems.length) {
        lines.push(
            `<div style="margin-top:6px;"><strong>文件批注 (${flaggedItems.length})：</strong></div>` +
                flaggedItems
                    .map(
                        (it) =>
                            `<div>• <code>${escapeHtml(it.path)}</code> [${escapeHtml(it.status)}]${
                                it.note ? ` — ${escapeHtml(it.note)}` : ''
                            }</div>`
                    )
                    .join('')
        );
    }
    if (!lines.length) {
        lines.push(`<div>无额外修改意见；批次「${escapeHtml(manifest.metadata?.subtitle || '')}」可直接执行 Git 提交或后续 <code>/wiki-dream</code>。</div>`);
    }
    box.innerHTML = lines.join('');
    modal.classList.remove('hidden');
}

// ==================== Event Wiring & Keyboard Shortcuts ====================
function setupEvents() {
    document.getElementById('btn-theme')?.addEventListener('click', toggleTheme);
    document.getElementById('mode-review')?.addEventListener('click', () => switchWorkspaceMode('review'));
    document.getElementById('mode-graph')?.addEventListener('click', () => switchWorkspaceMode('graph'));
    document.getElementById('btn-expand-graph')?.addEventListener('click', () => switchWorkspaceMode('graph'));

    document.getElementById('btn-toggle-left')?.addEventListener('click', () => {
        document.getElementById('sidebar')?.classList.toggle('collapsed');
    });
    document.getElementById('btn-toggle-right')?.addEventListener('click', () => {
        document.getElementById('focus-drawer')?.classList.toggle('collapsed');
    });

    // Search & filter pills
    document.getElementById('file-search')?.addEventListener('input', (e) => {
        searchQuery = e.target.value;
        renderSidebar();
    });
    document.querySelectorAll('#filter-pills .filter-pill').forEach((btn) => {
        btn.addEventListener('click', () => {
            activeFilter = btn.dataset.filter;
            document.querySelectorAll('#filter-pills .filter-pill').forEach((b) => b.classList.toggle('active', b === btn));
            renderSidebar();
        });
    });

    // Representation tabs
    document.querySelectorAll('#rep-tabs .rep-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
            const file = manifest?.files.find((f) => f.key === currentFileKey);
            if (!file) return;
            currentRepMode = btn.dataset.mode;
            renderActiveViewport(file);
        });
    });

    // Quick approve / flag
    document.getElementById('btn-quick-approve')?.addEventListener('click', () => {
        if (!currentFileKey) return;
        const cur = getReview(currentFileKey).status;
        setFileStatus(currentFileKey, cur === 'reviewed' ? 'unreviewed' : 'reviewed', cur !== 'reviewed');
    });
    document.getElementById('btn-quick-flag')?.addEventListener('click', () => {
        if (!currentFileKey) return;
        const cur = getReview(currentFileKey).status;
        const next = cur === 'flagged' ? 'unreviewed' : 'flagged';
        setFileStatus(currentFileKey, next, false);
        if (next === 'flagged') {
            document.getElementById('focus-drawer')?.classList.remove('collapsed');
            document.getElementById('file-note-input')?.focus();
        }
    });

    // Per-file note input
    document.getElementById('file-note-input')?.addEventListener('input', (e) => {
        if (!currentFileKey) return;
        const rev = getReview(currentFileKey);
        rev.note = e.target.value;
        saveReviewsToSession();
        updateProgressIndicators();
    });

    // Sign-off actions
    document.getElementById('btn-approve')?.addEventListener('click', () => submitSignOff('approved'));
    document.getElementById('btn-request-changes')?.addEventListener('click', () => submitSignOff('changes_requested'));
    document.getElementById('btn-close-signoff')?.addEventListener('click', () => {
        document.getElementById('signoff-modal')?.classList.add('hidden');
    });

    // Manual & Shortcuts modal
    const manualModal = document.getElementById('manual-modal');
    document.getElementById('btn-manual')?.addEventListener('click', () => manualModal?.classList.remove('hidden'));
    document.getElementById('btn-close-manual')?.addEventListener('click', () => manualModal?.classList.add('hidden'));
    manualModal?.addEventListener('click', (e) => {
        if (e.target === manualModal) manualModal.classList.add('hidden');
    });
    document.getElementById('signoff-modal')?.addEventListener('click', (e) => {
        if (e.target.id === 'signoff-modal') e.target.classList.add('hidden');
    });

    // Global keyboard navigation
    window.addEventListener('keydown', (e) => {
        const tag = (document.activeElement?.tagName || '').toLowerCase();
        const typing = tag === 'input' || tag === 'textarea';

        if (e.key === 'Escape') {
            document.getElementById('manual-modal')?.classList.add('hidden');
            document.getElementById('signoff-modal')?.classList.add('hidden');
            if (typing) document.activeElement.blur();
            return;
        }
        if (typing || e.metaKey || e.ctrlKey || e.altKey) return;

        switch (e.key) {
            case 'j':
            case 'ArrowDown':
                if (workspaceMode === 'review') {
                    e.preventDefault();
                    stepFile(1);
                }
                break;
            case 'k':
            case 'ArrowUp':
                if (workspaceMode === 'review') {
                    e.preventDefault();
                    stepFile(-1);
                }
                break;
            case 'r':
            case 'R':
                if (workspaceMode === 'review' && currentFileKey) {
                    e.preventDefault();
                    const cur = getReview(currentFileKey).status;
                    setFileStatus(currentFileKey, cur === 'reviewed' ? 'unreviewed' : 'reviewed', cur !== 'reviewed');
                }
                break;
            case 'f':
            case 'F':
                if (workspaceMode === 'review' && currentFileKey) {
                    e.preventDefault();
                    setFileStatus(currentFileKey, 'flagged', false);
                    document.getElementById('focus-drawer')?.classList.remove('collapsed');
                    document.getElementById('file-note-input')?.focus();
                }
                break;
            case 'g':
            case 'G':
                e.preventDefault();
                switchWorkspaceMode(workspaceMode === 'review' ? 'graph' : 'review');
                break;
            case 's':
            case 'S':
                if (workspaceMode === 'review' && currentFileKey) {
                    const file = manifest?.files.find((f) => f.key === currentFileKey);
                    if (!file) break;
                    e.preventDefault();
                    if (file.originRawPath) {
                        currentRepMode = currentRepMode === 'source-split' ? 'rendered' : 'source-split';
                        renderActiveViewport(file);
                    } else if (file.op === 'modified' && file.diff) {
                        currentRepMode = currentRepMode === 'diff-split' ? 'diff-unified' : 'diff-split';
                        renderActiveViewport(file);
                    }
                }
                break;
            case 't':
            case 'T':
                e.preventDefault();
                toggleTheme();
                break;
            case '[':
                e.preventDefault();
                document.getElementById('sidebar')?.classList.toggle('collapsed');
                break;
            case ']':
                e.preventDefault();
                document.getElementById('focus-drawer')?.classList.toggle('collapsed');
                break;
            case '/':
                if (workspaceMode === 'review') {
                    e.preventDefault();
                    document.getElementById('sidebar')?.classList.remove('collapsed');
                    document.getElementById('file-search')?.focus();
                }
                break;
            case '?':
                e.preventDefault();
                manualModal?.classList.toggle('hidden');
                break;
        }
    });
}

// ==================== Bootloader ====================
async function loadAuditor() {
    try {
        const res = await fetch(`manifest.json?ts=${Date.now()}`);
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        manifest = await res.json();

        restoreReviewsFromSession();
        renderTelemetry();
        updateProgressIndicators();
        renderSidebar();

        if (manifest.files && manifest.files.length > 0) {
            selectFile(manifest.files[0].key);
        } else {
            document.getElementById('viewport-content').innerHTML =
                `<div class="empty-state"><h3>当前无待审计变更</h3><p>工作区和近期提交均未包含可审计的 wiki 变更。</p></div>`;
        }
    } catch (err) {
        console.error('Failed to initialize Auditor:', err);
        document.getElementById('viewport-content').innerHTML = `
            <div class="empty-state">
                <h3>装载 manifest.json 失败</h3>
                <p>请在仓库根目录运行 <code>python3 .agents/skills/wiki-audit/audit-engine.py</code> 并访问 <code>http://localhost:8420/visuals/ingest-auditor/index.html</code>。</p>
            </div>
        `;
    }
}

window.addEventListener('DOMContentLoaded', () => {
    initTheme();
    setupEvents();
    initWikilinkDelegation();
    initFullGraphInteractions();
    loadAuditor();
});
