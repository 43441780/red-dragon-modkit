/* /unit object-page editor — v2
   - dependency-aware add-module / add-reference pickers
   - typed field widgets (enums, dictionary hashes, references, booleans, floats)
   - live armoury-style unit overview computed by /api/assemble/info
*/
let STATE = null, CUR = null, CURUNIT = null, PATH = [];
let LOC = {}, LOC_META = {}, HASH_OPTS = {}, CATALOG = [], HASH_SORTED = null;
const $ = id => document.getElementById(id);
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
let toastTimer = null;

function toast(msg, err, extra) {
  const t = $('toast');
  t.innerHTML = esc(msg) + (extra ? `<span class="warn">${esc(extra)}</span>` : '');
  t.className = err ? 'err' : '';
  t.style.display = 'block';
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { t.style.display = 'none'; }, err ? 12000 : 7000);
}
async function api(p, opt) {
  const r = await fetch(p, opt || {});
  const j = await r.json().catch(() => ({error: 'bad json'}));
  if (!r.ok) throw new Error(j.error || ('HTTP ' + r.status));
  return j;
}
function parseText(t) {
  if (t == null || t === '') return null;
  try { return JSON.parse(t); } catch (e) { return null; }
}
/* Read $hash as a digit string without passing through JS Number (u64 > 2^53). */
function hashOfRaw(raw) {
  const m = String(raw == null ? '' : raw).match(/"\$hash"\s*:\s*(\d+)/);
  return m ? m[1] : '';
}
function hashListOfRaw(raw) {
  const out = [], re = /"\$hash"\s*:\s*(\d+)/g, s = String(raw == null ? '' : raw);
  let m; while ((m = re.exec(s))) out.push(m[1]);
  return out;
}
function numericType(t) {
  return ['Int8','UInt8','Int16','UInt16','Int32','UInt32','Int64','UInt64','Float32','Float64'].includes(t);
}
function prettyNum(v) {
  if (typeof v !== 'number' || !isFinite(v)) return v == null ? '' : String(v);
  if (Number.isInteger(v)) return String(v);
  return String(Number(v.toPrecision(7)));
}
function valText(v) {
  if (v == null) return '';
  if (typeof v === 'object') return JSON.stringify(v);
  return String(v);
}

async function boot() {
  try {
    const results = await Promise.all([
      api('/api/assemble/state'),
      api('/api/assemble/localisation').catch(() => ({entries: {}})),
      api('/api/assemble/catalog').catch(() => ({units: []}))
    ]);
    STATE = results[0];
    LOC = results[1].entries || {};
    LOC_META = results[1].meta || {};
    HASH_OPTS = results[1].hash_options || {};
    CATALOG = results[2].units || [];
    fillState();
    CURUNIT = STATE.units[0] ? STATE.units[0].id : null;
    const q = new URLSearchParams(location.search).get('ref');
    if (q) {
      if (q.startsWith('unit:')) {
        const uname = q.slice(5);
        CURUNIT = uname;
        if (!STATE.units.some(u => u.id === uname)) {
          toast('首次打开：正在从原版 NDF 导入 ' + uname + ' 到草稿…');
          const r = await api('/api/assemble/op', {
            method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({op: 'import_unit', name: uname})
          });
          STATE = await api('/api/assemble/state');
          toast('✓ ' + r.message);
        }
      }
      fillState();
      PATH = [{ref: q, label: q}];
      await openRef(q);
      return;
    }
    if (CURUNIT) await startUnit(CURUNIT); else toast('project 里没有单位', true);
  } catch (e) { toast('加载失败: ' + e.message, true); }
}

function fillState() {
  const sel = $('unitSel'); if (!sel) return;
  sel.innerHTML = STATE.units.map(u => `<option value="${esc(u.id)}">${esc(u.id)} · ${u.count} 模块</option>`).join('');
  if (CURUNIT) sel.value = CURUNIT;
}
async function startUnit(uid) { CURUNIT = uid; PATH = [{ref: 'unit:' + uid, label: uid}]; await openRef('unit:' + uid); }
async function unitChanged() { const v = $('unitSel').value; if (v) await startUnit(v); }

async function openRef(ref) {
  try { CUR = await api('/api/assemble/info?ref=' + encodeURIComponent(ref)); }
  catch (e) { toast('读取对象失败: ' + e.message, true); return; }
  if (PATH.length) PATH[PATH.length - 1].label = (CUR.kind === 'unit' ? CUR.id : (CUR.title + ' ' + CUR.name));
  try { history.replaceState(null, '', location.pathname + '?ref=' + encodeURIComponent(ref)); } catch (e) {}
  render();
}
async function navigate(ref) { PATH.push({ref, label: ref}); await openRef(ref); }
async function crumb(i) { PATH = PATH.slice(0, i + 1); await openRef(PATH[i].ref); }

function render() { renderCrumbs(); renderPage(); renderKB(); }
function renderCrumbs() {
  $('crumbs').innerHTML = PATH.map((p, i) =>
    `<button class="crumb${i === PATH.length - 1 ? ' cur' : ''}" onclick="crumb(${i})">${esc(p.label)}</button>`)
    .join('<span class="sep">›</span>');
}
function propType(name) { const p = (CUR.props || []).find(x => x.prop === name); return p ? p.type : ''; }

/* ------------------------------------------------------------------ typed field widgets */
function labelsOf(kind) { return (STATE.labels && STATE.labels[kind]) || {}; }

function enumOptions(kind, cur) {
  const labels = labelsOf(kind); let h = '<option value="">（未设置）</option>';
  for (const k of Object.keys(labels)) {
    h += `<option value="${esc(k)}" ${String(cur) === String(k) ? 'selected' : ''}>${esc(labels[k])}（${esc(k)}）</option>`;
  }
  if (cur !== '' && cur != null && !(String(cur) in labels)) {
    h += `<option value="${esc(cur)}" selected>未知值（${esc(cur)}）</option>`;
  }
  return h;
}
function countryOptions(cur) {
  const labels = labelsOf('country'); let h = '<option value="">（未设置）</option>';
  const keys = Object.keys(labels).sort((a, b) => labels[a].localeCompare(labels[b], 'zh-CN'));
  for (const k of keys) h += `<option value="${esc(k)}" ${String(cur) === k ? 'selected' : ''}>${esc(labels[k])}（${esc(k)}）</option>`;
  if (cur && !(cur in labels)) h += `<option value="${esc(cur)}" selected>未知国家（${esc(cur)}）</option>`;
  return h;
}

function hashSorted() {
  if (!HASH_SORTED) {
    HASH_SORTED = Object.keys(LOC).map(k => [k, LOC[k]]).sort((a, b) =>
      String(a[1]).localeCompare(String(b[1]), 'en', {sensitivity: 'base'}) || a[0].localeCompare(b[0]));
  }
  return HASH_SORTED;
}
function hashOptions(sel) {
  let h = '<option value="">（未设置）</option>', found = false;
  for (const [k, v] of hashSorted()) {
    if (k === sel) found = true;
    h += `<option value="${k}" ${k === sel ? 'selected' : ''}>${esc(v)} · ${k}</option>`;
  }
  if (sel && !found) h += `<option value="${esc(sel)}" selected>⚠ ${esc(LOC[sel] || '词库无此 hash')} · ${esc(sel)}</option>`;
  return h;
}
function moduleRefOptions(p, curId) {
  const allowed = p.allowed || []; let h = '<option value="">（未设置）</option>', found = false, n = 0;
  const rows = (STATE.module_list || []).filter(m => allowed.includes(m.cls));
  rows.sort((a, b) => (a.cls || '').localeCompare(b.cls || '') || (a.title || '').localeCompare(b.title || '') || a.id.localeCompare(b.id));
  for (const m of rows) {
    n++;
    if (m.id === curId) found = true;
    h += `<option value="${esc(m.id)}" ${m.id === curId ? 'selected' : ''}>[${esc(m.title)}] ${esc(m.id)} · ${esc(m.cls)}</option>`;
  }
  if (curId && !found) h += `<option value="${esc(curId)}" selected>（当前值）${esc(curId)}</option>`;
  return {html: h, count: n};
}
function unitRefOptions(curName, query) {
  let h = '<option value="">（未选择单位）</option>', found = false;
  const q = String(query || '').trim().toLowerCase();
  for (const u of CATALOG) {
    const dn = u.display_name || u.name || '';
    if (q) {
      const hay = (dn + ' ' + u.id + ' ' + u.country + ' ' + (u.year || '') + ' ' + (u.name_en || '')).toLowerCase();
      if (!hay.includes(q)) continue;
    }
    if (u.id === curName) found = true;
    h += `<option value="${esc(u.id)}" ${u.id === curName ? 'selected' : ''}>${esc(dn)} · ${esc(u.id)} · ${esc(u.country)}${u.year ? ' · ' + esc(u.year) : ''}</option>`;
  }
  if (curName && !found) h += `<option value="${esc(curName)}" selected>（当前值）${esc(curName)}</option>`;
  return h;
}
function filterUnitOptions(i) {
  const qEl = $('uSearch' + i), sel = $('pv' + i); if (!sel) return;
  const cur = sel.value;
  sel.innerHTML = unitRefOptions(cur, qEl ? qEl.value : '');
}
function curatedHashOptions(arr, cur) {
  let h = '<option value="">（未设置）</option>', found = false;
  for (const o of arr) {
    if (o.hash === cur) found = true;
    const label = o.text || ('（tc 无译名）' + o.hash);
    h += `<option value="${esc(o.hash)}" ${o.hash === cur ? 'selected' : ''}>${esc(label)} · ${esc(o.hash)}</option>`;
  }
  if (cur && !found) h += `<option value="${esc(cur)}" selected>（当前值）${esc(LOC[cur] || cur)} · ${esc(cur)}</option>`;
  return h;
}
function tokenListWidget(p, i, raw) {
  const arr = ((HASH_OPTS[CUR.cls] || {})[p.prop] || []);
  const curList = hashListOfRaw(raw), curSet = new Set(curList), known = new Set(arr.map(o => o.hash));
  let opts = '';
  for (const o of arr) {
    const lbl = (o.text || ('（tc 无译名）' + o.hash)) + (o.note ? ' · ' + o.note : '');
    opts += `<label class="tokchip"><input type="checkbox" value="${esc(o.hash)}" ${curSet.has(o.hash) ? 'checked' : ''} onchange="saveTokenList(${i})">${esc(lbl)}</label>`;
  }
  for (const hh of curList.filter(x => !known.has(x))) {
    opts += `<label class="tokchip"><input type="checkbox" value="${esc(hh)}" checked onchange="saveTokenList(${i})">${esc(LOC[hh] || ('未识别 ' + hh))}</label>`;
  }
  const selected = curList.map(hh => LOC[hh] || hh);
  return `<div class="pvwrap tokwrap"><details class="msdrop"><summary id="toksum${i}">${curList.length ? esc(selected.join('、')) : '（未选择标签）'}</summary>` +
    `<div class="tokmenu" id="tokmenu${i}">${opts}</div></details>` +
    `<span class="smallnote">原版 ${arr.length} 个特化可用性标签（tc 中文）· 多选，勾选/取消即保存</span></div>`;
}
function filtersWidget(p, i, raw) {
  let obj = null;
  try {
    /* u64 hashes must stay strings — quote them before JSON.parse. */
    const safe = String(raw == null ? '' : raw).replace(/"\$hash"\s*:\s*(\d+)/g, '"$hash":"$1"');
    obj = JSON.parse(safe);
  } catch (e) { obj = null; }
  if (!obj || !Array.isArray(obj.$map)) {
    return `<div class="pvwrap"><textarea id="pv${i}" spellcheck="false">${esc(raw == null ? '' : raw)}</textarea><button class="mini" onclick="saveRaw(${i})">保存原始 JSON</button></div>`;
  }
  const titles = {1: '1 · 军械库单位类型', 2: '2 · 年代分组', 3: '3 · 特化资格', 4: '4 · 移动 / 特征'};
  const notes = {1: '军械库 unit-type 标签（50 种）', 2: '↔ ProductionYear：原版 2163/2163 相等',
                 3: '↔ UnitTypeTokens：2086/2163 相等；77 个单位这里多 Naval',
                 4: '可重复的多值列表（Trait/Movement/Prototype/Sailing 等）'};
  let h = '<div class="filtersbox"><div class="filtersnote">四轴由原版 <code>Filters</code> MapList 解码为中文；2 轴 ↔ ProductionYear、3 轴 ↔ UnitTypeTokens，改 unit 字段时原版要求两处同步，否则会静默不一致。</div>';
  for (const pair of obj.$map) {
    const key = String(pair[0]), vals = Array.isArray(pair[1]) ? pair[1] : [];
    const counts = new Map();
    for (const v of vals) {
      const hh = v && v.$hash != null ? String(v.$hash) : '';
      if (hh) counts.set(hh, (counts.get(hh) || 0) + 1);
    }
    let chips = '';
    for (const [hh, c] of counts) {
      const text = LOC[hh] || ('（tc 无译名）' + hh);
      chips += `<span class="fchip">${esc(text)}${c > 1 ? `<span class="fdup">×${c}</span>` : ''}<span class="fh">${esc(hh)}</span></span>`;
    }
    h += `<div class="faxis"><span class="fkey" title="${esc(notes[key] || '')}">${esc(titles[key] || ('轴 ' + key))}</span><div class="fchips">${chips || '<span class="unset">（空）</span>'}</div></div>`;
  }
  h += `<details class="filterraw"><summary>高级：查看 / 编辑原始 Filters JSON</summary><div class="pvwrap"><textarea id="pv${i}" spellcheck="false">${esc(raw == null ? '' : raw)}</textarea><button class="mini" onclick="saveRaw(${i})">保存原始 JSON</button></div></details></div>`;
  return h;
}

function renderProp(p, i) {
  const ty = p.type || '';
  const raw = p.text;
  const val = parseText(raw);
  const missing = (raw == null || raw === 'null');
  const head = `<span class="pn">${esc(p.prop)}</span><span class="pt">${esc(ty)}</span>`;
  const meaning = `<span class="pm">${esc(p.meaning || '')}</span>`;
  let widget = '', compact = true;
  const saveBtn = fn => `<button class="mini" onclick="${fn}(${i})">保存</button>`;

  if (p.prop === 'Factory' && STATE.labels && STATE.labels.factory) {
    widget = `<select id="pv${i}" class="inp sm" onchange="saveSimple(${i})">${enumOptions('factory', missing ? '' : String(val))}</select>`;
  } else if (p.prop === 'UnitMovingType' && STATE.labels && STATE.labels.moving) {
    widget = `<select id="pv${i}" class="inp sm" onchange="saveSimple(${i})">${enumOptions('moving', missing ? '' : String(val))}</select>`;
  } else if (p.prop === 'MotherCountry' && STATE.labels && STATE.labels.country) {
    const cur = val && val.$str != null ? val.$str : '';
    widget = `<select id="pv${i}" class="inp mid" onchange="saveSimple(${i})">${countryOptions(cur)}</select>`;
  } else if (ty === 'Bool') {
    const cur = val === true ? 'true' : val === false ? 'false' : '';
    widget = `<select id="pv${i}" class="inp sm" onchange="saveSimple(${i})">
      <option value="">（未设置）</option><option value="true" ${cur === 'true' ? 'selected' : ''}>是</option>
      <option value="false" ${cur === 'false' ? 'selected' : ''}>否</option></select>`;
  } else if (ty === 'LocalisationHash') {
    compact = false;
    const h = hashOfRaw(raw);
    const readonlyName = (p.prop === 'NameInMenuToken' || p.prop === 'CompanyName');
    if (readonlyName) {
      const shown = h ? (LOC[h] || '（中文词库无此 hash）') : '未设置';
      widget = `<div class="pvwrap"><span class="hashpreview readonlyvalue" id="hp${i}">${esc(shown)}</span><span class="smallnote">游戏内显示名（只读；按中文词库 tc 显示，不提供修改/新建）</span></div>`;
    } else {
      const arr = ((HASH_OPTS[CUR.cls] || {})[p.prop] || []);
      if (arr.length) {
        widget = `<div class="pvwrap"><select id="pv${i}" class="inp auto" onchange="hashPreview(${i})">${curatedHashOptions(arr, h)}</select>` +
          `<span class="hashpreview" id="hp${i}">${esc(h ? (LOC[h] || '（中文词库无此 hash）') : '未设置')}</span><button class="mini" onclick="saveHash(${i})">保存</button></div>` +
          `<div class="smallnote">只列出原版该字段出现过的 ${arr.length} 个中文值（tc 词库），不再显示全词库 hash；选“（未设置）”保存可清除字段。</div>`;
      } else {
        const shown = h ? (LOC[h] || '（中文词库无此 hash）') : '未设置';
        widget = `<div class="pvwrap"><span class="hashpreview">${esc(shown)}</span><span class="smallnote">该字段无可用语义选项表，暂只读显示（不显示全词库选项）。</span></div>`;
      }
    }
  } else if (p.prop === 'UnitTypeTokens') {
    compact = false;
    widget = tokenListWidget(p, i, raw);
  } else if (p.prop === 'Filters' && CUR.cls === 'TTypeUnitModuleDescriptor') {
    compact = false;
    widget = filtersWidget(p, i, raw);
  } else if (ty.includes('ObjectReference')) {
    compact = false;
    const allowed = p.allowed || [];
    if (allowed.includes('TUniteAuSolDescriptor')) {
      const cur = val && val.$unit ? ((STATE.external || {})[val.$unit] || {}).name || '' : '';
      widget = `<div class="pvwrap"><input id="uSearch${i}" class="inp mid" placeholder="搜索单位名 / id / 国家…" oninput="filterUnitOptions(${i})"><select id="pv${i}" class="inp auto">${unitRefOptions(cur)}</select>${saveBtn('saveUnitRef')}</div>
        <div class="smallnote">从单位表选择（2,204 个 TUniteAuSolDescriptor + 当前项目单位；输入关键词可过滤）。已清理 <code>#command</code> / <code>#reco1-3</code> 显示标记。保存为外部单位引用，不会克隆对方。</div>`;
    } else if (allowed.length) {
      const curId = val && val.$ref ? val.$ref : '';
      const o = moduleRefOptions(p, curId);
      if (o.count) widget = `<div class="pvwrap"><select id="pv${i}" class="inp auto">${o.html}</select>${saveBtn('saveRef')}</div>`;
      else widget = `<div class="pvwrap"><span class="unset">项目中无可选模块（允许类型：${esc(allowed.join(' / '))}）</span></div>`;
      widget += `<div class="smallnote">允许的目标类型（原版数据实测）：${esc(allowed.join(' / '))}</div>`;
    } else {
      widget = `<div class="pvwrap"><span class="unset">原版数据里这个属性没有对象引用记录，不能用模块选择器替换${missing ? '（当前未设置）' : ''}</span></div>`;
    }
  } else if (ty === 'TableString' || ty === 'TableStringFile' || ty === 'WideString') {
    let s = '';
    if (val) { if (val.$str != null) s = val.$str; else if (val.$widestr != null) s = val.$widestr; }
    widget = `<input id="pv${i}" class="inp ${String(s).length > 60 ? 'grow' : 'mid'}" value="${esc(s)}" placeholder="（未设置）">${saveBtn('saveSimple')}`;
  } else if (ty === 'TransTableReference') {
    const s = val && val.$tran != null ? val.$tran : '';
    widget = `<input id="pv${i}" class="inp ${String(s).length > 40 ? 'grow' : 'mid'}" value="${esc(s)}" placeholder="（未设置）">${saveBtn('saveSimple')}`;
  } else if (numericType(ty)) {
    const shown = missing ? '' : (typeof val === 'number' ? prettyNum(val) : String(val == null ? '' : val));
    widget = `<input id="pv${i}" class="inp num" value="${esc(shown)}" placeholder="（未设置）" title="原值 ${esc(raw == null ? '' : raw)}">${saveBtn('saveSimple')}`;
  } else {
    compact = false;
    widget = `<div class="pvwrap"><textarea id="pv${i}" spellcheck="false" placeholder="（未设置）">${esc(raw == null ? '' : raw)}</textarea>
      <button class="mini" onclick="saveRaw(${i})">保存</button></div>`;
  }
  const nameAttr = esc(p.prop.toLowerCase());
  if (compact) {
    return `<div class="prop compact" data-name="${nameAttr}"><div class="pcmain">${head}${meaning}</div><div class="pcwrap">${widget}</div></div>`;
  }
  return `<div class="prop long" data-name="${nameAttr}"><div class="ph">${head}${meaning}</div>${widget}</div>`;
}

/* ------------------------------------------------------------------ live unit overview */
function renderSummary(s) {
  let h = `<div class="ovhead"><h3>单位概览</h3><span class="livepill">实时</span><span class="dimtxt">来自当前草稿；保存后会重新计算</span></div>`;
  h += '<div class="ovtop"><div class="ovname">';
  h += `<div class="ovbig">${esc(s.name || '（未命名）')}</div>`;
  h += `<div class="ovsub">${esc(s.country_label || '—')}${s.country ? `（${esc(s.country)}）` : ''} · ${esc(s.factory_label || '—')} · ${esc(s.moving_label || '—')} · ${s.year != null ? esc(s.year) : '—'} 年</div>`;
  h += '<div class="ovbadges">';
  if (s.role) h += `<span class="pill"><b>${esc(s.role)}</b></span>`;
  if (s.price != null) h += `<span class="pill">部署点 <b>${esc(s.price)}</b></span>`;
  if (s.stars != null) h += `<span class="pill">星 <b>${esc(s.stars)}</b></span>`;
  if (s.max_packs != null) h += `<span class="pill">最大份数 <b>${esc(s.max_packs)}</b></span>`;
  if (s.hp != null) h += `<span class="pill">耐久 <b>${esc(s.hp)}</b></span>`;
  if (s.prototype === true) h += '<span class="pill">原型单位</span>';
  if (s.prototype === false) h += '<span class="pill">非原型</span>';
  h += '</div></div>';

  if (s.armor) {
    h += '<div class="armor"><div class="armorhead">装甲 <span class="dimtxt">BaseBlindage（四向）</span></div><div class="armorcellset">';
    for (const pair of [['front', '正面'], ['sides', '侧面'], ['rear', '后面'], ['top', '顶面']]) {
      const v = s.armor[pair[0]];
      h += `<div class="armorcell"><span>${pair[1]}</span><b>${v == null ? '—' : esc(v)}</b></div>`;
    }
    h += '</div></div>';
  }
  h += '</div>';

  const cons = s.consistency || [];
  if (cons.length) {
    h += '<div class="consrow"><span class="constitle">副本一致性</span>';
    for (const c of cons) {
      h += `<span class="consitem ${c.ok ? 'ok' : 'warn'}" title="${esc(c.detail || '')}">${c.ok ? '✓' : '⚠'} ${esc(c.label)}</span>`;
    }
    h += '<span class="dimtxt">单位字段 ↔ TypeUnit 主件副本；不同步时页面只提醒，不自动改写另一边</span></div>';
  }

  h += '<div class="statgrid">';
  if (s.speed && s.speed.kmh != null) h += `<div class="statbox"><span>越野 / 基础速度</span><b>${esc(s.speed.kmh)} km/h</b></div>`;
  if (s.speed && s.speed.road_kmh != null) h += `<div class="statbox"><span>公路速度</span><b>${esc(s.speed.road_kmh)} km/h</b></div>`;
  if (s.speed && s.speed.road_bonus_pct != null) h += `<div class="statbox"><span>公路加成</span><b>+${esc(s.speed.road_bonus_pct)}%</b></div>`;
  if (s.fuel) {
    h += `<div class="statbox"><span>燃料容量</span><b>${esc(s.fuel.capacity)} L</b></div>`;
    h += `<div class="statbox"><span>燃料持续时间</span><b>${esc(s.fuel.duration_s)} s</b></div>`;
  }
  h += '</div>';

  const ws = s.weapons || [];
  if (!ws.length) {
    h += '<div class="smallnote">未找到武器链（WeaponManager 或其弹药引用）。</div>';
  } else {
    h += `<div class="wtablewrap"><table class="weapontable"><thead><tr>
      <th>炮塔</th><th>武器</th><th>口径</th><th>类型</th><th>弹种 / 机制</th><th class="n">穿甲</th><th class="n">伤害</th>
      <th class="n">射程</th><th class="n">装填</th><th class="n">每轮</th><th class="n">备弹池</th></tr></thead><tbody>`;
    const ammoLabel = {HEAT: 'HEAT 破甲弹', KE: 'KE 动能穿甲弹', HE: 'HE 高爆弹', HMG: '重机枪', SMALL: '小口径', SUPPRESS: '仅压制', OTHER: '其他'};
    for (const w of ws) {
      const name = esc(w.name || '—');
      const nameHtml = w.ammo_ref ? `<button class="linklike" onclick="navigate('${esc(w.ammo_ref)}')">${name}</button>` : name;
      const ac = ammoLabel[w.ammo_class] || w.ammo_class || '—';
      const mech = (w.arme != null ? `Arme ${w.arme} · ` : '') + ac;
      const poolTxt = w.salvo_stock == null ? '—' : `${esc(w.salvo_stock)}<span class="pooltag">池${esc(w.salvo_index)}</span>`;
      h += `<tr><td>${esc(w.turret)}</td><td>${nameHtml}</td><td>${esc(w.caliber || '—')}</td><td class="typename">${esc(w.type || '—')}</td>
        <td class="typename" title="${esc(w.ap_rule || '')}">${esc(mech)}</td>
        <td class="n" title="${esc(w.ap_rule || '')}">${w.penetration == null ? '—' : esc(w.penetration)}</td>
        <td class="n">${w.damage == null ? '—' : esc(w.damage)}</td>
        <td class="n">${w.range_m == null ? '—' : esc(w.range_m) + ' m'}</td>
        <td class="n">${w.reload_s == null ? '—' : esc(w.reload_s) + ' s'}</td>
        <td class="n">${w.burst == null ? '—' : esc(w.burst)}</td>
        <td class="n">${poolTxt}</td></tr>`;
    }
    h += '</tbody></table></div>';
    h += '<div class="smallnote">穿甲列 = 基础显示 AP：<b>KE = (Arme−4)×PhysicalDamages</b>；<b>HEAT = (Arme−34)×PhysicalDamages</b>。HE / 重机枪 / 小口径没有 AP 行，显示 —（不要把 HE 的 3 点伤害或重机枪的 0.75 当穿甲）。<code>Puissance</code>（250/260/16）是开火暴露/噪音，不是穿甲。</div>';
    const shared = (s.salvo_pools || []).filter(p => (p.weapons || []).length > 1);
    for (const p of shared) {
      const parts = (p.weapons || []).map(w => `${w.name || '?'} ${w.caliber || ''}（${ammoLabel[w.ammo_class] || w.ammo_class || ''}）`).join(' / ');
      h += `<div class="salvo-note"><b>共用备弹池 #${esc(p.index)} · ${p.stock == null ? '?' : esc(p.stock)} 发</b>：${esc(parts)} 共用 <code>Salves[${esc(p.index)}]</code>。同一炮塔的多个弹种在游戏里二选一开火（不能同时），任一种消耗都扣同一个备弹池——合计 ${esc(p.stock)} 发，不是每行各 ${esc(p.stock)} 发。</div>`;
    }
  }
  return h;
}

/* ------------------------------------------------------------------ module list */
function unitAddOptionsHtml(opts) {
  const groups = new Map();
  for (const o of opts) {
    if (!groups.has(o.controller)) groups.set(o.controller, []);
    groups.get(o.controller).push(o);
  }
  let h = '';
  for (const ctrl of [...groups.keys()].sort()) {
    h += `<optgroup label="${esc(ctrl)}">`;
    for (const o of groups.get(ctrl)) {
      h += `<option value="${esc(o.id)}">${esc(o.title)} · ${esc(o.id)}${o.replaces ? ' · 已有 controller → 替换默认' : ''}</option>`;
    }
    h += '</optgroup>';
  }
  return h;
}
function renderUnitModules(c) {
  const links = c.links || [];
  let h = `<section><h3>模块调用<span class="count">${links.length}</span></h3><div class="modgrid">`;
  links.forEach((l, i) => {
    if (l.module_id && !String(l.module_id).startsWith('missing')) {
      h += `<div class="modcard"><button class="modmain" onclick="navigate('${esc(l.module_id)}')">` +
        `<span class="mtitle">${esc(l.title || '模块')}</span><span class="mctrl">${esc(l.controller || '?')}</span>` +
        `<span class="mid">${esc(l.module_id)}</span></button>` +
        `<button class="mdelete" title="从模块表移除这个 controller 表项" onclick="removeUnitLink(${i})">×</button></div>`;
    } else {
      h += `<div class="modcard unset" title="原版选择器只有 Selection 条件，没有 Default —— 这是可选槽位，不是错误 / 不是 Onset"><div class="modmain">` +
        `<span class="mtitle">未设置（原版无默认模块）</span><span class="mctrl">${esc(l.controller || '?')}</span>` +
        `<span class="mid">仅由 Selection 条件选择；Unset 不是错误</span></div></div>`;
    }
  });
  h += '</div>';
  const opts = c.add_options || [];
  h += `<details class="addbox" open><summary>＋ 添加模块（按依赖表筛选：${opts.length} 个合法模板）</summary>`;
  if (opts.length) {
    h += `<div class="addform"><select id="umTemplate">${unitAddOptionsHtml(opts)}</select>` +
      `<input id="umNewId" placeholder="新模块 id（留空自动）"><button class="primary" onclick="addUnitModule()">克隆模板并挂载</button></div>`;
  } else {
    h += `<div class="smallnote">本项目里没有原版 ${esc(c.cls)} 能直接调用的 module 模板。</div>`;
  }
  h += `<div class="smallnote">只列出原版单位 <code>Modules</code> 直接引用的模块类型。装甲、弹药、炮塔等子表不在此列表，只能在对应父模块里按类型接入。选到已有 controller 时会替换该槽的默认模块（保留 Selection）；不会以重复 controller 追加。</div></details></section>`;
  return h;
}

function renderChildren(c) {
  const kids = c.children || [];
  let h = `<section><h3>子模块 / 引用<span class="count">${kids.length}</span></h3>`;
  if (!kids.length) h += '<div class="smallnote">这个对象没有指向其它模块的引用（纯参数对象）。</div>';
  kids.forEach((ch, i) => {
    h += `<div class="childrow"><div class="lab" title="${esc(ch.label)}">${esc(ch.label)}</div>` +
      `<button class="chip" onclick="navigate('${esc(ch.target)}')"><span class="ct">${esc(ch.title)}</span><span class="ci">${esc(ch.target)}</span></button>`;
    const ty = propType(ch.prop);
    const canDel = (ch.list_index != null) || ty.includes('ObjectReference');
    if (canDel) h += `<button class="mini danger" onclick="removeChildRef(${i})">移除</button>`;
    h += '</div>';
  });
  const canRef = c.refprops || [];
  if (canRef.length) {
    h += `<div class="addform"><b style="font-size:12px">＋ 依类型接入子模块</b>` +
      `<select id="refProp" onchange="updateRefCandidates()">${canRef.map(p =>
        `<option value="${esc(p.prop)}">${esc(p.prop)} · ${esc(p.type)} · 可接 ${esc((p.allowed || []).join(' / '))}${p.count != null ? ' · 现有 ' + p.count + ' 项' : ''}</option>`).join('')}</select>` +
      `<select id="refTarget"></select><button class="primary" onclick="addRef()">接入</button></div>`;
    h += '<div class="smallnote">只列出原版数据里该属性真实引用过的目标类，后端会再次校验类型。List 追加；ObjectReference 替换。</div>';
  } else {
    h += '<div class="smallnote">这个对象没有可按类型接入的引用属性（纯参数对象）。</div>';
  }
  h += '</section>';
  return h;
}

function updateRefCandidates() {
  const sel = $('refProp'), tgt = $('refTarget'); if (!sel || !tgt) return;
  const p = (CUR.refprops || []).find(x => x.prop === sel.value); tgt.innerHTML = '';
  if (!p) return;
  const allowed = p.allowed || [];
  if (allowed.includes('TUniteAuSolDescriptor')) {
    tgt.innerHTML = unitRefOptions('');
  } else {
    let h = '', n = 0;
    for (const m of (STATE.module_list || [])) {
      if (allowed.includes(m.cls)) { h += `<option value="${esc(m.id)}">[${esc(m.title)}] ${esc(m.id)} · ${esc(m.cls)}</option>`; n++; }
    }
    tgt.innerHTML = n ? h : '<option value="">（项目里没有允许类型的模块）</option>';
  }
}

function renderPage() {
  const c = CUR; if (!c) { $('page').innerHTML = '<div id="loading">选择单位</div>'; return; }
  let h = `<div class="objhead"><div><div><span class="kind">${c.kind === 'unit' ? '单位' : '模块'}</span></div>` +
    `<h2>${esc(c.title)}</h2><div class="oid">${esc(c.cls)} · ${esc(c.id)}</div></div></div>`;
  if (c.kind === 'unit') {
    h += `<div class="objacts"><input id="cuName" placeholder="新单位 id，如 Unit_MyTank" value="${esc(c.id)}_copy"><button onclick="cloneUnit()">克隆此单位</button>` +
      `<button class="primary" onclick="exportGame(false)">导出游戏补丁</button><button onclick="exportGame(true)">导出并安装到游戏…</button>` +
      `<button onclick="restoreGame()" title="用原版备份还原 NDF_Win.dat（先自动保存当前文件）">还原游戏原版…</button>` +
      `<span id="patchResult" class="dimtxt"></span></div>`;
    h += `<section class="overview" id="overview">${renderSummary(c.summary || {})}</section>`;
    const vis = (c.props || []).filter(p => p.prop !== 'Modules');
    h += `<section><h3>直属属性<span class="count">${vis.length}</span><input class="propfilter" id="propFilter" placeholder="筛选属性名…" oninput="filterProps()"></h3><div class="props" id="propList">`;
    h += vis.map(p => renderProp(p, c.props.indexOf(p))).join('');
    h += '</div></section>';
    h += renderUnitModules(c);
  } else {
    /* Reference-shaped props are already listed in the "子模块 / 引用" section
       below (and can be added/removed there), so don't repeat their raw JSON
       here. The user specifically asked for Modules not to be duplicated; the
       same rule applies to every refprop on a module page. */
    const refNames = new Set((c.refprops || []).map(p => p.prop));
    const hiddenRefs = (c.props || []).filter(p => refNames.has(p.prop));
    const visProps = (c.props || []).filter(p => !refNames.has(p.prop));
    h += `<section><h3>直属属性<span class="count">${visProps.length}</span>${hiddenRefs.length ? ` <span class="dimtxt">· ${hiddenRefs.length} 个引用属性见下方“子模块 / 引用”</span>` : ''}<input class="propfilter" id="propFilter" placeholder="筛选属性名…" oninput="filterProps()"></h3><div class="props" id="propList">`;
    h += visProps.map(p => renderProp(p, c.props.indexOf(p))).join('');
    h += '</div></section>';
    h += renderChildren(c);
  }
  $('page').innerHTML = h;
  autoTextarea();
  if (c.kind === 'module') updateRefCandidates();
}

function filterProps() {
  const q = ($('propFilter').value || '').toLowerCase();
  document.querySelectorAll('#propList .prop').forEach(el => { el.style.display = el.dataset.name.includes(q) ? '' : 'none'; });
}
function autoTextarea() {
  document.querySelectorAll('#propList textarea').forEach(t => {
    t.style.height = 'auto';
    t.style.height = Math.min(Math.max(t.scrollHeight + 2, 24), 300) + 'px';
  });
}

function renderKB() {
  const kb = CUR.kb || {}; let h = '';
  h += `<div class="kbhead"><span>模块说明</span>${kb.source === 'deep' ? '<span class="badge">深度知识库</span>' : '<span class="badge stub">深度分析待做</span>'}</div>`;
  h += `<h3>${esc(kb.title_zh || CUR.title)}</h3>`;
  if (kb.summary) h += `<div class="summary">${esc(kb.summary)}</div>`;
  if (kb.source === 'deep') {
    if (kb.what_it_does) h += `<h4>做什么</h4><div class="kbtext">${esc(kb.what_it_does)}</div>`;
    if (kb.how_to_use) h += `<h4>怎么用 / 怎么改</h4><div class="kbtext">${esc(kb.how_to_use)}</div>`;
    if (kb.pitfalls && kb.pitfalls.length) h += `<h4>坑 / 注意</h4><ul>${kb.pitfalls.map(x => `<li>${esc(x)}</li>`).join('')}</ul>`;
    if (kb.key_fields && kb.key_fields.length) h += `<details open><summary>字段说明（${kb.key_fields.length}）</summary>${kb.key_fields.map(f => `<div class="kfrow"><b>${esc(f.name)}</b> <i>${esc(f.type || '')}</i> — ${esc(f.meaning || '')}${f.edit_tip ? `<br><span style="color:#c98a4b">改：${esc(f.edit_tip)}</span>` : ''}</div>`).join('')}</details>`;
    if (kb.confidence) h += `<h4>置信度</h4><div class="kbtext">${esc(kb.confidence)}</div>`;
    if (kb.sources && kb.sources.length) h += `<details><summary>来源（${kb.sources.length}）</summary>${kb.sources.map(s => `<div class="src">• ${esc(s)}</div>`).join('')}</details>`;
    if (kb.open_questions && kb.open_questions.length) h += `<h4 style="color:#c98a4b">未决 / 待验证</h4><ul>${kb.open_questions.map(x => `<li>${esc(x)}</li>`).join('')}</ul>`;
  } else {
    h += `<div class="kbtext" style="color:#c98a4b">${esc(kb.what_it_does || '深度分析档案尚未生成。')}</div>`;
    if (kb.key_fields && kb.key_fields.length) h += `<details><summary>表目录里的字段含义（${kb.key_fields.length}）</summary>${kb.key_fields.map(f => `<div class="kfrow"><b>${esc(f.name)}</b> <i>${esc(f.type || '')}</i> — ${esc(f.meaning || '')}</div>`).join('')}</details>`;
    if (kb.error) h += `<div class="kbtext" style="color:var(--err)">${esc(kb.error)}</div>`;
  }
  $('kb').innerHTML = h;
}

async function refresh() {
  STATE = await api('/api/assemble/state'); fillState();
  if (CUR) await openRef(CUR.ref);
}
async function doOp(body) {
  try {
    const r = await api('/api/assemble/op', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body)});
    let msg = '✓ ' + r.message, extra = '';
    if (r.check) {
      extra = `校验 ${r.check.error_count} errors / ${r.check.warning_count} warnings`;
      if (r.check.error_count) { msg = '⚠ ' + r.message; extra += ' || ' + r.check.errors[0]; }
      else if (r.check.warning_count && body.op !== 'check') extra += ' || ' + r.check.warnings[0];
    }
    toast(msg, r.check && r.check.error_count > 0, extra);
    await refresh();
  } catch (e) { toast('✗ ' + e.message, true); }
}

function saveSimple(i) {
  const p = CUR.props[i], el = $('pv' + i); if (!el) return;
  const ty = p.type || ''; const v = el.value;
  /* Selecting "未设置" in a dropdown, or clearing a numeric/tran input, removes the property. */
  if ((v === '' && el.tagName === 'SELECT') ||
      (String(v).trim() === '' && (numericType(ty) || ty === 'TransTableReference'))) {
    doOp({op: 'remove_prop', target: CUR.ref, prop: p.prop});
    return;
  }
  let text;
  if (ty === 'TableString' || ty === 'TableStringFile') text = JSON.stringify({$str: v});
  else if (ty === 'WideString') text = JSON.stringify({$widestr: v});
  else if (ty === 'TransTableReference') text = 'tran:' + v;
  else if (ty === 'Bool') {
    if (v !== 'true' && v !== 'false') return toast('请选择 是 / 否', true);
    text = v;
  } else if (numericType(ty)) {
    if (String(v).trim() === '') return toast('请填写数字', true);
    if (!isFinite(Number(v))) return toast('不是有效数字', true);
    text = String(Number(v));
  } else text = v;
  doOp({op: 'set_prop', target: CUR.ref, prop: p.prop, value: text});
}
function saveRaw(i) {
  const p = CUR.props[i], el = $('pv' + i); if (!el) return;
  doOp({op: 'set_prop', target: CUR.ref, prop: p.prop, value: el.value});
}
function hashPreview(i) {
  const el = $('pv' + i), sp = $('hp' + i); if (!el) return;
  const h = el.value;
  if (sp) sp.textContent = h ? (LOC[h] || '（词库无此 hash）') : '未设置';
}
async function newHashEntry(i) {
  const text = prompt('输入新词条的显示文字。\n将按 rd_mod 的 token(name)=sha256(name) 前 8 字节 & 2^60-1 生成新 LocalisationHash。\n注意：只写入编辑器预览词库，不会修改游戏 .dic。', '');
  if (!text || !text.trim()) return;
  try {
    const r = await api('/api/assemble/op', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({op: 'add_localisation', text: text.trim()})});
    LOC[r.hash] = r.text; HASH_SORTED = null;
    const el = $('pv' + i);
    if (el) { el.innerHTML = hashOptions(r.hash); hashPreview(i); }
    toast('已新建本地预览词条：' + r.text + ' · hash ' + r.hash + '（点“保存”应用到字段）', false, '仅编辑器预览；尚未写入游戏 .dic');
  } catch (e) { toast('✗ ' + e.message, true); }
}
function saveHash(i) {
  const el = $('pv' + i); if (!el) return;
  const h = el.value;
  if (!h) return doOp({op: 'remove_prop', target: CUR.ref, prop: CUR.props[i].prop});
  doOp({op: 'set_prop', target: CUR.ref, prop: CUR.props[i].prop, value: 'hash:' + h});
}
function saveTokenList(i) {
  const p = CUR.props[i], box = $('tokmenu' + i); if (!box) return;
  const checkedSet = new Set([...box.querySelectorAll('input[type=checkbox]:checked')].map(cb => cb.value));
  const orig = hashListOfRaw(p.text);
  const knownOrder = ((HASH_OPTS[CUR.cls] || {})[p.prop] || []).map(o => o.hash);
  const ordered = orig.filter(h => checkedSet.has(h));
  for (const h of knownOrder) if (checkedSet.has(h) && !ordered.includes(h)) ordered.push(h);
  for (const h of checkedSet) if (!ordered.includes(h)) ordered.push(h);
  const value = '[' + ordered.map(h => '{"$hash":' + h + '}').join(',') + ']';
  doOp({op: 'set_prop', target: CUR.ref, prop: p.prop, value});
}
function saveRef(i) {
  const el = $('pv' + i); if (!el) return;
  const v = el.value;
  if (!v) return doOp({op: 'remove_ref', target: CUR.ref, prop: CUR.props[i].prop});
  doOp({op: 'add_ref', target: CUR.ref, prop: CUR.props[i].prop, module_id: v, mode: 'set'});
}
function saveUnitRef(i) {
  const el = $('pv' + i); if (!el) return;
  const v = el.value;
  if (!v) return doOp({op: 'remove_ref', target: CUR.ref, prop: CUR.props[i].prop});
  doOp({op: 'set_unit_ref', target: CUR.ref, prop: CUR.props[i].prop, unit_name: v});
}

function cloneUnit() {
  const name = $('cuName').value.trim(); if (!name) return toast('填新单位 id', true);
  doOp({op: 'clone_unit', src: CUR.id, name});
}
function removeUnitLink(index) {
  const l = CUR.links[index];
  if (!confirm('从模块表删除这一项？\n' + l.controller + ' → ' + l.module_id + '\n（只删表项，模块对象本体仍在 project）')) return;
  doOp({op: 'remove_unit_module', unit: CUR.id, index});
}
function removeChildRef(i) {
  const ch = CUR.children[i];
  if (!confirm('移除这个引用？\n' + ch.prop + ' → ' + ch.target)) return;
  const body = {op: 'remove_ref', target: CUR.ref, prop: ch.prop, module_id: ch.target};
  if (ch.list_index != null) body.index = ch.list_index;
  doOp(body);
}
function addRef() {
  const sel = $('refProp'), tgt = $('refTarget'); if (!sel || !tgt) return;
  const p = (CUR.refprops || []).find(x => x.prop === sel.value); if (!p) return toast('没有可接引用的属性', true);
  const v = tgt.value; if (!v) return toast('没有可接入的目标', true);
  if ((p.allowed || []).includes('TUniteAuSolDescriptor')) doOp({op: 'set_unit_ref', target: CUR.ref, prop: p.prop, unit_name: v});
  else doOp({op: 'add_ref', target: CUR.ref, prop: p.prop, module_id: v, mode: (p.type || '').includes('ObjectReference') ? 'set' : 'append'});
}
function addUnitModule() {
  const sel = $('umTemplate'); if (!sel) return;
  const v = sel.value; if (!v) return toast('没有可添加的合法模板', true);
  doOp({op: 'add_unit_module', unit: CUR.id, template: v, new_id: $('umNewId').value.trim()});
}
async function exportGame(install) {
  if (install && !confirm('将把补丁写入本机游戏 NDF_Win.dat。\n会先自动备份原文件，可用于还原；游戏运行中可能无法写入。\n继续？')) return;
  const msgEl = $('patchResult'); if (msgEl) msgEl.textContent = '正在生成补丁…（约几秒）';
  try {
    const r = await api('/api/assemble/' + (install ? 'install_game' : 'export_game'), {
      method: 'POST', headers: {'Content-Type': 'application/json'}, body: '{}'
    });
    const line = (install ? '已安装到游戏' : '已导出补丁（未改游戏）') +
      ` · ${r.changed_objects} 个对象 / ${r.changed_properties} 个属性 · NDF ${r.ndfbin_bytes} B · NDF_Win ${r.ndf_win_bytes || '—'} B · sha ${String(r.ndfbin_sha256).slice(0, 12)}`;
    if (msgEl) msgEl.textContent = line;
    toast('✓ ' + r.message, false, install ? ('游戏原文件已备份到 ' + r.installed_backup) : '文件在 data/out/editor_patch/；只导出，不改游戏');
  } catch (e) {
    if (msgEl) msgEl.textContent = '导出失败：' + e.message;
    toast('✗ ' + e.message, true);
  }
}
async function restoreGame() {
  if (!confirm('将把本机游戏 NDF_Win.dat 还原到原版。\n优先使用 data/orig 原版备份；没有时使用 game_backups 中与本地基线一致的原版备份。\n还原前会先把当前游戏文件备份成 NDF_Win-before-restore-…bak。\n请先退出游戏。继续？')) return;
  const msgEl = $('patchResult'); if (msgEl) msgEl.textContent = '正在还原游戏 NDF_Win.dat…';
  try {
    const r = await api('/api/assemble/restore_game', {
      method: 'POST', headers: {'Content-Type': 'application/json'}, body: '{}'
    });
    if (msgEl) msgEl.textContent = r.message + (r.safety_backup ? ' · 还原前备份 ' + r.safety_backup : '');
    toast('✓ ' + r.message, false, r.safety_backup || '未修改游戏文件');
  } catch (e) {
    if (msgEl) msgEl.textContent = '还原失败：' + e.message;
    toast('✗ ' + e.message, true);
  }
}

boot();
