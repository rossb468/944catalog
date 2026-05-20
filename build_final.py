import json, os

BASE = '/sessions/festive-keen-bardeen/mnt/outputs'
with open(f'{BASE}/master_compact.json') as f:
    js_data = f.read()

# Read theme override — never overwrite this file automatically
_theme_inject = ''
_theme_path = f'{BASE}/theme.css'
if os.path.exists(_theme_path):
    with open(_theme_path) as f:
        _theme_inject = f.read().strip()
    print(f"Loaded theme.css ({len(_theme_inject)} chars)")

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Porsche 944 — Master Parts Database</title>
<style>
:root{
  /* Surfaces */
  --bg:#0f0f0f;--s1:#1a1a1a;--s2:#242424;--s3:#2e2e2e;--bd:#333;
  --topbar-bg:#111111;--diagram-bg:#ffffff;
  /* Text */
  --t1:#e8e8e8;--t2:#b8b8b8;--t3:#909090;
  /* Accent */
  --red:#c0392b;--rdl:#e74c3c;--rdk:#922b21;
  /* Highlights */
  --gold:#d4a017;--bl:#2980b9;--bll:#3498db;
  /* Typography */
  --font-body:system-ui,-apple-system,sans-serif;
  --fz-body:14px;--fw-body:400;--fs-body:normal;
  --mono:'Courier New',monospace;
  --fz-pnum:12px;--fw-pnum:400;
  --fz-table:12px;--fz-sidebar:12px;
  --fz-heading:16px;--fw-heading:800;
  --fz-brand:14px;--fw-brand:700;
  /* Layout */
  --radius:6px;--sw:272px;--th:56px;
}
/*THEME_CSS*/
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);color:var(--t1);font-family:var(--font-body);font-size:var(--fz-body);font-weight:var(--fw-body);font-style:var(--fs-body);display:flex;flex-direction:column;height:100vh;height:100svh;overflow:hidden;-webkit-tap-highlight-color:transparent}

/* ── TOPBAR ── */
#topbar{height:var(--th);background:var(--topbar-bg);border-bottom:2px solid var(--red);display:flex;align-items:center;gap:12px;padding:0 16px;flex-shrink:0;z-index:100}
.brand{display:flex;align-items:center;gap:8px;white-space:nowrap}
.brand h1{font-size:var(--fz-brand);font-weight:var(--fw-brand);letter-spacing:.04em}
.brand p{font-size:10px;color:var(--t2);letter-spacing:.1em;text-transform:uppercase}
.nav-divider{width:1px;height:28px;background:var(--bd);flex-shrink:0}
#search-wrap{flex:1;max-width:440px;position:relative}
#gsearch{width:100%;padding:7px 34px 7px 12px;background:var(--s2);border:1px solid var(--bd);border-radius:18px;color:var(--t1);font-size:13px;outline:none;transition:border-color .2s}
#gsearch:focus{border-color:var(--red)}
#gsearch::placeholder{color:var(--t3)}
.search-icon{position:absolute;right:10px;top:50%;transform:translateY(-50%);color:var(--t3);pointer-events:none}
.nav-area{display:flex;gap:4px;margin-left:auto;align-items:center}
.topnav-button{padding:5px 12px;border:1px solid var(--bd);background:var(--s2);border-radius:var(--radius);color:var(--t2);cursor:pointer;font-size:12px;transition:all .15s;white-space:nowrap}
.topnav-button:hover{background:var(--s3);color:var(--t1)}
.topnav-button.active{background:var(--red);border-color:var(--red);color:#fff}
.toolbar-divider{width:1px;height:20px;background:var(--bd)}
/* year filter pills */

/* ── LAYOUT ── */
#layout{display:flex;flex:1;overflow:hidden}

/* ── CONTENT ── */
#content{flex:1;overflow-y:auto}
#content::-webkit-scrollbar{width:7px}
#content::-webkit-scrollbar-thumb{background:var(--bd);border-radius:4px}
.view{display:none}
.view.active{display:block}
#search-view{padding:0}
#ill-view{padding:0}

/* ── BROWSE TREE (full-width default view) ── */
.browse-pane-header{padding:14px 28px 12px;border-bottom:1px solid var(--bd);font-size:11px;font-weight:700;color:var(--t3);text-transform:uppercase;letter-spacing:.1em;display:flex;align-items:center;gap:8px}
.browse-pane-header kbd{background:var(--s3);border:1px solid var(--bd);border-bottom:2px solid rgba(255,255,255,.12);border-radius:3px;padding:1px 5px;font-family:var(--mono);font-size:10px;color:var(--t2);white-space:nowrap}
#search-pane{padding:20px}
.nav-group{border-bottom:1px solid var(--bd)}
.nav-group-header{display:flex;align-items:center;padding:18px 28px;cursor:pointer;font-weight:700;font-size:18px;gap:14px;transition:background .15s;user-select:none}
.nav-group-header:hover{background:var(--s2)}
.nav-group-header:focus{outline:none;background:var(--s2);box-shadow:inset 4px 0 0 var(--red)}
.nav-group-number{background:var(--red);color:#fff;border-radius:4px;padding:3px 10px;font-size:15px;font-weight:800;min-width:34px;text-align:center;flex-shrink:0}
.nav-group-chevron{margin-left:auto;color:var(--t3);font-size:14px;transition:transform .2s;flex-shrink:0}
.nav-group.open .nav-group-chevron{transform:rotate(90deg)}
.nav-section-list{display:none;background:rgba(0,0,0,.18)}
.nav-group.open .nav-section-list{display:block}
.nav-section-item{}
.nav-section-number{background:var(--s3);border:1px solid var(--bd);color:var(--t1);border-radius:3px;padding:2px 7px;font-size:13px;font-weight:700;font-family:var(--mono);min-width:30px;text-align:center;flex-shrink:0}
.nav-section-header{padding:13px 28px 13px 60px;cursor:pointer;font-size:15px;color:var(--t2);display:flex;align-items:center;gap:9px;transition:background .15s;user-select:none}
.nav-section-header:hover{background:var(--s2);color:var(--t1)}
.nav-section-header:focus{outline:none;background:var(--s2);color:var(--t1);box-shadow:inset 4px 0 0 var(--red)}
.nav-section-chevron{margin-left:auto;color:var(--t3);font-size:12px;transition:transform .2s;flex-shrink:0}
.nav-section-item.open .nav-section-chevron{transform:rotate(90deg)}
.ill-list{display:none}
.nav-section-item.open .ill-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:7px;padding:14px 28px 18px 76px}
.ill-lnk{padding:11px 16px;cursor:pointer;font-size:13px;color:var(--t2);display:flex;align-items:center;gap:9px;transition:all .15s;background:var(--s1);border:1px solid var(--bd);border-radius:var(--radius)}
.ill-lnk:hover{background:var(--s2);color:var(--t1);border-color:rgba(255,255,255,.15)}
.ill-lnk:focus{outline:none;background:var(--s2);color:var(--t1);border-color:var(--red);box-shadow:0 0 0 1px var(--red)}
.ill-lnk.active{color:var(--rdl);background:rgba(192,57,43,.1);border-color:rgba(192,57,43,.3)}
.ill-badge{font-family:var(--mono);font-size:11px;color:var(--t1);background:var(--s3);border:1px solid var(--bd);padding:2px 5px;border-radius:2px;flex-shrink:0}

/* ── ILL LAYOUT ── */
/* Narrow: header → diagram → parts stacked */
#ill-layout{padding:0;display:block}
#ill-header-wrap{padding:16px 20px 14px;border-bottom:1px solid var(--bd)}
#ill-header-wrap h2{font-size:var(--fz-heading);font-weight:var(--fw-heading);margin-bottom:10px;line-height:1.3}
#ill-diagram-col{border-bottom:1px solid var(--bd);overflow:hidden;line-height:0}
#ill-diagram-col img{width:100%;height:auto;display:block}
#ill-diagram-col .ill-diagram-missing{padding:24px;color:var(--t3);font-size:12px;text-align:center;line-height:1.4}
#ill-parts-wrap{padding:14px 16px 24px}
/* Wide: header spans full width; diagram left, parts right */
@media(min-width:1100px){
  #ill-layout{display:grid;grid-template-areas:"header header" "diag parts";grid-template-columns:1fr 800px;grid-template-rows:auto 1fr;align-items:start}
  #ill-header-wrap{grid-area:header;padding:18px 24px 16px;border-bottom:1px solid var(--bd)}
  #ill-diagram-col{grid-area:diag;border-right:1px solid var(--bd);border-bottom:none;align-self:start}
  #ill-diagram-col img{width:100%;height:auto}
  #ill-parts-wrap{grid-area:parts;padding:16px 24px 24px}
}

/* ── ILL VIEW ── */
.ill-meta{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-bottom:10px}
.tag{background:var(--s2);border:1px solid var(--bd);border-radius:4px;padding:2px 8px;font-size:11px;color:var(--t2)}
.tag.group-tag{background:var(--rdk);border-color:var(--red);color:#fff}
.ill-avail{font-size:11px;color:var(--t3);display:flex;align-items:center;gap:4px;flex-wrap:wrap;margin-bottom:12px}
.ill-nav-btns{display:flex;gap:6px;flex-wrap:wrap;margin-top:14px;padding-top:12px;border-top:1px solid var(--bd)}
.ill-nav-button{padding:5px 10px;border:1px solid var(--bd);background:var(--s2);border-radius:var(--radius);cursor:pointer;font-size:11px;color:var(--t2);transition:all .15s}
.ill-nav-button:hover{border-color:var(--red);color:var(--rdl)}
/* action buttons */
.action-button{display:inline-flex;align-items:center;gap:3px;padding:4px 9px;border:1px solid var(--bd);border-radius:var(--radius);font-size:11px;color:var(--t2);background:var(--s2);text-decoration:none;cursor:pointer;transition:all .15s;white-space:nowrap}
.action-button:hover{background:var(--rdk);border-color:var(--red);color:#fff}
.action-button.pdf{border-color:#555;color:#d4a017}
.action-button.pdf:hover{background:#3a2800;border-color:#d4a017;color:#f0c040}
.action-button.pp:hover{background:#0d2a40;border-color:#3498db;color:#fff}
.action-button.edit:hover{background:#2a0a50;border-color:#9b59b6;color:#fff}
.ill-actions{display:flex;gap:5px;flex-wrap:wrap;margin-top:8px}

/* ── PARTS TABLE ── */
.parts-table-wrap{overflow-x:auto}
table.parts-table{width:100%;border-collapse:collapse;font-size:var(--fz-table)}
table.parts-table th{background:var(--s2);color:var(--t2);font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;padding:8px 10px;border-bottom:2px solid var(--bd);text-align:left;position:sticky;top:0;white-space:nowrap}
table.parts-table td{padding:7px 10px;border-bottom:1px solid rgba(255,255,255,.04);vertical-align:top}
table.parts-table tr:hover td{background:var(--s2)}
/* grouped parts */
tr.pos-first td{border-top:1px solid rgba(255,255,255,.1)}
tr.row-group-header td{background:rgba(255,255,255,.012);border-top:none;border-bottom:none;padding:3px 10px 2px}
tr.row-group-header .group-desc{font-size:11px;font-weight:600;color:var(--t2);font-style:italic;padding-left:14px}
tr.variant td{border-bottom:none;padding:4px 10px 4px 20px}
tr.variant.lvl2 td{padding-left:36px}
tr.variant:last-of-type td, tr.variant+tr:not(.variant) td{border-bottom:1px solid rgba(255,255,255,.04)}
tr.variant.sup td{opacity:.65}
tr.superseded-row td{padding:2px 10px 2px 0;border-bottom:none;opacity:.65}
.supersedes-label{font-size:9px;color:var(--t3);text-transform:uppercase;letter-spacing:.05em;margin-right:5px;font-style:normal}
/* replaces-inline block */
.replaces-block{margin-top:5px;padding-top:4px;border-top:1px solid rgba(255,255,255,.07)}
.replaces-lbl{font-size:9px;font-weight:700;color:var(--gold);text-transform:uppercase;letter-spacing:.08em;margin-bottom:2px;opacity:.8}
.old-part-number{font-family:var(--mono);font-size:11px;color:var(--t3);cursor:pointer;white-space:nowrap}
.old-part-number:hover{color:var(--t2);text-decoration:underline}
tr.row-single td{padding:7px 10px}
tr.row-position td{padding:5px 10px;border-bottom:none}
tr.row-position:last-of-type td, tr.row-position+tr:not(.row-position) td{border-bottom:1px solid rgba(255,255,255,.04)}
.part-number{font-family:var(--mono);font-size:var(--fz-pnum);font-weight:var(--fw-pnum);color:var(--gold);white-space:nowrap;cursor:pointer}
.part-number:hover{color:#f0d060;text-decoration:underline}
.part-number.superseded-numberber{text-decoration:line-through;color:var(--t3);cursor:default}
.part-number.superseded-numberber:hover{text-decoration:line-through;color:var(--t3)}
.supersedes-arrow{font-size:10px;color:var(--t3);margin:0 3px}
.pos-cell{font-family:var(--mono);color:var(--t1);font-size:10px;white-space:nowrap}
.qty-cell{color:var(--t2);text-align:center;white-space:nowrap}
.remark-cell{font-size:11px;color:var(--t2);max-width:160px}
.links-cell{white-space:nowrap}

/* ── YEAR BADGES ── */
.year-badge{display:inline-block;border-radius:3px;padding:1px 5px;font-size:9px;font-weight:700;color:#fff;margin:1px;white-space:nowrap}
.year-badge-dim{opacity:.2}

/* ── SEARCH VIEW ── */
.search-header{margin-bottom:14px}
.search-header h2{font-size:18px;font-weight:700;margin-bottom:3px}
.search-info{color:var(--t2);font-size:12px}
.search-group{margin-bottom:16px;border:1px solid var(--bd);border-radius:var(--radius);overflow:hidden}
.search-group-header{display:flex;align-items:center;gap:8px;padding:8px 12px;background:var(--s2);cursor:pointer;flex-wrap:wrap}
.search-group-header:hover{background:var(--s3)}
.search-ill-id{font-family:var(--mono);font-size:11px;color:var(--gold)}
.search-ill-title{font-weight:600;font-size:12px}
.search-count{margin-left:auto;background:var(--red);color:#fff;border-radius:9px;padding:1px 7px;font-size:10px;font-weight:700}
.search-highlight{background:rgba(192,57,43,.35);border-radius:2px;padding:0 1px}

/* ── XREF VIEW ── */
.xref-card{background:var(--s1);border:1px solid var(--bd);border-radius:var(--radius);margin-bottom:14px;overflow:hidden}
.xref-card-hdr{padding:10px 14px;background:var(--s2);border-bottom:1px solid var(--bd);display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.xref-pnum{font-family:var(--mono);font-size:14px;color:var(--gold);font-weight:700}
.xref-desc{color:var(--t2);font-size:12px}
.xref-cnt{background:var(--red);color:#fff;border-radius:9px;padding:2px 8px;font-size:10px;margin-left:auto}

/* ── TABLE KEYBOARD NAV ── */
tr[data-pnum]{cursor:pointer}
tr[data-pnum]:focus{outline:none}
tr[data-pnum]:focus td{background:var(--s3);box-shadow:inset 3px 0 0 var(--red)}
.search-group-header:focus{outline:none;background:var(--s3);box-shadow:inset 3px 0 0 var(--red)}
@keyframes part-highlight{0%{background:rgba(192,57,43,.45)}60%{background:rgba(192,57,43,.2)}100%{background:transparent}}
tr.highlight-part td{animation:part-highlight 2.5s ease-out forwards}

/* ── MISC ── */
.empty{text-align:center;padding:50px 20px;color:var(--t3)}
.empty .ico{font-size:40px;margin-bottom:10px}
::-webkit-scrollbar{width:7px;height:7px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:#333;border-radius:4px}
::-webkit-scrollbar-thumb:hover{background:#444}
/* hide custom scrollbars on touch devices */
@media(pointer:coarse){::-webkit-scrollbar{width:0;height:0}}

/* ── RESPONSIVE ── */
/* Tablet (≤900px): full-width search, hide nav button, tighten search pane */
@media(max-width:900px){
  #search-wrap{max-width:none}
  .nav-area{display:none}
  #search-pane{padding:14px}
}
/* Mobile (≤600px): compact topbar, condensed browse tree, touch-friendly targets */
@media(max-width:600px){
  :root{--th:48px;--fz-heading:15px}
  #topbar{padding:0 10px;gap:8px}
  .brand p{display:none}
  .nav-divider{display:none}
  #gsearch{font-size:16px} /* prevents iOS zoom-on-focus */
  .browse-pane-header{padding:9px 14px 8px;font-size:10px;flex-wrap:wrap;gap:4px}
  .browse-pane-header kbd{display:none}
  .nav-group-header{padding:13px 14px;font-size:16px;gap:10px;min-height:44px}
  .nav-group-number{font-size:13px;padding:2px 8px;min-width:28px}
  .nav-section-header{padding:10px 14px 10px 42px;font-size:14px;min-height:44px}
  .nav-section-number{font-size:12px;padding:1px 5px;min-width:26px}
  .nav-section-item.open .ill-list{grid-template-columns:1fr;padding:8px 14px 12px 42px;gap:5px}
  .ill-lnk{padding:10px 12px;font-size:13px;min-height:44px}
  #search-pane{padding:10px}
  #ill-header-wrap{padding:12px 14px 10px}
  #ill-parts-wrap{padding:10px 0 20px}
  .parts-table-wrap{-webkit-overflow-scrolling:touch}
  .ill-nav-btns{margin-top:10px;padding-top:10px}
  .empty{padding:36px 16px}
}
</style>
</head>
<body>

<div id="topbar">
  <div class="brand">
    <span style="font-size:22px">🏎️</span>
    <div><h1>Porsche 944 — Master Parts Database</h1><p>236 Illustrations &middot; All Model Years</p></div>
  </div>
  <div class="nav-divider"></div>
  <div id="search-wrap">
    <input id="gsearch" type="text" placeholder="Search part number or description…" autocomplete="off">
    <span class="search-icon">🔍</span>
  </div>
  <div class="nav-area">
    <button class="topnav-button active" onclick="showView('search')">Search</button>
  </div>
</div>

<div id="layout">
  <div id="content">

    <!-- ILLUSTRATION -->
    <div id="ill-view" class="view">
      <div id="ill-layout">
        <div id="ill-header-wrap"></div>
        <div id="ill-diagram-col"></div>
        <div id="ill-parts-wrap"></div>
      </div>
    </div>

    <!-- SEARCH / BROWSE -->
    <div id="search-view" class="view active">
      <!-- Browse pane: always in DOM so expanded state is preserved -->
      <div id="browse-pane">
        <div class="browse-pane-header">Browse by Section &nbsp;<kbd>↑↓</kbd> navigate &nbsp;<kbd>0–9</kbd> jump &nbsp;<kbd>→←</kbd> expand/collapse &nbsp;<kbd>Esc</kbd> back</div>
        <div id="browse-tree"></div>
      </div>
      <!-- Search pane: shown when a query is typed -->
      <div id="search-pane" style="display:none">
        <div class="search-header" id="search-header">
          <h2>Search Results</h2>
          <div class="search-info" id="search-info"></div>
        </div>
        <div id="search-results"></div>
      </div>
    </div>

  </div>
</div>

<script>
// ── DATA ────────────────────────────────────────────────────────────────────
const D = """ + js_data + r""";

// D.ills[illId] = {mg, sg, ti(tle), cm(cat mask), g(roups): [[pos,desc,[variants]]]}
// variant = [pnum, qty, model, remark, catmask, superseded_by]
// D.cats  = ['1985_eur','1985_uscan','1988','1991']
// D.catmeta[catId] = {label, color, pdf_dir}
// D.mg[str] = name

const CAT_ORDER = D.cats;
const ILL_ORDER = Object.keys(D.ills).sort();

// ── YEAR FILTER STATE ───────────────────────────────────────────────────────
let activeCat = '';   // '' = all years; else catId string

// ── URL HELPERS (spaces as %20, never +) ───────────────────────────────────
function ebayUrl(pnum){
  return 'https://www.ebay.com/sch/i.html?_nkw='+encodeURIComponent(pnum);
}
function pdfUrl(illId, catId){
  const c = catId||activeCat||'1988';
  const m = D.catmeta[c]||D.catmeta['1988'];
  return m.pdf_dir+'/'+illId+'.pdf';
}
function linksHtml(pnum){
  return '<a class="action-button edit" href="'+ebayUrl(pnum)+'" target="_blank" title="Search eBay">🛒</a>';
}

// ── YEAR BADGES ─────────────────────────────────────────────────────────────
function catBadge(cid, dim){
  const m=D.catmeta[cid];
  return `<span class="year-badge${dim?' year-badge-dim':''}" style="background:${m.color}">${m.label}</span>`;
}
function catBadgesForMask(mask){
  return CAT_ORDER.map((c,i)=> catBadge(c, !(mask&(1<<i)))).join('');
}
function catBadgesActive(mask){
  // only show badges for cats in mask; dim if not matching active filter
  return CAT_ORDER.map((c,i)=>{
    if(!(mask&(1<<i))) return '';
    const dim = activeCat && activeCat!==c;
    return catBadge(c, dim);
  }).join('');
}

// ── UTILS ───────────────────────────────────────────────────────────────────
function esc(s){ return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
function hl(text, q){
  if(!q||q.length<2) return esc(text);
  return esc(text).replace(new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'gi'), m=>`<span class="search-highlight">${m}</span>`);
}
function varInActiveCat(v){
  if(!activeCat) return true;
  const idx=CAT_ORDER.indexOf(activeCat);
  return idx>=0 && !!(v[4]&(1<<idx));
}
function illInActiveCat(ill){
  if(!activeCat) return true;
  const idx=CAT_ORDER.indexOf(activeCat);
  return idx>=0 && !!(ill.cm&(1<<idx));
}

// ── YEAR FILTER PILLS ───────────────────────────────────────────────────────

// ── VIEW SWITCHING ───────────────────────────────────────────────────────────
let currentView='search', currentIll=null;
function showView(v){
  document.querySelectorAll('.view').forEach(el=>el.classList.remove('active'));
  document.getElementById(v+'-view').classList.add('active');
  document.querySelectorAll('.topnav-button').forEach(b=>{
    b.classList.toggle('active', b.textContent.trim().toLowerCase()===v);
  });
  currentView=v;
  if(v==='search'){
    const q=document.getElementById('gsearch').value.trim();
    document.getElementById('browse-pane').style.display=q?'none':'';
    document.getElementById('search-pane').style.display=q?'':'none';
  }
}

function expandMg(mg){
  const el=document.querySelector(`.nav-group[data-mg="${mg}"]`);
  if(el&&!el.classList.contains('open')) el.classList.add('open');
  const first=ILL_ORDER.find(id=>D.ills[id].mg===+mg);
  if(first) navIll(first);
}

// ── BROWSE TREE ───────────────────────────────────────────────────────────────
function buildBrowseTree(){
  const tree={};
  for(const id of ILL_ORDER){
    const ill=D.ills[id];
    if(!tree[ill.mg]) tree[ill.mg]={};
    if(!tree[ill.mg][ill.sg]) tree[ill.mg][ill.sg]=[];
    tree[ill.mg][ill.sg].push(id);
  }
  let h='';
  for(const mg of Object.keys(tree).map(Number).sort((a,b)=>a-b)){
    const name=D.mg[String(mg)]||'Group '+mg;
    h+=`<div class="nav-group" data-mg="${mg}">
      <div class="nav-group-header" tabindex="0" onclick="this.closest('.nav-group').classList.toggle('open')">
        <span class="nav-group-number">${mg}</span><span>${esc(name)}</span><span class="nav-group-chevron">▶</span>
      </div><div class="nav-section-list">`;
    for(const sg of Object.keys(tree[mg]).map(Number).sort((a,b)=>a-b)){
      const ills=tree[mg][sg];
      const sgTitle=D.ills[ills[0]].ti||'SG '+sg;
      h+=`<div class="nav-section-item"><div class="nav-section-header" tabindex="0" onclick="this.closest('.nav-section-item').classList.toggle('open')">
        <span class="nav-section-number">${String(sg).padStart(2,'0')}</span>
        <span>${esc(sgTitle)}</span><span class="nav-section-chevron">▶</span>
      </div><div class="ill-list">`;
      for(const id of ills){
        h+=`<div class="ill-lnk" id="sl-${id}" tabindex="0" onclick="navIll('${id}')">
          <span class="ill-badge">${id}</span>
          <span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(D.ills[id].ti)}</span>
        </div>`;
      }
      h+=`</div></div>`;
    }
    h+=`</div></div>`;
  }
  document.getElementById('browse-tree').innerHTML=h;
}

// ── BROWSE KEYBOARD NAVIGATION ────────────────────────────────────────────────
let globalBrowseKeyHandler=null;

function setupBrowseKeyboard(){
  const tree=document.getElementById('browse-tree');
  let typeBuffer='', typeTimer=null;
  const TYPE_DELAY=550;

  // Jump to the group or section whose number matches `num`.
  // Context: if focused is inside a nav-group (sub-menu level), match section numbers;
  // otherwise match top-level group numbers.
  function typeJump(num){
    if(isNaN(num)||num<1) return;
    const focused=document.activeElement;
    const inSub=tree.contains(focused)&&
      (focused.classList.contains('nav-section-header')||
       focused.classList.contains('ill-lnk'));
    if(inSub){
      const parentGroup=focused.closest('.nav-group');
      if(!parentGroup) return;
      const prevSection=focused.closest('.nav-section-item');
      const target=[...parentGroup.querySelectorAll('.nav-section-item')].find(item=>{
        const el=item.querySelector('.nav-section-number');
        return el&&parseInt(el.textContent,10)===num;
      });
      if(target){
        if(prevSection&&prevSection!==target) prevSection.classList.remove('open');
        target.classList.add('open');
        const hdr=target.querySelector('.nav-section-header');
        if(hdr){hdr.focus();hdr.scrollIntoView({block:'nearest'});}
      }
    } else {
      const prevGroup=tree.contains(focused)?focused.closest('.nav-group'):null;
      const target=tree.querySelector(`.nav-group[data-mg="${num}"]`);
      if(target){
        if(prevGroup&&prevGroup!==target) prevGroup.classList.remove('open');
        target.classList.add('open');
        const hdr=target.querySelector('.nav-group-header');
        if(hdr){hdr.focus();hdr.scrollIntoView({block:'nearest'});}
      }
    }
  }

  function handleBrowseKey(e){
    const focused=document.activeElement;
    // Collect all currently visible focusable items in DOM order
    const items=[...tree.querySelectorAll(
      '.nav-group-header, .nav-group.open .nav-section-header, .nav-group.open .nav-section-item.open .ill-lnk'
    )];
    const idx=items.indexOf(focused);
    const isGroupHdr  = focused.classList.contains('nav-group-header');
    const isSectionHdr= focused.classList.contains('nav-section-header');
    const isIllLink   = focused.classList.contains('ill-lnk');

    // ── Type-ahead: digit keys jump to numbered section ──────────────────────
    if(/^\d$/.test(e.key)){
      e.preventDefault();
      clearTimeout(typeTimer);
      typeBuffer+=e.key;

      // Check whether any item in the current context is numbered > 9.
      // If not, a single digit unambiguously identifies an item — resolve instantly.
      const inSub=focused.classList.contains('nav-section-header')||
                  focused.classList.contains('ill-lnk');
      let hasDoubleDigit=false;
      if(inSub){
        const parentGroup=focused.closest('.nav-group');
        if(parentGroup){
          hasDoubleDigit=[...parentGroup.querySelectorAll('.nav-section-number')]
            .some(el=>parseInt(el.textContent,10)>9);
        }
      } else {
        hasDoubleDigit=[...tree.querySelectorAll('.nav-group[data-mg]')]
          .some(el=>parseInt(el.dataset.mg,10)>9);
      }

      if(typeBuffer.length>=2||!hasDoubleDigit){
        // Resolve immediately: either two digits typed, or no double-digit items exist
        typeJump(parseInt(typeBuffer,10));
        typeBuffer='';
      } else {
        // Single digit in an ambiguous context — wait for a possible second digit
        typeTimer=setTimeout(()=>{
          typeJump(parseInt(typeBuffer,10));
          typeBuffer='';
        },TYPE_DELAY);
      }
      return;
    }

    function moveTo(el){
      if(!el) return;
      el.focus();
      el.scrollIntoView({block:'nearest'});
      if(el.classList.contains('ill-lnk')) navIll(el.id.replace('sl-',''));
    }
    if(e.key==='ArrowDown'){
      e.preventDefault();
      moveTo(idx>=0&&idx<items.length-1?items[idx+1]:items[0]);
    } else if(e.key==='ArrowUp'){
      e.preventDefault();
      moveTo(idx>0?items[idx-1]:items[items.length-1]);
    } else if(e.key==='ArrowRight'){
      e.preventDefault();
      if(isGroupHdr)   focused.closest('.nav-group').classList.add('open');
      else if(isSectionHdr) focused.closest('.nav-section-item').classList.add('open');
    } else if(e.key==='ArrowLeft'){
      e.preventDefault();
      if(isGroupHdr){
        focused.closest('.nav-group').classList.remove('open');
      } else if(isSectionHdr){
        const item=focused.closest('.nav-section-item');
        if(item.classList.contains('open')){
          item.classList.remove('open');
        } else {
          const parentHdr=focused.closest('.nav-group').querySelector('.nav-group-header');
          if(parentHdr){parentHdr.focus();parentHdr.scrollIntoView({block:'nearest'});}
        }
      } else if(isIllLink){
        moveTo(focused.closest('.nav-section-item').querySelector('.nav-section-header'));
      }
    } else if(e.key==='Enter'||e.key===' '){
      e.preventDefault();
      if(isGroupHdr){
        focused.closest('.nav-group').classList.toggle('open');
      } else if(isSectionHdr){
        focused.closest('.nav-section-item').classList.toggle('open');
      }
    } else if(e.key==='Escape'){
      e.preventDefault();
      if(isIllLink){
        // Collapse parent section, return focus to its header
        const section=focused.closest('.nav-section-item');
        section.classList.remove('open');
        const hdr=section.querySelector('.nav-section-header');
        if(hdr){hdr.focus();hdr.scrollIntoView({block:'nearest'});}
      } else if(isSectionHdr){
        // Collapse parent group, return focus to its header
        const group=focused.closest('.nav-group');
        group.classList.remove('open');
        const hdr=group.querySelector('.nav-group-header');
        if(hdr){hdr.focus();hdr.scrollIntoView({block:'nearest'});}
      } else if(isGroupHdr){
        // Collapse this group (stay on the header)
        focused.closest('.nav-group').classList.remove('open');
      }
    }
  }

  tree.addEventListener('keydown', handleBrowseKey);

  // Expose for global key capture: focuses first visible item if none focused, then handles key
  globalBrowseKeyHandler=function(e){
    if(!tree.contains(document.activeElement)){
      const items=[...tree.querySelectorAll(
        '.nav-group-header, .nav-group.open .nav-section-header, .nav-group.open .nav-section-item.open .ill-lnk'
      )];
      if(items.length) items[0].focus();
    }
    handleBrowseKey(e);
  };
}

// ── ILLUSTRATION VIEW ─────────────────────────────────────────────────────────
function navIll(illId, highlightPnum){
  currentIll=illId;
  showView('ill');
  // Mark active item in the browse tree (preserves state for when user returns)
  document.querySelectorAll('.ill-lnk').forEach(l=>l.classList.remove('active'));
  const lnk=document.getElementById('sl-'+illId);
  if(lnk){
    lnk.classList.add('active');
    lnk.closest('.nav-section-item').classList.add('open');
    lnk.closest('.nav-group').classList.add('open');
  }
  renderIll(illId);
  if(highlightPnum){
    setTimeout(()=>{
      const rows=[...document.querySelectorAll('#ill-parts-wrap tr[data-pnum]')];
      const target=rows.find(r=>r.dataset.pnum===highlightPnum);
      if(target){
        target.scrollIntoView({behavior:'smooth',block:'center'});
        target.classList.add('highlight-part');
        setTimeout(()=>target.classList.remove('highlight-part'),2500);
      }
    },60);
  } else {
    document.getElementById('content').scrollTo(0,0);
  }
}
function renderIll(illId){
  const ill=D.ills[illId];
  const headerWrap=document.getElementById('ill-header-wrap');
  const diagCol=document.getElementById('ill-diagram-col');
  if(!ill){
    headerWrap.innerHTML='<div class="empty"><div class="ico">📭</div><p>Illustration not found.</p></div>';
    diagCol.innerHTML='';
    document.getElementById('ill-parts-wrap').innerHTML='';
    return;
  }
  const idx=ILL_ORDER.indexOf(illId);
  const prev=idx>0?ILL_ORDER[idx-1]:null;
  const next=idx<ILL_ORDER.length-1?ILL_ORDER[idx+1]:null;
  const mgName=D.mg[String(ill.mg)]||'Group '+ill.mg;
  const pdfCat=activeCat&&(ill.cm&(1<<CAT_ORDER.indexOf(activeCat)))?activeCat:CAT_ORDER.slice().reverse().find(c=>ill.cm&(1<<CAT_ORDER.indexOf(c)));
  const catStr=pdfUrl(illId,pdfCat);
  const availBadges=CAT_ORDER.map((c,i)=>ill.cm&(1<<i)?catBadge(c,activeCat&&activeCat!==c):'').join('');
  const diagImg=`diagrams/${illId}.jpg`;

  headerWrap.innerHTML=`
    <h2>${esc(illId)} — ${esc(ill.ti)}</h2>
    <div class="ill-meta">
      <span class="tag group-tag">MG ${ill.mg}: ${esc(mgName)}</span>
      <span class="tag">SG ${String(ill.sg).padStart(2,'0')}</span>
      <span class="tag">${ill.g.length} part slots</span>
    </div>
    <div class="ill-avail">Available in: ${availBadges}</div>
    <div class="ill-actions">
      <a class="action-button pdf" href="${catStr}" target="_blank">📄 Open PDF</a>
    </div>
    <div class="ill-nav-btns">
      ${prev?`<button class="ill-nav-button" onclick="navIll('${prev}')">← ${prev}</button>`:''}
      ${next?`<button class="ill-nav-button" onclick="navIll('${next}')">${next} →</button>`:''}
    </div>`;

  diagCol.innerHTML=`<img src="${diagImg}" alt="Illustration ${illId}" onerror="this.parentNode.innerHTML='<div class=\\'ill-diagram-missing\\'>No diagram available</div>'">`;

  renderPartsTable(illId, ill, '');
}
function renderPartsTable(illId, ill, query){
  if(!ill.g.length){
    document.getElementById('ill-parts-wrap').innerHTML='<div class="empty"><div class="ico">📦</div><p>No parts data.</p></div>';
    return;
  }
  const catIdx=activeCat?CAT_ORDER.indexOf(activeCat):-1;
  let h=`<div class="parts-table-wrap"><table class="parts-table">
    <thead><tr>
      <th style="width:44px">Pos</th>
      <th style="width:155px">Part Number</th>
      <th>Description</th>
      <th style="width:44px;text-align:center">Qty</th>
            <th style="width:150px">Remark</th>
      <th style="width:52px">Links</th>
    </tr></thead><tbody>`;

  // Group ill.g entries by pos, preserving order
  const byPos={}, posOrder=[];
  for(const g of ill.g){
    const [pos,desc,variants]=g;
    if(!byPos[pos]){byPos[pos]=[];posOrder.push(pos);}
    byPos[pos].push([desc,variants]);
  }
  posOrder.sort((a,b)=>parseFloat(a)-parseFloat(b));

  for(const pos of posOrder){
    const descGroups=byPos[pos];

    // Filter each desc group's variants for active catalog
    const filtered=descGroups.map(([desc,variants])=>{
      const vis=variants.filter(v=>!activeCat||(v[4]&(1<<catIdx)));
      return [desc,variants,vis];
    }).filter(([d,v,vis])=>vis.length>0);
    if(!filtered.length) continue;

    // CASE 1: single desc group, single variant, no supersession → compact row
    if(filtered.length===1){
      const [desc,variants,vis]=filtered[0];
      if(variants.length===1&&!variants[0][5]){
        const v=variants[0];
        const dim=activeCat&&!(v[4]&(1<<catIdx));
        h+=`<tr class="row-single" tabindex="0" data-pnum="${esc(v[0])}" style="${dim?'opacity:.55':''}">
          <td class="pos-cell">${esc(pos)}</td>
          <td><span class="part-number" onclick="xrefOpen('${esc(v[0])}')">${hl(v[0],query)}</span></td>
          <td>${hl(desc,query)}</td>
          <td class="qty-cell">${esc(v[1])}</td>
                    <td class="remark-cell">${hl(v[3],query)}</td>
          <td class="links-cell">${linksHtml(v[0])}</td>
        </tr>`;
        continue;
      }
    }

    // CASE 2: multiple desc groups OR a desc group with multiple/superseded variants
    // No separate header row — pos shown once in the pos cell of the first row,
    // with a border-top separator. Subsequent rows leave pos cell blank.
    let firstInPos=true;
    const posCell=()=>{
      const c=firstInPos?`<td class="pos-cell">${esc(pos)}</td>`:`<td class="pos-cell"></td>`;
      firstInPos=false;
      return c;
    };
    const firstCls=()=>firstInPos?' pos-first':'';  // called before posCell

    for(const [desc,variants,vis] of filtered){
      const needsDescHdr=variants.length>1||!!variants[0][5];

      if(!needsDescHdr){
        // Single variant — one inline row
        const v=variants[0];
        const notInCat=activeCat&&!(v[4]&(1<<catIdx));
        const dim=notInCat||!!v[5];
        const fc=firstCls();
        h+=`<tr class="row-position${fc}" tabindex="0" data-pnum="${esc(v[0])}" style="${dim?'opacity:.6':''}">
          ${posCell()}
          <td><span class="part-number" onclick="xrefOpen('${esc(v[0])}')">${hl(v[0],query)}</span></td>
          <td>${hl(desc,query)}</td>
          <td class="qty-cell">${esc(v[1])}</td>
                    <td class="remark-cell">${hl(v[3],query)}</td>
          <td class="links-cell">${linksHtml(v[0])}</td>
        </tr>`;
      } else {
        // Multiple variants — description shown inline on the first rendered row
        const predMap={};
        for(const v of variants) if(v[5]){(predMap[v[5]]=predMap[v[5]]||[]).push(v);}
        const activeVars=variants.filter(v=>!v[5]);
        const orphans=variants.filter(v=>v[5]&&!activeVars.find(a=>a[0]===v[5]));
        let firstInGroup=true;
        for(const v of activeVars){
          const notInCat=activeCat&&!(v[4]&(1<<catIdx));
          if(notInCat) continue;
          const preds=predMap[v[0]]||[];
          const replacesHtml=preds.length
            ?`<div class="replaces-block"><div class="replaces-lbl">Replaces</div>${preds.map(old=>`<div><span class="old-part-number" onclick="xrefOpen('${esc(old[0])}')">${esc(old[0])}</span></div>`).join('')}</div>`
            :'';
          const fc=firstInGroup?firstCls():'';
          h+=`<tr class="part-variant${fc}" tabindex="0" data-pnum="${esc(v[0])}">
            ${firstInGroup?posCell():'<td class="pos-cell"></td>'}
            <td><span class="part-number" onclick="xrefOpen('${esc(v[0])}')">${hl(v[0],query)}</span>${replacesHtml}</td>
            <td>${firstInGroup?hl(desc,query):''}</td>
            <td class="qty-cell">${esc(v[1])}</td>
                        <td class="remark-cell">${esc(v[3])}</td>
            <td class="links-cell">${linksHtml(v[0])}</td>
          </tr>`;
          firstInGroup=false;
        }
        for(const v of orphans){
          const notInCat=activeCat&&!(v[4]&(1<<catIdx));
          if(notInCat) continue;
          const fc=firstInGroup?firstCls():'';
          h+=`<tr class="part-variant superseded${fc}" tabindex="0" data-pnum="${esc(v[5]||v[0])}">
            ${firstInGroup?posCell():'<td class="pos-cell"></td>'}
            <td><span class="part-number superseded-number">${esc(v[0])}</span><span class="supersedes-arrow">→</span><span class="part-number" onclick="xrefOpen('${esc(v[5])}')">${esc(v[5])}</span></td>
            <td>${firstInGroup?hl(desc,query):''}</td>
            <td class="qty-cell">${esc(v[1])}</td>
                        <td class="remark-cell">${esc(v[3])}</td>
            <td></td>
          </tr>`;
          firstInGroup=false;
        }
      }
    }
  }
  h+='</tbody></table></div>';
  document.getElementById('ill-parts-wrap').innerHTML=h;
}

// ── SEARCH ────────────────────────────────────────────────────────────────────
let searchTimer=null;
function triggerSearch(){
  const q=document.getElementById('gsearch').value.trim();
  clearTimeout(searchTimer);
  if(!q){doSearch('');return;}
  searchTimer=setTimeout(()=>doSearch(q),300);
}
document.getElementById('gsearch').addEventListener('keydown',e=>{if(e.key==='Enter'){clearTimeout(searchTimer);doSearch(document.getElementById('gsearch').value.trim());}});
document.getElementById('gsearch').addEventListener('input',triggerSearch);

function doSearch(query){
  showView('search');
  const browsePn=document.getElementById('browse-pane');
  const searchPn=document.getElementById('search-pane');
  if(!query){
    browsePn.style.display='';
    searchPn.style.display='none';
    return;
  }
  browsePn.style.display='none';
  searchPn.style.display='';
  const q=query.toLowerCase();
  const catIdx=activeCat?CAT_ORDER.indexOf(activeCat):-1;

  // Collect matches grouped by illustration → pos → desc
  // grouped[illId] = { byPos:{pos:[{desc,variants}]}, posOrder:[], matchCount }
  const grouped={};
  for(const illId of ILL_ORDER){
    const ill=D.ills[illId];
    if(activeCat&&!(ill.cm&(1<<catIdx))) continue;
    const byPos={}, posOrder=[];
    let matchCount=0;
    const illMatch=illId.toLowerCase().includes(q)||ill.ti.toLowerCase().includes(q);
    for(const g of ill.g){
      const [pos,desc,variants]=g;
      const descMatch=illMatch||desc.toLowerCase().includes(q);
      // Collect matching variants for this (pos,desc)
      const matchingVariants=variants.filter(v=>{
        if(activeCat&&!(v[4]&(1<<catIdx))) return false;
        return illMatch||v[0].toLowerCase().includes(q)||descMatch||v[3].toLowerCase().includes(q)||v[2].toLowerCase().includes(q);
      });
      if(!matchingVariants.length) continue;
      if(!byPos[pos]){byPos[pos]=[];posOrder.push(pos);}
      byPos[pos].push({desc, variants:matchingVariants});
      matchCount+=matchingVariants.length;
    }
    posOrder.sort((a,b)=>parseFloat(a)-parseFloat(b));
    if(posOrder.length) grouped[illId]={byPos,posOrder,matchCount};
  }

  const ills=Object.keys(grouped);
  const total=ills.reduce((s,k)=>s+grouped[k].matchCount,0);
  document.getElementById('search-info').textContent=`${total} match${total!==1?'es':''} in ${ills.length} illustration${ills.length!==1?'s':''} for "${query}"`;

  if(!ills.length){
    document.getElementById('search-results').innerHTML='<div class="empty"><div class="ico">🔍</div><p>No results.</p></div>';
    return;
  }

  let h='';
  for(const illId of ills){
    const ill=D.ills[illId];
    const {byPos,posOrder,matchCount}=grouped[illId];
    const pdfCat=activeCat||CAT_ORDER.slice().reverse().find(c=>ill.cm&(1<<CAT_ORDER.indexOf(c)));
    h+=`<div class="search-group">
      <div class="search-group-header" tabindex="0" onclick="navIll('${illId}')">
        <div style="display:flex;flex-direction:column;gap:2px;flex:1;min-width:0">
          <div style="display:flex;align-items:center;gap:8px">
            <span style="font-family:var(--mono);font-size:13px;font-weight:700;color:var(--t1)">${hl(illId,query)}</span>
            <span style="font-size:14px;font-weight:700;color:var(--t1)">${hl(ill.ti,query)}</span>
            <span class="search-count">${matchCount}</span>
          </div>
          <div style="font-size:10px;color:var(--t3)">${esc(D.mg[String(ill.mg)]||'')}</div>
        </div>
        <a class="action-button pdf" href="${pdfUrl(illId,pdfCat)}" target="_blank" onclick="event.stopPropagation()">📄 PDF</a>
      </div>
      <div class="parts-table-wrap"><table class="parts-table">
        <thead><tr>
          <th style="width:44px">Pos</th><th style="width:155px">Part Number</th>
          <th>Description</th><th style="width:44px;text-align:center">Qty</th>
          <th style="width:150px">Remark</th>
          <th style="width:52px">Links</th>
        </tr></thead><tbody>`;

    for(const pos of posOrder){
      const descGroups=byPos[pos];
      // CASE 1: single desc group, single variant, no supersession → compact row
      if(descGroups.length===1&&descGroups[0].variants.length===1&&!descGroups[0].variants[0][5]){
        const {desc,variants}=descGroups[0];
        const v=variants[0];
        h+=`<tr class="row-single" tabindex="0" data-pnum="${esc(v[0])}">
          <td class="pos-cell">${esc(pos)}</td>
          <td><span class="part-number" onclick="xrefOpen('${esc(v[0])}')">${hl(v[0],query)}</span></td>
          <td>${hl(desc,query)}</td>
          <td class="qty-cell">${esc(v[1])}</td>
                    <td class="remark-cell">${hl(v[3],query)}</td>
          <td class="links-cell">${linksHtml(v[0])}</td>
        </tr>`;
      } else {
        // CASE 2: pos shown once in first row's pos cell, with separator border
        let firstInPos=true;
        const posCell=()=>{
          const c=firstInPos?`<td class="pos-cell">${esc(pos)}</td>`:`<td class="pos-cell"></td>`;
          firstInPos=false; return c;
        };
        const firstCls=()=>firstInPos?' pos-first':'';
        for(const {desc,variants} of descGroups){
          if(variants.length===1&&!variants[0][5]){
            const v=variants[0];
            const fc=firstCls();
            h+=`<tr class="row-position${fc}" tabindex="0" data-pnum="${esc(v[0])}">
              ${posCell()}
              <td><span class="part-number" onclick="xrefOpen('${esc(v[0])}')">${hl(v[0],query)}</span></td>
              <td>${hl(desc,query)}</td>
              <td class="qty-cell">${esc(v[1])}</td>
                            <td class="remark-cell">${hl(v[3],query)}</td>
              <td class="links-cell">${linksHtml(v[0])}</td>
            </tr>`;
          } else {
            // Multiple variants — description inline on the first rendered row
            const predMap={};
            for(const v of variants) if(v[5]){(predMap[v[5]]=predMap[v[5]]||[]).push(v);}
            const activeVars=variants.filter(v=>!v[5]);
            const orphans=variants.filter(v=>v[5]&&!activeVars.find(a=>a[0]===v[5]));
            let firstInGroup=true;
            for(const v of activeVars){
              const preds=predMap[v[0]]||[];
              const replacesHtml=preds.length
                ?`<div class="replaces-block"><div class="replaces-lbl">Replaces</div>${preds.map(old=>`<div><span class="old-part-number" onclick="xrefOpen('${esc(old[0])}')">${esc(old[0])}</span></div>`).join('')}</div>`
                :'';
              const fc=firstInGroup?firstCls():'';
              h+=`<tr class="part-variant${fc}" tabindex="0" data-pnum="${esc(v[0])}">
                ${firstInGroup?posCell():'<td class="pos-cell"></td>'}
                <td><span class="part-number" onclick="xrefOpen('${esc(v[0])}')">${hl(v[0],query)}</span>${replacesHtml}</td>
                <td>${firstInGroup?hl(desc,query):''}</td>
                <td class="qty-cell">${esc(v[1])}</td>
                                <td class="remark-cell">${hl(v[3],query)}</td>
                <td class="links-cell">${linksHtml(v[0])}</td>
              </tr>`;
              firstInGroup=false;
            }
            for(const v of orphans){
              const fc=firstInGroup?firstCls():'';
              h+=`<tr class="part-variant superseded${fc}" tabindex="0" data-pnum="${esc(v[5]||v[0])}">
                ${firstInGroup?posCell():'<td class="pos-cell"></td>'}
                <td><span class="part-number superseded-number">${hl(v[0],query)}</span><span class="supersedes-arrow">→</span><span class="part-number" onclick="xrefOpen('${esc(v[5])}')">${esc(v[5])}</span></td>
                <td>${firstInGroup?hl(desc,query):''}</td>
                <td class="qty-cell">${esc(v[1])}</td>
                                <td class="remark-cell">${hl(v[3],query)}</td>
                <td></td>
              </tr>`;
              firstInGroup=false;
            }
          }
        }
      }
    }
    h+='</tbody></table></div></div>';
  }
  document.getElementById('search-results').innerHTML=h;
  document.getElementById('content').scrollTo(0,0);
}

// Clicking a part number navigates to its illustration and highlights the row
function xrefOpen(pnum){
  // If pnum is already visible in the current ill view, just highlight it
  if(currentView==='ill' && currentIll){
    const rows=[...document.querySelectorAll('#ill-parts-wrap tr[data-pnum]')];
    const local=rows.find(r=>r.dataset.pnum===pnum);
    if(local){
      local.scrollIntoView({behavior:'smooth',block:'center'});
      local.classList.remove('highlight-part');
      void local.offsetWidth; // reflow to restart animation
      local.classList.add('highlight-part');
      setTimeout(()=>local.classList.remove('highlight-part'),2500);
      return;
    }
  }
  // Find the first illustration that contains this part number (active or superseded)
  const illId=ILL_ORDER.find(id=>
    D.ills[id].g.some(g=>g[2].some(v=>v[0]===pnum||v[5]===pnum))
  );
  if(illId){
    navIll(illId, pnum);
  } else {
    // Fallback: search
    document.getElementById('gsearch').value=pnum;
    doSearch(pnum);
  }
}

// ── TABLE ROW CLICK / TAP ─────────────────────────────────────────────────────
document.getElementById('content').addEventListener('click',function(e){
  const tr=e.target.closest('tr[data-pnum]');
  if(!tr) return;
  // Don't intercept clicks on part-number spans, links, or buttons (they have their own handlers)
  if(e.target.closest('.part-number,.old-part-number,a,button')) return;
  xrefOpen(tr.dataset.pnum);
});

// ── TABLE KEYBOARD NAVIGATION ─────────────────────────────────────────────────
document.getElementById('content').addEventListener('keydown',function(e){
  const focused=document.activeElement;
  if(!focused) return;

  // Parts table row navigation (tr[data-pnum])
  if(focused.tagName==='TR'&&focused.dataset.pnum!==undefined){
    const table=focused.closest('table');
    if(table){
      const rows=[...table.querySelectorAll('tbody tr[data-pnum]')];
      const idx=rows.indexOf(focused);
      if(e.key==='ArrowDown'){
        e.preventDefault();
        if(idx<rows.length-1){rows[idx+1].focus();rows[idx+1].scrollIntoView({block:'nearest'});}
      } else if(e.key==='ArrowUp'){
        e.preventDefault();
        if(idx>0){rows[idx-1].focus();rows[idx-1].scrollIntoView({block:'nearest'});}
      } else if(e.key==='Enter'){
        e.preventDefault();
        xrefOpen(focused.dataset.pnum);
      }
      return;
    }
  }

  // Search group header navigation
  if(focused.classList&&focused.classList.contains('search-group-header')){
    const hdrs=[...document.querySelectorAll('.search-group-header')];
    const i=hdrs.indexOf(focused);
    if(e.key==='Enter'){
      e.preventDefault();
      focused.click();
    } else if(e.key==='ArrowDown'){
      e.preventDefault();
      if(i<hdrs.length-1){hdrs[i+1].focus();hdrs[i+1].scrollIntoView({block:'nearest'});}
    } else if(e.key==='ArrowUp'){
      e.preventDefault();
      if(i>0){hdrs[i-1].focus();hdrs[i-1].scrollIntoView({block:'nearest'});}
    }
  }
});

// ── GLOBAL KEY CAPTURE → BROWSE TREE ─────────────────────────────────────────
document.addEventListener('keydown',function(e){
  if(currentView!=='search') return;
  if(document.getElementById('gsearch').value.trim()) return;
  const active=document.activeElement;
  const tag=active?active.tagName.toLowerCase():'';
  if(['input','textarea','select'].includes(tag)) return;
  if(active&&active.isContentEditable) return;
  const browseTree=document.getElementById('browse-tree');
  if(browseTree&&browseTree.contains(active)) return;
  if(globalBrowseKeyHandler&&(
    /^\d$/.test(e.key)||
    ['ArrowDown','ArrowUp','ArrowLeft','ArrowRight','Enter','Escape'].includes(e.key)
  )){
    e.preventDefault();
    globalBrowseKeyHandler(e);
  }
});

// ── INIT ──────────────────────────────────────────────────────────────────────
buildBrowseTree();
setupBrowseKeyboard();
</script>
</body>
</html>"""

out = BASE + '/index.html'
with open(out,'w',encoding='utf-8') as f:
    f.write(HTML.replace('/*THEME_CSS*/', _theme_inject))
sz = os.path.getsize(out)
print(f"Written: {sz:,} bytes ({sz/1024/1024:.1f} MB)")
