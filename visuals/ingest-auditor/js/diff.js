/**
 * Ingest Auditor 4.0 — High-Bandwidth Diff Engine
 * Supports Unified Diff (with dual line numbers + word-level inline highlights)
 * and Side-by-Side Split Diff to eliminate split-attention mental caching.
 */

function escapeHtml(text) {
    if (text === null || text === undefined) return '';
    return String(text)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
}

/**
 * Compute inline word/character-level diff between an old line and a new line.
 * Uses prefix/suffix trimming + lightweight token LCS for fast, crisp highlights.
 */
function computeInlinePairHtml(oldLine, newLine) {
    if (oldLine === newLine) {
        const esc = escapeHtml(oldLine);
        return { oldHtml: esc, newHtml: esc };
    }
    // Tokenize into words, CJK chars, and punctuation/whitespace
    const tokenize = (str) => str.match(/[\u4e00-\u9fff]|[A-Za-z0-9_.-]+|\s+|./g) || [];
    const a = tokenize(oldLine);
    const b = tokenize(newLine);

    // Guard against huge minified lines
    if (a.length * b.length > 25000) {
        return {
            oldHtml: `<span class="diff-word-del">${escapeHtml(oldLine)}</span>`,
            newHtml: `<span class="diff-word-add">${escapeHtml(newLine)}</span>`,
        };
    }

    let prefix = 0;
    while (prefix < a.length && prefix < b.length && a[prefix] === b[prefix]) prefix++;
    let suffix = 0;
    while (
        suffix < a.length - prefix &&
        suffix < b.length - prefix &&
        a[a.length - 1 - suffix] === b[b.length - 1 - suffix]
    ) {
        suffix++;
    }

    const aMid = a.slice(prefix, a.length - suffix);
    const bMid = b.slice(prefix, b.length - suffix);

    // LCS on middle segment
    const m = aMid.length;
    const n = bMid.length;
    const dp = Array.from({ length: m + 1 }, () => new Uint16Array(n + 1));
    for (let i = m - 1; i >= 0; i--) {
        for (let j = n - 1; j >= 0; j--) {
            dp[i][j] = aMid[i] === bMid[j] ? dp[i + 1][j + 1] + 1 : Math.max(dp[i + 1][j], dp[i][j + 1]);
        }
    }

    let oldMid = '';
    let newMid = '';
    let i = 0;
    let j = 0;
    let delBuf = '';
    let addBuf = '';

    const flush = () => {
        if (delBuf) {
            oldMid += `<span class="diff-word-del">${escapeHtml(delBuf)}</span>`;
            delBuf = '';
        }
        if (addBuf) {
            newMid += `<span class="diff-word-add">${escapeHtml(addBuf)}</span>`;
            addBuf = '';
        }
    };

    while (i < m && j < n) {
        if (aMid[i] === bMid[j]) {
            flush();
            const esc = escapeHtml(aMid[i]);
            oldMid += esc;
            newMid += esc;
            i++;
            j++;
        } else if (dp[i + 1][j] >= dp[i][j + 1]) {
            delBuf += aMid[i++];
        } else {
            addBuf += bMid[j++];
        }
    }
    while (i < m) delBuf += aMid[i++];
    while (j < n) addBuf += bMid[j++];
    flush();

    const preHtml = escapeHtml(a.slice(0, prefix).join(''));
    const sufHtml = escapeHtml(a.slice(a.length - suffix).join(''));
    return {
        oldHtml: preHtml + oldMid + sufHtml,
        newHtml: preHtml + newMid + sufHtml,
    };
}

/**
 * Parse unified git diff string into structured hunks with line numbers.
 */
function parseUnifiedDiff(diffText) {
    const lines = (diffText || '').split('\n');
    const hunks = [];
    let current = null;
    let oldLn = 0;
    let newLn = 0;
    let totalAdds = 0;
    let totalDels = 0;

    lines.forEach((raw) => {
        if (raw.startsWith('@@')) {
            const m = raw.match(/@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@(.*)/);
            oldLn = m ? parseInt(m[1], 10) : 1;
            newLn = m ? parseInt(m[2], 10) : 1;
            current = { header: raw, rows: [] };
            hunks.push(current);
            return;
        }
        if (
            raw.startsWith('diff --git') ||
            raw.startsWith('index ') ||
            raw.startsWith('--- ') ||
            raw.startsWith('+++ ') ||
            raw.startsWith('rename from') ||
            raw.startsWith('rename to') ||
            raw.startsWith('similarity index') ||
            raw === '\\ No newline at end of file'
        ) {
            return;
        }
        if (!current) return;

        if (raw.startsWith('+')) {
            totalAdds++;
            current.rows.push({ type: 'add', oldLn: null, newLn: newLn++, text: raw.slice(1) });
        } else if (raw.startsWith('-')) {
            totalDels++;
            current.rows.push({ type: 'del', oldLn: oldLn++, newLn: null, text: raw.slice(1) });
        } else if (raw.startsWith(' ') || raw === '') {
            current.rows.push({ type: 'ctx', oldLn: oldLn++, newLn: newLn++, text: raw.startsWith(' ') ? raw.slice(1) : '' });
        }
    });

    return { hunks, totalAdds, totalDels };
}

/**
 * Pair adjacent del/add blocks inside a hunk to attach word-level HTML highlights.
 */
function enrichHunkWithInlineDiff(rows) {
    const out = [];
    let i = 0;
    while (i < rows.length) {
        if (rows[i].type === 'del') {
            const dels = [];
            while (i < rows.length && rows[i].type === 'del') dels.push(rows[i++]);
            const adds = [];
            while (i < rows.length && rows[i].type === 'add') adds.push(rows[i++]);

            const pairCount = Math.min(dels.length, adds.length);
            for (let k = 0; k < pairCount; k++) {
                const { oldHtml, newHtml } = computeInlinePairHtml(dels[k].text, adds[k].text);
                dels[k].html = oldHtml;
                adds[k].html = newHtml;
            }
            dels.forEach((d) => {
                if (d.html === undefined) d.html = escapeHtml(d.text);
                out.push(d);
            });
            adds.forEach((a) => {
                if (a.html === undefined) a.html = escapeHtml(a.text);
                out.push(a);
            });
        } else {
            rows[i].html = escapeHtml(rows[i].text);
            out.push(rows[i++]);
        }
    }
    return out;
}

function renderDiffView(diffText, mode = 'diff-unified') {
    const { hunks, totalAdds, totalDels } = parseUnifiedDiff(diffText);
    if (!hunks.length) {
        return `<div class="empty-state"><h3>无行级文本差异</h3><p>该文件可能仅发生了重命名、权限变更或空白改动。</p></div>`;
    }

    const summaryBar = `
        <div class="diff-summary-bar">
            <span>共 <strong>${hunks.length}</strong> 处变更块 (Hunks)</span>
            <span class="file-metrics">
                <span class="m-add">+${totalAdds}</span>
                <span class="m-del">−${totalDels}</span>
            </span>
        </div>
    `;

    if (mode === 'diff-split') {
        let rowsHtml = '';
        hunks.forEach((hunk) => {
            const enriched = enrichHunkWithInlineDiff(hunk.rows);
            rowsHtml += `<tr class="diff-row hunk"><td colspan="4">${escapeHtml(hunk.header)}</td></tr>`;

            let i = 0;
            while (i < enriched.length) {
                const row = enriched[i];
                if (row.type === 'ctx') {
                    rowsHtml += `
                        <tr class="diff-row ctx">
                            <td class="diff-ln">${row.oldLn}</td>
                            <td class="diff-split-sep">${row.html}</td>
                            <td class="diff-ln">${row.newLn}</td>
                            <td>${row.html}</td>
                        </tr>
                    `;
                    i++;
                } else {
                    const dels = [];
                    while (i < enriched.length && enriched[i].type === 'del') dels.push(enriched[i++]);
                    const adds = [];
                    while (i < enriched.length && enriched[i].type === 'add') adds.push(enriched[i++]);
                    const maxLen = Math.max(dels.length, adds.length);
                    for (let k = 0; k < maxLen; k++) {
                        const d = dels[k];
                        const a = adds[k];
                        rowsHtml += `
                            <tr class="diff-row">
                                <td class="diff-ln ${d ? 'diff-row del' : ''}">${d ? d.oldLn : ''}</td>
                                <td class="diff-split-sep ${d ? 'diff-row del' : ''}">${d ? d.html : ''}</td>
                                <td class="diff-ln ${a ? 'diff-row add' : ''}">${a ? a.newLn : ''}</td>
                                <td class="${a ? 'diff-row add' : ''}">${a ? a.html : ''}</td>
                            </tr>
                        `;
                    }
                }
            }
        });

        return `
            <div class="diff-shell">
                ${summaryBar}
                <table class="diff-table">
                    <colgroup>
                        <col style="width:46px">
                        <col style="width:calc(50% - 46px)">
                        <col style="width:46px">
                        <col style="width:calc(50% - 46px)">
                    </colgroup>
                    <tbody>${rowsHtml}</tbody>
                </table>
            </div>
        `;
    }

    // Unified Diff with dual line numbers & inline word highlights
    let rowsHtml = '';
    hunks.forEach((hunk) => {
        const enriched = enrichHunkWithInlineDiff(hunk.rows);
        rowsHtml += `<tr class="diff-row hunk"><td colspan="4">${escapeHtml(hunk.header)}</td></tr>`;
        enriched.forEach((row) => {
            const sign = row.type === 'add' ? '+' : row.type === 'del' ? '−' : ' ';
            rowsHtml += `
                <tr class="diff-row ${row.type}">
                    <td class="diff-ln">${row.oldLn ?? ''}</td>
                    <td class="diff-ln">${row.newLn ?? ''}</td>
                    <td class="diff-sign">${sign}</td>
                    <td>${row.html}</td>
                </tr>
            `;
        });
    });

    return `
        <div class="diff-shell">
            ${summaryBar}
            <table class="diff-table">
                <colgroup>
                    <col style="width:46px">
                    <col style="width:46px">
                    <col style="width:24px">
                    <col>
                </colgroup>
                <tbody>${rowsHtml}</tbody>
            </table>
        </div>
    `;
}
