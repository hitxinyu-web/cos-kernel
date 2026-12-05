/**
 * Ingest Auditor 4.0 — Zero-Dependency Markdown, GFM & Obsidian Parser
 * Features:
 * - Multi-line YAML frontmatter with tags/aliases capsules & clickable origin provenance
 * - Zero-CDN GFM blocks (headings with TOC anchors, tables, code fences, lists, callouts)
 * - Full Obsidian Callouts (NOTE, TIP, IMPORTANT, WARNING, CAUTION, INSIGHT, ABSTRACT, KNOWLEDGE, SUMMARY, VISUAL)
 * - Semantic [[wikilink]] chips wired to contextual hover micro-previews
 */

function parseYamlFrontmatter(text) {
    const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/);
    if (!m) return { fm: null, body: text };
    const yamlText = m[1];
    const body = text.slice(m[0].length);
    const fm = {};
    let currentListKey = null;

    yamlText.split(/\r?\n/).forEach((rawLine) => {
        const line = rawLine.trimEnd();
        if (!line.trim() || line.trim().startsWith('#')) return;
        const listMatch = line.match(/^\s*-\s+(.*)$/);
        if (listMatch && currentListKey) {
            const val = listMatch[1].trim().replace(/^["']|["']$/g, '');
            if (val) fm[currentListKey].push(val);
            return;
        }
        const colonIdx = line.indexOf(':');
        if (colonIdx !== -1) {
            const key = line.slice(0, colonIdx).trim();
            const rawVal = line.slice(colonIdx + 1).trim();
            if (!rawVal) {
                currentListKey = key;
                fm[key] = [];
            } else {
                currentListKey = null;
                if (rawVal.startsWith('[') && rawVal.endsWith(']')) {
                    fm[key] = rawVal
                        .slice(1, -1)
                        .split(',')
                        .map((s) => s.trim().replace(/^["']|["']$/g, ''))
                        .filter(Boolean);
                } else {
                    fm[key] = rawVal.replace(/^["']|["']$/g, '');
                }
            }
        }
    });

    return { fm, body };
}

function renderFrontmatterHtml(fm) {
    if (!fm || Object.keys(fm).length === 0) return '';
    const scalars = [];
    const listGroups = [];

    Object.entries(fm).forEach(([k, v]) => {
        if (Array.isArray(v)) {
            if (v.length) listGroups.push({ key: k, items: v });
        } else if (v !== '' && v !== null && v !== undefined) {
            scalars.push({ key: k, val: String(v) });
        }
    });

    const scalarHtml = scalars
        .map(({ key, val }) => {
            const renderedVal = renderInline(val);
            return `<span class="fm-item"><span class="fm-key">${escapeHtml(key)}</span><span class="fm-val">${renderedVal}</span></span>`;
        })
        .join('');

    const tagsHtml = listGroups
        .map(
            ({ key, items }) => `
            <div class="fm-tags">
                <span class="fm-key" style="font-size:11px;margin-right:4px;">${escapeHtml(key)}:</span>
                ${items.map((it) => `<span class="fm-tag">${escapeHtml(it)}</span>`).join('')}
            </div>`
        )
        .join('');

    return `
        <div class="fm-card">
            <div class="fm-header"><span>YAML 元数据与溯源</span></div>
            <div class="fm-grid">${scalarHtml}</div>
            ${tagsHtml}
        </div>
    `;
}

function resolveWikilinkChip(rawTarget, customLabel) {
    const cleanTarget = rawTarget.split('#')[0].trim().replace(/\.md$/i, '');
    const slug = (cleanTarget.includes('/') ? cleanTarget.split('/').pop() : cleanTarget).toLowerCase();
    const display = (customLabel || cleanTarget).trim();

    let inBatch = null;
    let inWiki = null;
    if (typeof manifest !== 'undefined' && manifest) {
        inBatch = (manifest.files || []).find(
            (f) => f.label.toLowerCase() === slug || f.path.split('/').pop().replace(/\.md$/i, '').toLowerCase() === slug
        );
        if (manifest.wikiIndex && manifest.wikiIndex[slug]) {
            inWiki = manifest.wikiIndex[slug];
        }
    }

    if (inBatch) {
        return `<a href="#" class="wikilink-chip in-batch" data-slug="${escapeHtml(slug)}" data-file-key="${escapeHtml(inBatch.key)}"><span class="wikilink-dot"></span>${escapeHtml(display)}</a>`;
    }
    if (inWiki) {
        return `<a href="#" class="wikilink-chip" data-slug="${escapeHtml(slug)}" data-wiki-path="${escapeHtml(inWiki.path)}"><span class="wikilink-dot"></span>${escapeHtml(display)}</a>`;
    }
    return `<span class="wikilink-chip unresolved" data-slug="${escapeHtml(slug)}" title="未在当前索引映射中命中该 slug">${escapeHtml(display)}</span>`;
}

function renderInline(rawText) {
    if (!rawText) return '';
    // Protect inline code spans first
    const tokens = [];
    const stash = (html) => {
        const idx = tokens.length;
        tokens.push(html);
        return `\u0000T${idx}\u0000`;
    };

    let s = rawText.replace(/`([^`\n]+)`/g, (_, code) => stash(`<code>${escapeHtml(code)}</code>`));

    // Protect Obsidian wikilinks before HTML escaping
    s = s.replace(/\[\[([^\]|]+)\|([^\]]+)\]\]/g, (_, target, label) => stash(resolveWikilinkChip(target, label)));
    s = s.replace(/\[\[([^\]]+)\]\]/g, (_, target) => stash(resolveWikilinkChip(target, null)));

    // Protect Markdown links [label](url) — upgrade relative .md wiki links to interactive hover chips
    s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, label, url) => {
        if (!/^https?:/i.test(url) && /\.md(?:#.*)?$/i.test(url)) {
            const slug = url.split('#')[0].split('/').pop().replace(/\.md$/i, '');
            if (slug) return stash(resolveWikilinkChip(slug, label));
        }
        const safeUrl = /^(https?:|file:|\/|\.\.?\/)/i.test(url) ? url : '#';
        const isExternal = /^https?:/i.test(safeUrl);
        return stash(
            `<a href="${escapeHtml(safeUrl)}" ${isExternal ? 'target="_blank" rel="noopener"' : ''} style="color:var(--c-concept);text-decoration:underline;">${escapeHtml(label)}</a>`
        );
    });

    // Escape remaining HTML safely
    s = escapeHtml(s);

    // Inline math ($...$)
    s = s.replace(/(?<!\\)\$([^$\n]+?)\$/g, '<span class="math-inline">$1</span>');
    // Bold + italic
    s = s.replace(/\*\*\*([^*]+)\*\*\*/g, '<strong><em>$1</em></strong>');
    s = s.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    s = s.replace(/~~([^~]+)~~/g, '<del>$1</del>');
    s = s.replace(/(^|[\s(（])\*([^*\n]+)\*(?=[\s).,。，；;:：!?！？]|$)/g, '$1<em>$2</em>');

    // Restore stashed tokens
    return s.replace(/\u0000T(\d+)\u0000/g, (_, i) => tokens[Number(i)]);
}

function parseTableBlock(lines, startIdx) {
    const headerLine = lines[startIdx];
    const sepLine = lines[startIdx + 1];
    if (!sepLine || !/^\s*\|?[\s:-]+\|[\s|:-]*$/.test(sepLine)) return null;

    const splitCells = (row) => {
        let trimmed = row.trim();
        if (trimmed.startsWith('|')) trimmed = trimmed.slice(1);
        if (trimmed.endsWith('|')) trimmed = trimmed.slice(0, -1);
        return trimmed.split('|').map((c) => c.trim());
    };

    const headers = splitCells(headerLine);
    const bodyRows = [];
    let i = startIdx + 2;
    while (i < lines.length && lines[i].includes('|') && lines[i].trim() !== '') {
        bodyRows.push(splitCells(lines[i]));
        i++;
    }

    const ths = headers.map((h) => `<th>${renderInline(h)}</th>`).join('');
    const trs = bodyRows
        .map((cells) => `<tr>${headers.map((_, idx) => `<td>${renderInline(cells[idx] || '')}</td>`).join('')}</tr>`)
        .join('');

    return {
        html: `<div class="table-wrap"><table><thead><tr>${ths}</tr></thead><tbody>${trs}</tbody></table></div>`,
        nextIdx: i,
    };
}

function parseBlockquoteOrCallout(lines, startIdx) {
    const rawBlock = [];
    let i = startIdx;
    while (i < lines.length && /^\s*>/.test(lines[i])) {
        rawBlock.push(lines[i].replace(/^\s*>\s?/, ''));
        i++;
    }

    const first = rawBlock[0] || '';
    const calloutMatch = first.match(/^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION|INSIGHT|ABSTRACT|KNOWLEDGE|SUMMARY|VISUAL)\]\s*(.*)$/i);
    if (calloutMatch) {
        const type = calloutMatch[1].toUpperCase();
        const title = calloutMatch[2].trim() || type;
        const innerLines = rawBlock.slice(1);
        const innerHtml = parseMarkdownBlocks(innerLines.join('\n')).html;
        return {
            html: `
                <div class="callout callout-${type.toLowerCase()}">
                    <div class="callout-title">${escapeHtml(title)}</div>
                    <div class="callout-body">${innerHtml}</div>
                </div>
            `,
            nextIdx: i,
        };
    }

    const innerHtml = parseMarkdownBlocks(rawBlock.join('\n')).html;
    return {
        html: `<blockquote>${innerHtml}</blockquote>`,
        nextIdx: i,
    };
}

function parseMarkdownBlocks(markdown) {
    const lines = markdown.split(/\r?\n/);
    const out = [];
    const headings = [];
    let i = 0;

    while (i < lines.length) {
        const line = lines[i];
        const trimmed = line.trim();

        if (!trimmed) {
            i++;
            continue;
        }

        // Fenced code blocks
        const fenceMatch = trimmed.match(/^(`{3,}|~{3,})(.*)$/);
        if (fenceMatch) {
            const fenceChar = fenceMatch[1][0];
            const fenceLen = fenceMatch[1].length;
            const lang = fenceMatch[2].trim();
            const codeLines = [];
            i++;
            while (i < lines.length) {
                const closeMatch = lines[i].trim().match(new RegExp(`^${fenceChar}{${fenceLen},}\\s*$`));
                if (closeMatch) {
                    i++;
                    break;
                }
                codeLines.push(lines[i]);
                i++;
            }
            const langBadge = lang ? `<span class="code-lang-badge">${escapeHtml(lang)}</span>` : '';
            out.push(`<pre>${langBadge}<code>${escapeHtml(codeLines.join('\n'))}</code></pre>`);
            continue;
        }

        // Display math block $$...$$
        if (trimmed.startsWith('$$')) {
            const mathLines = [];
            if (trimmed.endsWith('$$') && trimmed.length > 4) {
                mathLines.push(trimmed.slice(2, -2).trim());
                i++;
            } else {
                i++;
                while (i < lines.length && !lines[i].trim().startsWith('$$')) {
                    mathLines.push(lines[i]);
                    i++;
                }
                if (i < lines.length) i++;
            }
            out.push(`<pre class="math-block"><code>${escapeHtml(mathLines.join('\n'))}</code></pre>`);
            continue;
        }

        // Horizontal rule
        if (/^(-{3,}|\*{3,}|_{3,})$/.test(trimmed)) {
            out.push('<hr>');
            i++;
            continue;
        }

        // Headings
        const hMatch = line.match(/^(#{1,4})\s+(.+)$/);
        if (hMatch) {
            const level = hMatch[1].length;
            const rawTitle = hMatch[2].trim();
            const cleanText = rawTitle
                .replace(/\[\[([^\]|]+)\|([^\]]+)\]\]/g, '$2')
                .replace(/\[\[([^\]]+)\]\]/g, '$1')
                .replace(/[*`#]/g, '')
                .trim();
            const id = `sec-${headings.length}-${cleanText.toLowerCase().replace(/[^a-z0-9\u4e00-\u9fff]+/g, '-').slice(0, 32)}`;
            headings.push({ level, text: cleanText, id });
            out.push(`<h${level} id="${id}">${renderInline(rawTitle)}</h${level}>`);
            i++;
            continue;
        }

        // Blockquotes / Obsidian Callouts
        if (/^\s*>/.test(line)) {
            const res = parseBlockquoteOrCallout(lines, i);
            out.push(res.html);
            i = res.nextIdx;
            continue;
        }

        // Tables
        if (line.includes('|') && i + 1 < lines.length && /^\s*\|?[\s:-]+\|[\s|:-]*$/.test(lines[i + 1])) {
            const res = parseTableBlock(lines, i);
            if (res) {
                out.push(res.html);
                i = res.nextIdx;
                continue;
            }
        }

        // Unordered / Ordered lists
        const ulMatch = line.match(/^(\s*)[-*+]\s+(.*)$/);
        const olMatch = line.match(/^(\s*)\d+\.\s+(.*)$/);
        if (ulMatch || olMatch) {
            const isOrdered = Boolean(olMatch);
            const tag = isOrdered ? 'ol' : 'ul';
            const items = [];
            while (i < lines.length) {
                const cur = lines[i];
                const m = isOrdered ? cur.match(/^\s*\d+\.\s+(.*)$/) : cur.match(/^\s*[-*+]\s+(.*)$/);
                if (m) {
                    items.push(m[1]);
                    i++;
                } else if (/^\s{2,}\S/.test(cur) && items.length > 0) {
                    items[items.length - 1] += ' ' + cur.trim();
                    i++;
                } else {
                    break;
                }
            }
            out.push(`<${tag}>${items.map((it) => `<li>${renderInline(it)}</li>`).join('')}</${tag}>`);
            continue;
        }

        // Paragraph
        const paraLines = [trimmed];
        i++;
        while (i < lines.length) {
            const next = lines[i];
            const nt = next.trim();
            if (
                !nt ||
                /^#{1,4}\s/.test(next) ||
                /^\s*>/.test(next) ||
                /^(`{3,}|~{3,})/.test(nt) ||
                /^(-{3,}|\*{3,}|_{3,})$/.test(nt) ||
                /^\s*[-*+]\s+/.test(next) ||
                /^\s*\d+\.\s+/.test(next)
            ) {
                break;
            }
            paraLines.push(nt);
            i++;
        }
        out.push(`<p>${renderInline(paraLines.join(' '))}</p>`);
    }

    return { html: out.join('\n'), headings };
}

function parseMarkdownWithObsidian(text) {
    if (!text) return { html: '', headings: [] };
    const { fm, body } = parseYamlFrontmatter(text);
    const fmHtml = renderFrontmatterHtml(fm);
    const { html, headings } = parseMarkdownBlocks(body);
    return {
        html: `<div class="reading-shell">${fmHtml}<article class="markdown-preview">${html}</article></div>`,
        headings,
    };
}
