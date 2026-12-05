/**
 * Ingest Auditor 4.0 — Dual-Scale Synapse Topology Engine
 * 1) Local 1-Hop Ego-Graph (Working-Memory Bounded <=9 neighbors, zero label overlap)
 * 2) Full-Canvas Layered / Deterministic Force Graph with pan, zoom, role filters,
 *    and 1-Hop hover spotlight.
 */

const GRAPH_STATE = {
    layout: 'layered', // 'layered' | 'force'
    roles: new Set(['synthesis', 'summary', 'concept', 'entity', 'external']),
    search: '',
    scale: 1,
    tx: 40,
    ty: 40,
    isPanning: false,
    panStartX: 0,
    panStartY: 0,
    selectedNodeId: null,
};

function getNodeColorVar(node) {
    if (node.external) return 'var(--text-muted)';
    switch (node.type) {
        case 'synthesis': return 'var(--c-l3)';
        case 'summary': return 'var(--c-l2)';
        case 'concept': return 'var(--c-concept)';
        case 'entity': return 'var(--c-entity)';
        default: return 'var(--c-meta)';
    }
}

function getNodeBgVar(node) {
    if (node.external) return 'var(--bg-subtle)';
    switch (node.type) {
        case 'synthesis': return 'var(--c-l3-bg)';
        case 'summary': return 'var(--c-l2-bg)';
        case 'concept': return 'var(--c-concept-bg)';
        case 'entity': return 'var(--c-entity-bg)';
        default: return 'var(--c-meta-bg)';
    }
}

function trunc(str, maxLen) {
    if (!str) return '';
    return str.length > maxLen ? str.slice(0, maxLen - 1) + '…' : str;
}

function svgEl(tag, attrs = {}) {
    const el = document.createElementNS('http://www.w3.org/2000/svg', tag);
    Object.entries(attrs).forEach(([k, v]) => el.setAttribute(k, String(v)));
    return el;
}

/**
 * 1) Local 1-Hop Ego-Graph inside Right Focus Drawer
 * Clean 3-column flow: Incoming -> Active Focus -> Outgoing (bounded <= 9 neighbors)
 */
function renderEgoGraph(activeFile) {
    const svg = document.getElementById('ego-svg');
    const caption = document.getElementById('ego-caption');
    if (!svg || !manifest || !manifest.synapses) return;
    svg.innerHTML = '';

    const nodes = manifest.synapses.nodes || [];
    const edges = manifest.synapses.edges || [];
    if (!activeFile) return;

    const focusId = activeFile.label.toLowerCase();
    const focusNode = nodes.find((n) => n.id === focusId) || {
        id: focusId,
        label: activeFile.label,
        title: activeFile.title || activeFile.label,
        type: activeFile.type,
        tier: activeFile.tier,
        fileKey: activeFile.key,
        external: false,
    };

    const incomingMap = new Map();
    const outgoingMap = new Map();

    edges.forEach((e) => {
        if (e.to === focusId && e.from !== focusId) {
            const n = nodes.find((x) => x.id === e.from);
            if (n && !incomingMap.has(e.from)) incomingMap.set(e.from, { node: n, edge: e });
        } else if (e.from === focusId && e.to !== focusId) {
            const n = nodes.find((x) => x.id === e.to);
            if (n && !outgoingMap.has(e.to)) outgoingMap.set(e.to, { node: n, edge: e });
        }
    });

    // Deduplicate bidirectional neighbors so the same node is not shown on both sides
    const leftItems = [];
    const rightItems = [];
    const seenIds = new Set();

    // Put pure incoming + L2/L3 sources on left, pure outgoing + lower-tier targets on right;
    // split bidirectional neighbors evenly by tier hierarchy (higher tier -> left, same/lower -> right)
    const tierRank = { synthesis: 0, summary: 1, concept: 2, entity: 3, meta: 4 };
    const focusRank = tierRank[focusNode.type] ?? 2;

    incomingMap.forEach((entry, nid) => {
        const isBi = outgoingMap.has(nid);
        const nRank = tierRank[entry.node.type] ?? 2;
        if (isBi) {
            const biEntry = {
                node: entry.node,
                edge: { ...entry.edge, label: `双向互链 ↔ ${entry.node.title || entry.node.label}` },
                bidirectional: true,
            };
            if (nRank < focusRank) {
                leftItems.push(biEntry);
            } else {
                rightItems.push(biEntry);
            }
            seenIds.add(nid);
        } else {
            leftItems.push({ ...entry, bidirectional: false });
            seenIds.add(nid);
        }
    });

    outgoingMap.forEach((entry, nid) => {
        if (!seenIds.has(nid)) {
            rightItems.push({ ...entry, bidirectional: false });
            seenIds.add(nid);
        }
    });

    // If meta file (e.g. index/log) has no direct graph edges, show its linked batch nodes as outgoing
    if (leftItems.length === 0 && rightItems.length === 0 && Array.isArray(activeFile.links)) {
        activeFile.links.forEach((slug) => {
            const n = nodes.find((x) => x.id === slug);
            if (n && !seenIds.has(n.id)) {
                seenIds.add(n.id);
                rightItems.push({ node: n, edge: { from: focusId, to: n.id, label: `引用节点 [[${n.label}]]` }, bidirectional: false });
            }
        });
    }

    // Prioritize in-batch nodes over external anchors, cap for working memory clarity
    const sortPref = (a, b) => Number(Boolean(a.node.external)) - Number(Boolean(b.node.external));
    leftItems.sort(sortPref);
    rightItems.sort(sortPref);

    const maxIn = 4;
    const maxOut = 5;
    const hiddenCount = Math.max(0, leftItems.length - maxIn) + Math.max(0, rightItems.length - maxOut);
    const visIn = leftItems.slice(0, maxIn);
    const visOut = rightItems.slice(0, maxOut);
    const incoming = leftItems;
    const outgoing = rightItems;

    const W = 300;
    const H = 210;
    const cx = visIn.length === 0 ? 78 : visOut.length === 0 ? 222 : 150;
    const cy = H / 2;

    // Helper to place vertical stack without overlap
    const placeStack = (items, x) => {
        const n = items.length;
        if (!n) return [];
        const step = Math.min(36, (H - 36) / Math.max(n, 1));
        const startY = cy - ((n - 1) * step) / 2;
        return items.map((item, idx) => ({ ...item, x, y: startY + idx * step }));
    };

    const inPlaced = placeStack(visIn, 56);
    const outPlaced = placeStack(visOut, visIn.length === 0 ? 222 : 244);

    // Draw smooth Bezier edges
    const drawCurve = (x1, y1, x2, y2, edgeObj, color) => {
        const mx = (x1 + x2) / 2;
        const path = svgEl('path', {
            d: `M ${x1} ${y1} C ${mx} ${y1}, ${mx} ${y2}, ${x2} ${y2}`,
            fill: 'none',
            stroke: color,
            'stroke-width': '1.6',
            'stroke-opacity': '0.55',
            style: 'cursor:pointer;transition:stroke-opacity .15s, stroke-width .15s;',
        });
        path.addEventListener('mouseenter', () => {
            path.setAttribute('stroke-opacity', '1');
            path.setAttribute('stroke-width', '2.4');
            if (caption) caption.textContent = `突触：${edgeObj.label}`;
        });
        path.addEventListener('mouseleave', () => {
            path.setAttribute('stroke-opacity', '0.55');
            path.setAttribute('stroke-width', '1.6');
        });
        svg.appendChild(path);
    };

    inPlaced.forEach((it) => drawCurve(it.x + 42, it.y, cx - 44, cy, it.edge, getNodeColorVar(it.node)));
    outPlaced.forEach((it) => drawCurve(cx + 44, cy, it.x - 42, it.y, it.edge, getNodeColorVar(it.node)));

    // Draw pill helper
    const drawPill = (node, x, y, width, isFocus) => {
        const g = svgEl('g', { style: node.fileKey ? 'cursor:pointer;' : 'cursor:default;' });
        const rect = svgEl('rect', {
            x: x - width / 2,
            y: y - 12,
            width,
            height: 24,
            rx: 7,
            fill: getNodeBgVar(node),
            stroke: getNodeColorVar(node),
            'stroke-width': isFocus ? '2' : '1.2',
            'stroke-dasharray': node.external ? '3,2' : 'none',
        });
        const labelText = svgEl('text', {
            x,
            y: y + 4,
            'text-anchor': 'middle',
            'font-size': isFocus ? '10.5' : '9.5',
            'font-weight': isFocus ? '650' : '500',
            fill: 'var(--text-primary)',
            style: 'pointer-events:none;font-family:var(--font-sans);',
        });
        labelText.textContent = trunc(node.label, isFocus ? 14 : 13);

        g.appendChild(rect);
        g.appendChild(labelText);

        g.addEventListener('mouseenter', () => {
            if (caption) {
                const tag = node.external ? '既有知识锚点' : `${node.tier || ''} ${node.type}`;
                caption.textContent = `${node.title || node.label}（${tag}）`;
            }
        });
        if (node.fileKey && !isFocus) {
            g.addEventListener('click', () => selectFile(node.fileKey));
        }
        svg.appendChild(g);
    };

    inPlaced.forEach((it) => drawPill(it.node, it.x, it.y, 92, false));
    outPlaced.forEach((it) => drawPill(it.node, it.x, it.y, 98, false));
    drawPill(focusNode, cx, cy, 98, true);

    if (caption) {
        const totalNeighbors = incoming.length + outgoing.length;
        if (totalNeighbors === 0) {
            caption.textContent = '当前文件暂无直接突触连边（属于系统或独立节点）。';
        } else {
            caption.textContent = `入链 ${incoming.length} · 出链 ${outgoing.length}${hiddenCount > 0 ? `（折叠 ${hiddenCount} 个，按 G 看全图）` : ' · 点击邻接节点可直达'}`;
        }
    }
}

/**
 * 2) Full-Canvas Layered / Deterministic Force Synapse Map
 */
function computeLayeredPositions(nodes) {
    const columns = [
        { key: 'synthesis', label: 'L3 综合综述', x: 110, items: [] },
        { key: 'summary', label: 'L2 单源概述', x: 350, items: [] },
        { key: 'concept', label: 'L1 核心概念', x: 610, items: [] },
        { key: 'entity', label: 'L1 实体与工具', x: 870, items: [] },
        { key: 'external', label: '既有知识锚点', x: 1130, items: [] },
    ];

    nodes.forEach((n) => {
        if (n.external) {
            columns[4].items.push(n);
        } else {
            const col = columns.find((c) => c.key === n.type) || columns[2];
            col.items.push(n);
        }
    });

    const activeCols = columns.filter((c) => c.items.length > 0);
    const positions = {};
    const colGap = 250;
    const rowGap = 52;
    const colHeaders = [];

    activeCols.forEach((col, cIdx) => {
        const x = 130 + cIdx * colGap;
        colHeaders.push({ x, label: `${col.label} (${col.items.length})` });
        col.items.forEach((n, rIdx) => {
            positions[n.id] = { x, y: 74 + rIdx * rowGap };
        });
    });

    return { positions, colHeaders };
}

function computeForcePositions(nodes, edges) {
    const positions = {};
    const W = 1100;
    const H = 680;
    const cx = W / 2;
    const cy = H / 2;

    // Deterministic initial placement by tier rings
    const ringRadius = { synthesis: 60, summary: 120, concept: 240, entity: 320 };
    nodes.forEach((n, idx) => {
        const r = n.external ? 380 : (ringRadius[n.type] || 220);
        const angle = (idx * 2.399963) % (Math.PI * 2); // golden angle spread
        positions[n.id] = {
            x: cx + r * Math.cos(angle),
            y: cy + r * 0.72 * Math.sin(angle),
            vx: 0,
            vy: 0,
        };
    });

    // 70 synchronous relaxation steps (no dizzying infinite jitter!)
    const kRepel = 26000;
    const kSpring = 0.045;
    const idealLen = 190;

    for (let iter = 0; iter < 70; iter++) {
        const damp = 0.82 * (1 - iter / 95);
        for (let i = 0; i < nodes.length; i++) {
            const a = positions[nodes[i].id];
            for (let j = i + 1; j < nodes.length; j++) {
                const b = positions[nodes[j].id];
                let dx = a.x - b.x;
                let dy = a.y - b.y;
                let distSq = dx * dx + dy * dy + 1;
                let dist = Math.sqrt(distSq);
                let force = kRepel / distSq;
                // Extra pill collision box avoidance
                if (Math.abs(dx) < 165 && Math.abs(dy) < 40) {
                    force += 18;
                }
                const fx = (dx / dist) * force;
                const fy = (dy / dist) * force;
                a.vx += fx;
                a.vy += fy;
                b.vx -= fx;
                b.vy -= fy;
            }
        }

        edges.forEach((e) => {
            const a = positions[e.from];
            const b = positions[e.to];
            if (!a || !b) return;
            const dx = b.x - a.x;
            const dy = b.y - a.y;
            const dist = Math.sqrt(dx * dx + dy * dy) || 1;
            const diff = dist - idealLen;
            const fx = (dx / dist) * diff * kSpring;
            const fy = (dy / dist) * diff * kSpring;
            a.vx += fx;
            a.vy += fy;
            b.vx -= fx;
            b.vy -= fy;
        });

        nodes.forEach((n) => {
            const p = positions[n.id];
            // Gentle gravity toward center
            p.vx = (p.vx + (cx - p.x) * 0.008) * damp;
            p.vy = (p.vy + (cy - p.y) * 0.008) * damp;
            p.x += Math.max(-35, Math.min(35, p.vx));
            p.y += Math.max(-35, Math.min(35, p.vy));
        });
    }

    return { positions, colHeaders: [] };
}

function applyGraphTransform() {
    const vp = document.getElementById('full-graph-vp');
    if (vp) {
        vp.setAttribute('transform', `translate(${GRAPH_STATE.tx}, ${GRAPH_STATE.ty}) scale(${GRAPH_STATE.scale})`);
    }
}

function fitFullGraph(positions) {
    const svg = document.getElementById('full-svg');
    if (!svg) return;
    const pts = Object.values(positions);
    if (!pts.length) return;
    const rect = svg.getBoundingClientRect();
    const w = rect.width || 1100;
    const h = rect.height || 620;

    let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
    pts.forEach((p) => {
        if (p.x - 95 < minX) minX = p.x - 95;
        if (p.x + 95 > maxX) maxX = p.x + 95;
        if (p.y - 36 < minY) minY = p.y - 36;
        if (p.y + 36 > maxY) maxY = p.y + 36;
    });

    const bw = Math.max(maxX - minX, 200);
    const bh = Math.max(maxY - minY, 200);
    const pad = 48;
    const scale = Math.min(1.15, Math.max(0.35, Math.min((w - pad * 2) / bw, (h - pad * 2) / bh)));
    GRAPH_STATE.scale = scale;
    GRAPH_STATE.tx = (w - bw * scale) / 2 - minX * scale;
    GRAPH_STATE.ty = (h - bh * scale) / 2 - minY * scale;
    applyGraphTransform();
}

function renderFullTopology(shouldFit = true) {
    const svg = document.getElementById('full-svg');
    if (!svg || !manifest || !manifest.synapses) return;
    svg.innerHTML = '';

    const allNodes = manifest.synapses.nodes || [];
    const allEdges = manifest.synapses.edges || [];

    const q = GRAPH_STATE.search.trim().toLowerCase();
    const visibleNodes = allNodes.filter((n) => {
        if (n.external && !GRAPH_STATE.roles.has('external')) return false;
        if (!n.external && !GRAPH_STATE.roles.has(n.type)) return false;
        return true;
    });
    const visSet = new Set(visibleNodes.map((n) => n.id));
    const visibleEdges = allEdges.filter((e) => visSet.has(e.from) && visSet.has(e.to));

    const { positions, colHeaders } =
        GRAPH_STATE.layout === 'force'
            ? computeForcePositions(visibleNodes, visibleEdges)
            : computeLayeredPositions(visibleNodes);

    const vp = svgEl('g', { id: 'full-graph-vp' });
    svg.appendChild(vp);

    // Column headers in layered layout
    colHeaders.forEach((ch) => {
        const txt = svgEl('text', {
            x: ch.x,
            y: 30,
            'text-anchor': 'middle',
            'font-size': '12',
            'font-weight': '650',
            fill: 'var(--text-muted)',
            style: 'font-family:var(--font-sans);letter-spacing:0.04em;',
        });
        txt.textContent = ch.label;
        vp.appendChild(txt);
    });

    // Adjacency map for 1-hop hover spotlight
    const adj = new Map();
    visibleNodes.forEach((n) => adj.set(n.id, new Set([n.id])));
    visibleEdges.forEach((e) => {
        adj.get(e.from)?.add(e.to);
        adj.get(e.to)?.add(e.from);
    });

    const edgeEls = [];
    const nodeEls = new Map();

    // Render edges first
    visibleEdges.forEach((e) => {
        const p1 = positions[e.from];
        const p2 = positions[e.to];
        if (!p1 || !p2) return;
        const dx = p2.x - p1.x;
        const c1x = p1.x + dx * 0.45;
        const c2x = p2.x - dx * 0.45;
        const path = svgEl('path', {
            d: `M ${p1.x} ${p1.y} C ${c1x} ${p1.y}, ${c2x} ${p2.y}, ${p2.x} ${p2.y}`,
            fill: 'none',
            stroke: e.kind === 'anchor' ? 'var(--border-strong)' : 'var(--c-l2)',
            'stroke-width': e.kind === 'anchor' ? '1.2' : '1.6',
            'stroke-dasharray': e.kind === 'anchor' ? '4,3' : 'none',
            'stroke-opacity': '0.45',
            style: 'transition:stroke-opacity .15s, stroke-width .15s;',
        });
        vp.appendChild(path);
        edgeEls.push({ el: path, edge: e });
    });

    const applySpotlight = (focusId) => {
        if (!focusId) {
            nodeEls.forEach(({ g, node }) => {
                const matchSearch = !q || node.label.toLowerCase().includes(q) || (node.title || '').toLowerCase().includes(q);
                g.setAttribute('opacity', matchSearch ? '1' : '0.18');
            });
            edgeEls.forEach(({ el }) => {
                el.setAttribute('stroke-opacity', q ? '0.18' : '0.45');
                el.setAttribute('stroke-width', '1.5');
            });
            return;
        }
        const neighbors = adj.get(focusId) || new Set([focusId]);
        nodeEls.forEach(({ g }, nid) => {
            g.setAttribute('opacity', neighbors.has(nid) ? '1' : '0.12');
        });
        edgeEls.forEach(({ el, edge }) => {
            const hot = edge.from === focusId || edge.to === focusId;
            el.setAttribute('stroke-opacity', hot ? '0.95' : '0.06');
            el.setAttribute('stroke-width', hot ? '2.4' : '1.2');
        });
    };

    // Render rounded pill nodes
    visibleNodes.forEach((node) => {
        const p = positions[node.id];
        if (!p) return;
        const pillW = 168;
        const pillH = 34;
        const g = svgEl('g', {
            transform: `translate(${p.x}, ${p.y})`,
            style: 'cursor:pointer;transition:opacity .15s;',
        });

        const isActiveFile = node.fileKey && node.fileKey === currentFileKey;
        const rect = svgEl('rect', {
            x: -pillW / 2,
            y: -pillH / 2,
            width: pillW,
            height: pillH,
            rx: 8,
            fill: getNodeBgVar(node),
            stroke: getNodeColorVar(node),
            'stroke-width': isActiveFile ? '2.5' : '1.4',
            'stroke-dasharray': node.external ? '4,2' : 'none',
        });

        const badge = svgEl('circle', {
            cx: -pillW / 2 + 12,
            cy: 0,
            r: 4,
            fill: getNodeColorVar(node),
        });

        const txt = svgEl('text', {
            x: -pillW / 2 + 22,
            y: 4,
            'font-size': '11.5',
            'font-weight': isActiveFile ? '650' : '550',
            fill: 'var(--text-primary)',
            style: 'font-family:var(--font-sans);pointer-events:none;',
        });
        txt.textContent = trunc(node.label, 19);

        g.appendChild(rect);
        g.appendChild(badge);
        g.appendChild(txt);

        g.addEventListener('mouseenter', () => applySpotlight(node.id));
        g.addEventListener('mouseleave', () => applySpotlight(GRAPH_STATE.selectedNodeId));
        g.addEventListener('click', (ev) => {
            ev.stopPropagation();
            GRAPH_STATE.selectedNodeId = node.id;
            applySpotlight(node.id);
            showNodePeek(node, visibleEdges);
        });
        g.addEventListener('dblclick', (ev) => {
            ev.stopPropagation();
            if (node.fileKey) {
                switchWorkspaceMode('review');
                selectFile(node.fileKey);
            }
        });

        vp.appendChild(g);
        nodeEls.set(node.id, { g, node });
    });

    applySpotlight(null);
    if (shouldFit) fitFullGraph(positions);
    GRAPH_STATE.lastPositions = positions;
}

function showNodePeek(node, edges) {
    const peek = document.getElementById('node-peek');
    if (!peek) return;
    document.getElementById('peek-tier').textContent = node.external ? `${node.tier} · 既有` : `${node.tier} · ${node.op}`;
    document.getElementById('peek-title').textContent = node.title || node.label;

    const fileObj = node.fileKey ? manifest.files.find((f) => f.key === node.fileKey) : null;
    const idxObj = manifest.wikiIndex ? manifest.wikiIndex[node.id] : null;
    document.getElementById('peek-path').textContent = (fileObj && fileObj.path) || node.path || (idxObj && idxObj.path) || node.id;
    document.getElementById('peek-excerpt').textContent =
        (fileObj && fileObj.excerpt) || (idxObj && idxObj.excerpt) || '点击下方按钮进入深度审阅视图。';

    const relEdges = edges.filter((e) => e.from === node.id || e.to === node.id);
    const edgesEl = document.getElementById('peek-edges');
    edgesEl.innerHTML = relEdges.length
        ? relEdges.map((e) => `<div>• ${escapeHtml(e.label)}</div>`).join('')
        : '<div>暂无显式突触连边</div>';

    const openBtn = document.getElementById('peek-open-btn');
    if (node.fileKey) {
        openBtn.classList.remove('hidden');
        openBtn.onclick = () => {
            switchWorkspaceMode('review');
            selectFile(node.fileKey);
        };
    } else {
        openBtn.classList.add('hidden');
    }

    peek.classList.remove('hidden');
}

function initFullGraphInteractions() {
    const svg = document.getElementById('full-svg');
    if (!svg) return;

    svg.addEventListener('mousedown', (e) => {
        if (e.target !== svg) return;
        GRAPH_STATE.isPanning = true;
        GRAPH_STATE.panStartX = e.clientX - GRAPH_STATE.tx;
        GRAPH_STATE.panStartY = e.clientY - GRAPH_STATE.ty;
        GRAPH_STATE.selectedNodeId = null;
        document.getElementById('node-peek')?.classList.add('hidden');
    });

    window.addEventListener('mousemove', (e) => {
        if (!GRAPH_STATE.isPanning) return;
        GRAPH_STATE.tx = e.clientX - GRAPH_STATE.panStartX;
        GRAPH_STATE.ty = e.clientY - GRAPH_STATE.panStartY;
        applyGraphTransform();
    });

    window.addEventListener('mouseup', () => {
        GRAPH_STATE.isPanning = false;
    });

    svg.addEventListener(
        'wheel',
        (e) => {
            e.preventDefault();
            const factor = e.deltaY < 0 ? 1.12 : 0.89;
            const rect = svg.getBoundingClientRect();
            const mx = e.clientX - rect.left;
            const my = e.clientY - rect.top;
            const nextScale = Math.min(2.4, Math.max(0.28, GRAPH_STATE.scale * factor));
            const ratio = nextScale / GRAPH_STATE.scale;
            GRAPH_STATE.tx = mx - (mx - GRAPH_STATE.tx) * ratio;
            GRAPH_STATE.ty = my - (my - GRAPH_STATE.ty) * ratio;
            GRAPH_STATE.scale = nextScale;
            applyGraphTransform();
        },
        { passive: false }
    );

    document.getElementById('graph-zoom-in')?.addEventListener('click', () => {
        GRAPH_STATE.scale = Math.min(2.4, GRAPH_STATE.scale * 1.2);
        applyGraphTransform();
    });
    document.getElementById('graph-zoom-out')?.addEventListener('click', () => {
        GRAPH_STATE.scale = Math.max(0.28, GRAPH_STATE.scale * 0.82);
        applyGraphTransform();
    });
    document.getElementById('graph-zoom-fit')?.addEventListener('click', () => {
        if (GRAPH_STATE.lastPositions) fitFullGraph(GRAPH_STATE.lastPositions);
    });

    document.getElementById('graph-layout-layered')?.addEventListener('click', () => {
        GRAPH_STATE.layout = 'layered';
        document.getElementById('graph-layout-layered').classList.add('active');
        document.getElementById('graph-layout-force').classList.remove('active');
        renderFullTopology(true);
    });
    document.getElementById('graph-layout-force')?.addEventListener('click', () => {
        GRAPH_STATE.layout = 'force';
        document.getElementById('graph-layout-force').classList.add('active');
        document.getElementById('graph-layout-layered').classList.remove('active');
        renderFullTopology(true);
    });

    document.querySelectorAll('#graph-role-filters .role-chip').forEach((btn) => {
        btn.addEventListener('click', () => {
            const role = btn.dataset.role;
            if (GRAPH_STATE.roles.has(role)) {
                GRAPH_STATE.roles.delete(role);
                btn.classList.remove('active');
            } else {
                GRAPH_STATE.roles.add(role);
                btn.classList.add('active');
            }
            renderFullTopology(true);
        });
    });

    document.getElementById('graph-search')?.addEventListener('input', (e) => {
        GRAPH_STATE.search = e.target.value;
        renderFullTopology(false);
    });

    document.getElementById('peek-close')?.addEventListener('click', () => {
        GRAPH_STATE.selectedNodeId = null;
        document.getElementById('node-peek')?.classList.add('hidden');
        renderFullTopology(false);
    });
}
