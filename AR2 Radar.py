As='not found'
Ar='link expired'
Aq='forbidden'
Ap='Cache-Control'
Ao='replace'
An='/favicon.ico'
Am='tunnel_pid'
Al='tunnel_url'
Ak='cloudflared.exe'
AR='Access-Control-Allow-Origin'
AQ='HEAD'
AP='CREATE_NO_WINDOW'
AO='port'
AN='cloudflared'
AM='viewers'
AL='snap'
AK='data'
AD='text/plain'
AC='Content-Length'
AB='players'
AA='dist'
A9='Content-Type'
A8='ar2-radar'
A7='User-Agent'
A6=float
z='token'
y='me'
x='image'
w='bounds'
v=open
p='job'
o='at'
n=list
m=len
i='nt'
h='z'
g='y'
f='x'
e=getattr
c='error'
b='utf-8'
a='id'
X=round
W=dict
U='ok'
R='place'
P=''
N=str
M='name'
K=.0
J=isinstance
I=int
F=True
E=False
D=Exception
B=print
A=None
import argparse as At,json as L,math,os as T,re,secrets as AE,shutil as AS,socket,subprocess as O,sys,tempfile as Au,threading as j,time as H,urllib.request
from http.server import BaseHTTPRequestHandler as Av,ThreadingHTTPServer as Aw
from pathlib import Path as d
from urllib.parse import urlparse as AT,parse_qs as AU,quote as AV
AF=8770
Ax=1<<20
AG={'tlx':-7253.4,'tlz':-6080.2,'brx':6319.2,'brz':6184.}
AW=81089296768446
Ay={'tlx':-3580.5,'tlz':-3587.5,'brx':3586.5,'brz':3579.5}
AH=.28
k=1024,925
Az='ar2_map.png','ar2_map.jpg','map.png','radar_map.png','ar2_radar_map.png'
A_='https://api.github.com/repos/skirbe/AR2-Web-Radar/contents/maps?ref=main'
AX='https://raw.githubusercontent.com/skirbe/AR2-Web-Radar/main/maps/'
B0=['Halsey Snow.png','Kin Snow.png']
A0={AK:A,o:K}
B1=3e2
B2=36e2
B3="<!doctype html>\n<html lang='en'>\n<head>\n<meta charset='utf-8'>\n<meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'>\n<meta name='theme-color' content='#0a0e13'>\n<title>AR2 Radar</title>\n<style>\n:root{--plist-w:250px;--plist-gap:10px}\nhtml,body{margin:0;height:100%;background:#0a0e13;color:#e8eef5;font:13px/1.4 ui-sans-serif,system-ui,Segoe UI,Roboto,Arial,sans-serif;overflow:hidden;overscroll-behavior:none;-webkit-text-size-adjust:100%;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none}\ncanvas{position:fixed;inset:0;display:block;touch-action:none;cursor:grab}\ncanvas.dragging{cursor:grabbing}\nheader{position:fixed;top:calc(10px + env(safe-area-inset-top,0px));left:calc(10px + env(safe-area-inset-left,0px));right:calc(10px + env(safe-area-inset-right,0px));display:flex;gap:8px;flex-wrap:wrap;pointer-events:none;z-index:5;align-items:center}\nheader>*{pointer-events:auto}\n.pill{background:rgba(17,24,32,.92);border:1px solid #1f2a37;border-radius:10px;padding:6px 10px;display:flex;gap:8px;align-items:center;backdrop-filter:blur(6px)}\n.brand{font-weight:800;letter-spacing:.08em}\n.dot{width:9px;height:9px;border-radius:50%;background:#64748b;transition:background .15s}\n.dot.live{background:#34d399;box-shadow:0 0 8px #34d399}\n.dot.stale{background:#fbbf24;box-shadow:0 0 8px #fbbf24}\n.dim{color:#8aa0b6}\n.spacer{flex:1}\nbutton{background:#16202b;color:#e8eef5;border:1px solid #1f2a37;border-radius:8px;padding:5px 10px;cursor:pointer;font:inherit;touch-action:manipulation}\nbutton:hover{border-color:#33475e}\nbutton.on{background:#0e3a53;border-color:#1c6f96;color:#bde9ff}\n#tools{gap:6px;flex-wrap:wrap;justify-content:flex-end}\n#settings-wrap{position:relative;display:flex}\n#settings-menu{position:absolute;top:calc(100% + 8px);left:0;width:max-content;min-width:210px;max-width:min(280px,86vw);background:rgba(17,24,32,.97);border:1px solid #1f2a37;border-radius:10px;padding:10px;display:flex;flex-direction:column;gap:6px;backdrop-filter:blur(6px);max-height:70vh;overflow:auto;z-index:8}\n#settings-menu[hidden]{display:none}\n.s-row{display:flex;align-items:center;justify-content:space-between;gap:10px}\n.s-label{font-size:11px;letter-spacing:.12em;color:#8aa0b6;text-transform:uppercase}\n#map-select{background:#16202b;color:#e8eef5;border:1px solid #1f2a37;border-radius:6px;padding:4px 6px;font:inherit;max-width:130px}\n.s-col{display:flex;flex-direction:column;gap:4px}\n.s-check{display:flex;align-items:center;gap:6px;font-size:12px;color:#cbd5e1;cursor:pointer;padding:3px 0}\n.s-check.sub{margin-left:10px;font-size:11px;color:#8aa0b6}\n.s-filters{display:flex;flex-direction:column;gap:2px;margin-top:2px}\naside{position:fixed;top:58px;right:var(--plist-gap);bottom:10px;width:var(--plist-w);background:rgba(17,24,32,.92);border:1px solid #1f2a37;border-radius:12px;backdrop-filter:blur(6px);display:flex;flex-direction:column;overflow:hidden;z-index:4;transition:transform .22s ease;will-change:transform}\nbody.plist-collapsed aside{transform:translateX(calc(var(--plist-w) + var(--plist-gap) + 4px))}\n#plist-tab{position:fixed;top:50%;right:calc(var(--plist-w) + var(--plist-gap));transform:translateY(-50%);width:26px;height:72px;padding:0;display:flex;align-items:center;justify-content:center;font-size:16px;line-height:1;border-radius:10px 0 0 10px;border:1px solid #1f2a37;border-right:none;background:rgba(17,24,32,.92);color:#cbd5e1;z-index:5;transition:right .22s ease,background .15s}\n#plist-tab:hover{background:#16202b;color:#e8eef5}\nbody.plist-collapsed #plist-tab{right:0}\naside h2{margin:0;padding:9px 12px;font-size:11px;letter-spacing:.14em;color:#8aa0b6;border-bottom:1px solid #1f2a37;text-transform:uppercase;display:flex;justify-content:space-between}\n#list{overflow:auto;padding:6px;display:flex;flex-direction:column;gap:4px;-webkit-overflow-scrolling:touch}\n.row{display:flex;gap:8px;align-items:center;padding:5px 7px;border-radius:8px;cursor:pointer;border:1px solid transparent}\n.row:hover{background:#16202b;border-color:#1f2a37}\n.row.self{background:#0d2b3c;border-color:#15506b}\n.row.sel{background:#0e3a53;border-color:#1c6f96}\n.row.sel .nm{color:#bde9ff}\n.row .sd{width:9px;height:9px;border-radius:50%;flex:none}\n.row .nm{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}\n.row .nm small{display:block;color:#8aa0b6;font-size:11px;overflow:hidden;text-overflow:ellipsis}\n.row .ds{color:#8aa0b6;font-variant-numeric:tabular-nums}\n.empty{color:#8aa0b6;padding:10px 8px}\n#hint{position:fixed;left:calc(10px + env(safe-area-inset-left,0px));bottom:calc(10px + env(safe-area-inset-bottom,0px));color:#8aa0b6;font-size:11px;background:rgba(17,24,32,.92);border:1px solid #1f2a37;border-radius:8px;padding:4px 9px;z-index:5;max-width:calc(100vw - 40px)}\n#hint .mob{display:none}\n#toast{position:fixed;left:50%;bottom:44px;transform:translateX(-50%);background:#0d2b3c;border:1px solid #15506b;padding:8px 14px;border-radius:10px;opacity:0;transition:opacity .25s;pointer-events:none;z-index:9}\n#expired{position:fixed;inset:0;display:none;align-items:center;justify-content:center;flex-direction:column;background:rgba(10,14,19,.97);z-index:20;text-align:center}\n#expired h1{font-size:22px;margin:0 0 8px}\n#expired p{color:#8aa0b6;margin:0}\n@media(max-width:760px){\n  :root{--plist-w:min(250px,76vw);--plist-gap:0px}\n  header{gap:6px;top:calc(6px + env(safe-area-inset-top,0px));left:calc(6px + env(safe-area-inset-left,0px));right:calc(6px + env(safe-area-inset-right,0px))}\n  .spacer{display:none}\n  .pill{padding:5px 8px;gap:6px;border-radius:9px}\n  button{padding:8px 11px;min-height:38px;font-size:12.5px;border-radius:9px}\n  #tools{justify-content:flex-start}\n  #count{display:none}\n  #hint .desk{display:none}\n  #hint .mob{display:inline}\n  #hint{left:6px;right:6px;bottom:calc(6px + env(safe-area-inset-bottom,0px));text-align:center}\n  aside{top:0;bottom:0;border-radius:0;border-right:none;padding-top:env(safe-area-inset-top,0px);z-index:6}\n  #plist-tab{width:30px;height:84px;font-size:18px;z-index:7}\n  #settings-menu{max-height:62vh}\n  .row{padding:9px 8px}\n  .row .nm{font-size:13px}\n  .s-check{font-size:13px;padding:5px 0}\n}\n</style>\n</head>\n<body>\n<canvas id='cv'></canvas>\n<header>\n  <div class='pill brand'>AR2 RADAR</div>\n  <div class='pill'><span class='dot' id='dot'></span><span id='status'>waiting</span><span class='dim' id='age'></span></div>\n  <div class='pill' id='count'>no data</div>\n  <div class='pill' id='viewers' title='people watching this page'>viewers: 0</div>\n  <div class='spacer'></div>\n  <div class='pill' id='tools'>\n    <div id='settings-wrap'>\n      <button id='settings-btn' title='map / events / vehicles'>settings</button>\n      <div id='settings-menu' hidden>\n        <div class='s-row'>\n          <span class='s-label'>map</span>\n          <select id='map-select'></select>\n        </div>\n        <div class='s-col'>\n          <label class='s-check'><input type='checkbox' id='events-toggle'> events</label>\n          <div id='event-filters' class='s-filters'></div>\n        </div>\n        <label class='s-check'><input type='checkbox' id='vehicles-toggle'> vehicles</label>\n      </div>\n    </div>\n    <button id='zo' title='zoom out'>-</button>\n    <button id='zi' title='zoom in'>+</button>\n    <button id='follow' title='keep the view centred on you'>follow me</button>\n    <button id='fit' title='fit the whole map'>fit</button>\n    <button id='link' title='copy this page link'>copy link</button>\n  </div>\n</header>\n<button id='plist-tab' title='hide players' aria-label='toggle player list'>›</button>\n<aside id='plist'>\n  <h2><span>players</span><span class='dim' id='n'></span></h2>\n  <div id='list'><div class='empty'>no data yet...</div></div>\n</aside>\n<div id='hint'><span class='desk'>drag to pan / wheel to zoom / double-click = centre on you / f = follow / click a player = highlight</span><span class='mob'>drag to pan / pinch to zoom / tap a player = centre &amp; highlight</span></div>\n<div id='toast'></div>\n<div id='expired'><h1>link expired</h1><p>ask the host to send a new link</p></div>\n<script>\n'use strict';\nconst cv = document.getElementById('cv');\nconst ctx = cv.getContext('2d');\nlet CFG = null, IW = 1024, IH = 925, DPR = 1, W = 0, H = 0;\nlet scale = 1, ox = 0, oy = 0, follow = false;\nlet data = null, EXPIRED = false, pollTimer = 0;\nconst img = new Image();\nlet imgOk = false;\nlet CURBOUNDS = { tlx: -7253.4, tlz: -6080.2, brx: 6319.2, brz: 6184.0 };\nlet MAPS = [], CURMAP = null, LAST_PLACE = null;\nlet EVENTS = [], VEHICLES = [];\nlet SEL = '';\nlet SHOW_EVENTS = false, SHOW_VEHICLES = false;\nlet EVENT_FILTERS = {};\nconst EVENT_CATS = ['nato','soviet','civilian','police','christmas','the drying','halloween','easter','valentine','other'];\nconst EVENT_DEFAULTS = { nato: true, soviet: true, police: true, other: true };\n\nconst PLIST_KEY = 'ar2radar_plist';\nfunction isMobile() { return window.matchMedia('(max-width:760px)').matches; }\nfunction setPlistCollapsed(c) {\n  document.body.classList.toggle('plist-collapsed', !!c);\n  const t = document.getElementById('plist-tab');\n  if (t) {\n    t.textContent = c ? '\\u2039' : '\\u203a';\n    t.title = c ? 'show players' : 'hide players';\n  }\n}\nlet plistCollapsed;\ntry {\n  const savedP = localStorage.getItem(PLIST_KEY);\n  plistCollapsed = savedP === null ? isMobile() : savedP === '1';\n} catch (e) { plistCollapsed = isMobile(); }\nsetPlistCollapsed(plistCollapsed);\ndocument.getElementById('plist-tab').onclick = () => {\n  plistCollapsed = !plistCollapsed;\n  setPlistCollapsed(plistCollapsed);\n  try { localStorage.setItem(PLIST_KEY, plistCollapsed ? '1' : '0'); } catch (e) {}\n};\n\nconst TOKEN = new URLSearchParams(location.search).get('t') || '';\nlet CID = '';\ntry {\n  CID = localStorage.getItem('ar2radar_cid') || '';\n  if (!CID) {\n    CID = Math.random().toString(36).slice(2) + Math.random().toString(36).slice(2) + Date.now().toString(36);\n    localStorage.setItem('ar2radar_cid', CID);\n  }\n} catch (e) { CID = Math.random().toString(36).slice(2); }\n\nfunction apiUrl(p) {\n  const sep = p.indexOf('?') >= 0 ? '&' : '?';\n  return p + sep + 't=' + encodeURIComponent(TOKEN) + '&cid=' + encodeURIComponent(CID);\n}\nfunction showExpired() {\n  if (EXPIRED) return;\n  EXPIRED = true;\n  document.getElementById('expired').style.display = 'flex';\n  if (pollTimer) clearInterval(pollTimer);\n}\nfunction selectPlayer(name) {\n  SEL = name || '';\n  try {\n    if (SEL) localStorage.setItem('ar2radar_sel', SEL);\n    else localStorage.removeItem('ar2radar_sel');\n  } catch (e) {}\n}\nfunction saveEventFilters() {\n  try { localStorage.setItem('ar2radar_event_filters', JSON.stringify(EVENT_FILTERS)); } catch (e) {}\n}\nfunction loadSettings() {\n  try {\n    SHOW_EVENTS = localStorage.getItem('ar2radar_events') === '1';\n    SHOW_VEHICLES = localStorage.getItem('ar2radar_vehicles') === '1';\n    const raw = localStorage.getItem('ar2radar_event_filters');\n    if (raw) {\n      const obj = JSON.parse(raw);\n      for (const c of EVENT_CATS) EVENT_FILTERS[c] = !!obj[c];\n    }\n  } catch (e) {}\n  for (const c of EVENT_CATS) if (EVENT_FILTERS[c] === undefined) EVENT_FILTERS[c] = !!EVENT_DEFAULTS[c];\n}\nfunction buildEventFilters() {\n  const box = document.getElementById('event-filters');\n  box.textContent = '';\n  for (const c of EVENT_CATS) {\n    const lab = document.createElement('label');\n    lab.className = 's-check sub';\n    const cb = document.createElement('input');\n    cb.type = 'checkbox';\n    cb.checked = !!EVENT_FILTERS[c];\n    cb.onchange = () => { EVENT_FILTERS[c] = cb.checked; saveEventFilters(); };\n    lab.append(cb, document.createTextNode(c));\n    box.appendChild(lab);\n  }\n}\nfunction resize() {\n  DPR = Math.min(window.devicePixelRatio || 1, 2);\n  W = window.innerWidth; H = window.innerHeight;\n  cv.width = Math.round(W * DPR); cv.height = Math.round(H * DPR);\n  cv.style.width = W + 'px'; cv.style.height = H + 'px';\n  ctx.setTransform(DPR, 0, 0, DPR, 0, 0);\n}\nfunction fit() {\n  scale = Math.min(W / IW, H / IH) * 0.96;\n  ox = (W - IW * scale) / 2; oy = (H - IH * scale) / 2;\n}\nfunction fr(x, z) {\n  const b = CURBOUNDS;\n  return [(x - b.tlx) / (b.brx - b.tlx), (z - b.tlz) / (b.brz - b.tlz)];\n}\nfunction w2p(x, z) {\n  const f = fr(x, z);\n  return [ox + f[0] * IW * scale, oy + f[1] * IH * scale];\n}\nfunction centerOn(x, z, k) {\n  const f = fr(x, z);\n  if (k) scale = k;\n  ox = W / 2 - f[0] * IW * scale;\n  oy = H / 2 - f[1] * IH * scale;\n}\nfunction zoomAt(mx, my, f) {\n  ox = mx - (mx - ox) * f; oy = my - (my - oy) * f;\n  scale *= f;\n  if (scale < 0.05) scale = 0.05;\n}\nfunction hueOf(s) {\n  let h = 0;\n  for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0;\n  return h % 360;\n}\nfunction teamColor(t) {\n  return 'hsl(' + hueOf(String(t)) + ' 78% 60%)';\n}\nfunction nameColor(n) {\n  return 'hsl(' + hueOf(String(n)) + ' 82% 62%)';\n}\nfunction drawOne(p, hi) {\n  const s = w2p(p.x, p.z);\n  if (p.dead) ctx.globalAlpha = 0.4;\n  if (hi) {\n    ctx.beginPath(); ctx.arc(s[0], s[1], 7, 0, 6.2832);\n    ctx.fillStyle = '#34d399'; ctx.fill();\n    ctx.lineWidth = 2; ctx.strokeStyle = '#052e1f'; ctx.stroke();\n  } else {\n    ctx.beginPath(); ctx.arc(s[0], s[1], 4.5, 0, 6.2832);\n    ctx.fillStyle = p.team ? teamColor(p.team) : nameColor(p.name);\n    ctx.fill();\n    ctx.lineWidth = 1.5; ctx.strokeStyle = 'rgba(0,0,0,.75)'; ctx.stroke();\n  }\n  let label = p.name;\n  if (p.dist != null) label += '  ' + Math.round(p.dist) + 'm';\n  ctx.font = hi ? 'bold 12px sans-serif' : '11px sans-serif';\n  ctx.textAlign = 'center';\n  ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(0,0,0,.8)';\n  ctx.strokeText(label, s[0], s[1] - 9);\n  ctx.fillStyle = hi ? '#a7f3d0' : '#eef4fa';\n  ctx.fillText(label, s[0], s[1] - 9);\n  if (p.equipped) {\n    ctx.font = '10px sans-serif';\n    ctx.strokeText(p.equipped, s[0], s[1] + 15);\n    ctx.fillStyle = '#cbd5e1'; ctx.fillText(p.equipped, s[0], s[1] + 15);\n  }\n  ctx.globalAlpha = 1;\n}\nfunction drawEvent(e) {\n  const s = w2p(e.x, e.z);\n  ctx.beginPath(); ctx.arc(s[0], s[1], 5, 0, 6.2832);\n  ctx.fillStyle = '#fbbf24'; ctx.fill();\n  ctx.lineWidth = 1.5; ctx.strokeStyle = 'rgba(0,0,0,.7)'; ctx.stroke();\n  let label = e.name;\n  if (e.dist != null) label += '  ' + Math.round(e.dist) + 'm';\n  ctx.font = '10px sans-serif'; ctx.textAlign = 'center';\n  ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(0,0,0,.8)';\n  ctx.strokeText(label, s[0], s[1] - 9);\n  ctx.fillStyle = '#fde68a'; ctx.fillText(label, s[0], s[1] - 9);\n}\nfunction drawVehicle(v) {\n  const s = w2p(v.x, v.z);\n  ctx.fillStyle = '#38bdf8';\n  ctx.fillRect(s[0] - 4, s[1] - 4, 8, 8);\n  ctx.lineWidth = 1.5; ctx.strokeStyle = 'rgba(0,0,0,.75)'; ctx.strokeRect(s[0] - 4, s[1] - 4, 8, 8);\n  let label = v.name;\n  if (v.dist != null) label += '  ' + Math.round(v.dist) + 'm';\n  ctx.font = '10px sans-serif'; ctx.textAlign = 'center';\n  ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(0,0,0,.8)';\n  ctx.strokeText(label, s[0], s[1] - 9);\n  ctx.fillStyle = '#bae6fd'; ctx.fillText(label, s[0], s[1] - 9);\n}\nfunction drawWorld() {\n  if (SHOW_EVENTS) {\n    for (const e of EVENTS) {\n      if (EVENT_FILTERS[e.category] !== false) drawEvent(e);\n    }\n  }\n  if (SHOW_VEHICLES) {\n    for (const v of VEHICLES) drawVehicle(v);\n  }\n}\nfunction draw() {\n  ctx.clearRect(0, 0, W, H);\n  ctx.fillStyle = '#0a0e13'; ctx.fillRect(0, 0, W, H);\n  if (imgOk) {\n    ctx.drawImage(img, ox, oy, IW * scale, IH * scale);\n  } else {\n    ctx.fillStyle = '#0f1720'; ctx.fillRect(ox, oy, IW * scale, IH * scale);\n    ctx.strokeStyle = '#1f2a37'; ctx.strokeRect(ox, oy, IW * scale, IH * scale);\n    ctx.fillStyle = '#8aa0b6'; ctx.font = '14px sans-serif'; ctx.textAlign = 'center';\n    ctx.fillText('loading map...', W / 2, H / 2);\n  }\n  drawWorld();\n  if (data && data.players) {\n    for (const p of data.players) {\n      const hi = !!SEL && p.name === SEL;\n      if (!hi) drawOne(p, false);\n    }\n    for (const p of data.players) {\n      const hi = !!SEL && p.name === SEL;\n      if (hi) drawOne(p, true);\n    }\n  }\n}\nfunction loop() {\n  if (follow && data && data.me) centerOn(data.me.x, data.me.z);\n  draw();\n  requestAnimationFrame(loop);\n}\nfunction renderList() {\n  const el = document.getElementById('list');\n  const n = document.getElementById('n');\n  el.textContent = '';\n  if (!data || !data.players || !data.players.length) {\n    const d = document.createElement('div');\n    d.className = 'empty'; d.textContent = 'no data yet...';\n    el.appendChild(d); n.textContent = '';\n    return;\n  }\n  n.textContent = data.players.length;\n  for (const p of data.players) {\n    const row = document.createElement('div');\n    row.className = 'row' + (p.name === SEL ? ' sel' : '');\n    const d = document.createElement('span');\n    d.className = 'sd';\n    d.style.background = p.dead ? '#64748b' : (p.self ? '#34d399' : (p.team ? teamColor(p.team) : nameColor(p.name)));\n    const nm = document.createElement('span');\n    nm.className = 'nm'; nm.textContent = p.name;\n    if (p.equipped) {\n      const sm = document.createElement('small');\n      sm.textContent = p.equipped; nm.appendChild(sm);\n    }\n    const ds = document.createElement('span');\n    ds.className = 'ds';\n    ds.textContent = p.dist != null ? Math.round(p.dist) + 'm' : '';\n    row.append(d, nm, ds);\n    row.setAttribute('data-name', p.name);\n    el.appendChild(row);\n  }\n}\nasync function poll() {\n  if (EXPIRED) return;\n  try {\n    const r = await fetch(apiUrl('/api/players?sel=' + encodeURIComponent(SEL)), { cache: 'no-store' });\n    if (r.status === 403) { showExpired(); return; }\n    if (!r.ok) throw 0;\n    const j = await r.json();\n    const dot = document.getElementById('dot');\n    const st = document.getElementById('status');\n    const ag = document.getElementById('age');\n    const ct = document.getElementById('count');\n    document.getElementById('viewers').textContent = 'viewers: ' + (j.viewers != null ? j.viewers : 0);\n    if (j.has_data) {\n      data = j;\n      EVENTS = j.events || [];\n      VEHICLES = j.vehicles || [];\n      if (j.place != null && j.place !== LAST_PLACE) {\n        LAST_PLACE = j.place;\n        autoMapForPlace(j.place);\n      }\n      dot.className = 'dot ' + (j.age < 2 ? 'live' : (j.age < 15 ? 'stale' : ''));\n      st.textContent = j.age < 2 ? 'live' : (j.age < 15 ? 'stale' : 'offline');\n      ag.textContent = j.age < 10 ? j.age.toFixed(1) + 's ago' : Math.round(j.age) + 's ago';\n      ct.textContent = j.players.length + ' players';\n    } else {\n      data = null;\n      EVENTS = [];\n      VEHICLES = [];\n      dot.className = 'dot';\n      st.textContent = 'waiting for game';\n      ag.textContent = '';\n      ct.textContent = 'no data';\n    }\n    renderList();\n  } catch (e) {\n    if (EXPIRED) return;\n    document.getElementById('dot').className = 'dot';\n    document.getElementById('status').textContent = 'server unreachable';\n  }\n}\ndocument.getElementById('list').addEventListener('pointerdown', (e) => {\n  const row = e.target && e.target.closest ? e.target.closest('.row') : null;\n  if (!row) return;\n  const name = row.getAttribute('data-name') || '';\n  const p = data && data.players ? data.players.find(x => x.name === name) : null;\n  if (!p) return;\n  follow = false;\n  document.getElementById('follow').classList.remove('on');\n  centerOn(p.x, p.z, Math.max(scale, W / IW * 2));\n  selectPlayer(SEL === p.name ? '' : p.name);\n  renderList();\n  poll();\n  if (isMobile() && !document.body.classList.contains('plist-collapsed')) {\n    plistCollapsed = true;\n    setPlistCollapsed(true);\n    try { localStorage.setItem(PLIST_KEY, '1'); } catch (err) {}\n  }\n});\nlet drag = null;\nconst pointers = new Map();\nlet pinch = null;\nfunction closeMenus() {\n  follow = false;\n  document.getElementById('follow').classList.remove('on');\n  const sm = document.getElementById('settings-menu');\n  if (sm) sm.hidden = true;\n  const sb = document.getElementById('settings-btn');\n  if (sb) sb.classList.remove('on');\n}\ncv.addEventListener('pointerdown', (e) => {\n  pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });\n  try { cv.setPointerCapture(e.pointerId); } catch (err) {}\n  closeMenus();\n  if (pointers.size === 1) {\n    drag = { x: e.clientX, y: e.clientY, ox: ox, oy: oy };\n    pinch = null;\n    cv.classList.add('dragging');\n  } else if (pointers.size === 2) {\n    const pts = Array.from(pointers.values());\n    const a = pts[0], b = pts[1];\n    pinch = {\n      d: Math.max(1, Math.hypot(a.x - b.x, a.y - b.y)),\n      cx: (a.x + b.x) / 2, cy: (a.y + b.y) / 2,\n      scale: scale, ox: ox, oy: oy,\n    };\n    drag = null;\n    cv.classList.remove('dragging');\n  }\n});\ncv.addEventListener('pointermove', (e) => {\n  if (!pointers.has(e.pointerId)) return;\n  pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });\n  if (pinch && pointers.size >= 2) {\n    const pts = Array.from(pointers.values());\n    const a = pts[0], b = pts[1];\n    const d = Math.max(1, Math.hypot(a.x - b.x, a.y - b.y));\n    const cx = (a.x + b.x) / 2, cy = (a.y + b.y) / 2;\n    let ns = pinch.scale * (d / pinch.d);\n    if (ns < 0.05) ns = 0.05;\n    if (ns > 60) ns = 60;\n    const f = ns / pinch.scale;\n    ox = cx - (pinch.cx - pinch.ox) * f;\n    oy = cy - (pinch.cy - pinch.oy) * f;\n    scale = ns;\n    return;\n  }\n  if (!drag) return;\n  ox = drag.ox + (e.clientX - drag.x);\n  oy = drag.oy + (e.clientY - drag.y);\n});\nfunction onPointerEnd(e) {\n  pointers.delete(e.pointerId);\n  if (pinch && pointers.size < 2) pinch = null;\n  if (pointers.size === 1) {\n    const p = pointers.values().next().value;\n    drag = { x: p.x, y: p.y, ox: ox, oy: oy };\n  } else if (pointers.size === 0) {\n    drag = null;\n    cv.classList.remove('dragging');\n  }\n}\ncv.addEventListener('pointerup', onPointerEnd);\ncv.addEventListener('pointercancel', onPointerEnd);\ncv.addEventListener('contextmenu', (e) => e.preventDefault());\ncv.addEventListener('wheel', (e) => {\n  e.preventDefault();\n  let f = Math.pow(1.0015, -e.deltaY);\n  if (f < 0.5) f = 0.5;\n  if (f > 2) f = 2;\n  zoomAt(e.clientX, e.clientY, f);\n}, { passive: false });\ncv.addEventListener('dblclick', () => {\n  if (data && data.me) {\n    follow = false;\n    document.getElementById('follow').classList.remove('on');\n    centerOn(data.me.x, data.me.z);\n  }\n});\nfunction toast(t) {\n  const el = document.getElementById('toast');\n  el.textContent = t;\n  el.style.opacity = 1;\n  clearTimeout(toast._t);\n  toast._t = setTimeout(() => { el.style.opacity = 0; }, 1600);\n}\ndocument.getElementById('zo').onclick = () => zoomAt(W / 2, H / 2, 1 / 1.25);\ndocument.getElementById('zi').onclick = () => zoomAt(W / 2, H / 2, 1.25);\ndocument.getElementById('fit').onclick = () => {\n  follow = false;\n  document.getElementById('follow').classList.remove('on');\n  fit();\n};\ndocument.getElementById('follow').onclick = function () {\n  follow = !follow;\n  this.classList.toggle('on', follow);\n};\ndocument.getElementById('link').onclick = () => {\n  const u = location.href;\n  if (navigator.clipboard) {\n    navigator.clipboard.writeText(u).then(() => toast('link copied'), () => toast(u));\n  } else {\n    toast(u);\n  }\n};\ndocument.getElementById('settings-btn').onclick = function () {\n  const menu = document.getElementById('settings-menu');\n  const open = menu.hidden;\n  menu.hidden = !open;\n  this.classList.toggle('on', open);\n  if (open && isMobile() && !document.body.classList.contains('plist-collapsed')) {\n    plistCollapsed = true;\n    setPlistCollapsed(true);\n    try { localStorage.setItem(PLIST_KEY, '1'); } catch (e) {}\n  }\n};\nwindow.addEventListener('keydown', (e) => {\n  if (e.target && /INPUT|TEXTAREA/.test(e.target.tagName)) return;\n  if (e.key === 'f' || e.key === 'F') document.getElementById('follow').click();\n  else if (e.key === '0') document.getElementById('fit').click();\n  else if (e.key === '+' || e.key === '=') document.getElementById('zi').click();\n  else if (e.key === '-') document.getElementById('zo').click();\n});\nwindow.addEventListener('resize', () => { resize(); });\nfunction autoMapForPlace(place) {\n  const pid = Number(place);\n  if (!pid || !MAPS || !MAPS.length) return;\n  let match = MAPS.find(m => m.place != null && Number(m.place) === pid);\n  if (!match && CFG && CFG.kin_place && pid === Number(CFG.kin_place)) {\n    match = MAPS.find(m => /kin/i.test(m.id) || /kin/i.test(m.name));\n  }\n  if (!match) {\n    // Anything that is not the Kin map uses the Halsey map.\n    match = MAPS.find(m => /halsey/i.test(m.id) || /halsey/i.test(m.name)) || MAPS[0];\n  }\n  if (!match) return;\n  if (CURMAP && CURMAP.id === match.id) return;\n  setMap(match.id);\n}\nfunction setMap(id) {\n  const m = MAPS.find(x => x.id === id) || MAPS[0];\n  if (!m) return;\n  CURMAP = m;\n  if (m.bounds) CURBOUNDS = m.bounds;\n  IW = (m.image && m.image[0]) || IW;\n  IH = (m.image && m.image[1]) || IH;\n  try { localStorage.setItem('ar2radar_map', m.id); } catch (e) {}\n  const sel = document.getElementById('map-select');\n  if (sel) sel.value = m.id;\n  imgOk = false;\n  img.onload = () => {\n    imgOk = true;\n    if (img.naturalWidth > 0 && img.naturalHeight > 0) { IW = img.naturalWidth; IH = img.naturalHeight; }\n    fit();\n  };\n  img.onerror = () => { imgOk = false; };\n  img.src = apiUrl('/map.png?m=' + encodeURIComponent(m.id)) + '&x=' + Date.now();\n}\n(async function () {\n  try {\n    const r = await fetch(apiUrl('/api/config'));\n    if (r.status === 403) { showExpired(); return; }\n    CFG = await r.json();\n  } catch (e) { CFG = null; }\n  if (!CFG || !CFG.bounds) CFG = { bounds: { tlx: -7253.4, tlz: -6080.2, brx: 6319.2, brz: 6184.0 }, image: [1024, 925], maps: [] };\n  CURBOUNDS = CFG.bounds || CURBOUNDS;\n  MAPS = (CFG.maps && CFG.maps.length) ? CFG.maps : [{ id: 'default', name: 'Default', bounds: CFG.bounds, image: CFG.image }];\n  const sel = document.getElementById('map-select');\n  sel.textContent = '';\n  for (const m of MAPS) {\n    const o = document.createElement('option');\n    o.value = m.id; o.textContent = m.name; sel.appendChild(o);\n  }\n  let saved = '';\n  try { saved = localStorage.getItem('ar2radar_map') || ''; } catch (e) {}\n  const pick = MAPS.find(x => x.id === saved) || MAPS.find(x => x.id === CFG.default_map) || MAPS[0];\n  sel.onchange = () => { setMap(sel.value); };\n  loadSettings();\n  const et = document.getElementById('events-toggle');\n  const vt = document.getElementById('vehicles-toggle');\n  et.checked = SHOW_EVENTS;\n  vt.checked = SHOW_VEHICLES;\n  et.onchange = function () {\n    SHOW_EVENTS = this.checked;\n    try { localStorage.setItem('ar2radar_events', SHOW_EVENTS ? '1' : '0'); } catch (e) {}\n  };\n  vt.onchange = function () {\n    SHOW_VEHICLES = this.checked;\n    try { localStorage.setItem('ar2radar_vehicles', SHOW_VEHICLES ? '1' : '0'); } catch (e) {}\n  };\n  buildEventFilters();\n  resize();\n  setMap(pick.id);\n  if (CFG.place != null) autoMapForPlace(CFG.place);\n  poll(); pollTimer = setInterval(poll, 250);\n  requestAnimationFrame(loop);\n})();\n</script>\n</body>\n</html>\n"
B4="<!doctype html>\n<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>\n<title>AR2 Radar</title>\n<style>body{background:#0a0e13;color:#e8eef5;font:15px/1.5 ui-sans-serif,system-ui,Segoe UI,Roboto,Arial,sans-serif;display:flex;align-items:center;justify-content:center;height:100vh;margin:0;text-align:center}\nh1{font-size:22px;margin:0 0 8px}p{color:#8aa0b6;margin:0}</style></head>\n<body><div><h1>link expired</h1><p>ask the host to send a new link</p></div></body></html>"
S=j.Lock()
Y={AL:A,o:K,R:A,p:A}
q={}
B5=6.
Q=AE.token_urlsafe(6)
r=AF
A1=A
AY=k
G=A
A2=A
l=K
s=E
t=K
AZ=2700
C=0
Aa=d(__file__).resolve().parent
A3=Aa/'radar_state.json'
Ab={}
Ac={}
def B6(addr):return addr in('127.0.0.1','::1','::ffff:127.0.0.1')
def u(qs,key):A=qs.get(key);return A[0]if A else P
def B7(cid,ip):
	A=(cid or ip)[:64]
	with S:q[A]=H.time()
def AI():
	A=H.time()
	with S:
		for B in[B for(B,C)in q.items()if A-C>B5]:del q[B]
		return m(q)
def B8(data):
	G='big';B=data
	try:
		if m(B)>=24 and B[:4]==bytes([137,80,78,71]):
			C=I.from_bytes(B[16:20],G);E=I.from_bytes(B[20:24],G)
			if C>0 and E>0:return C,E
		if B[:2]==bytes([255,216]):
			A=2;J=m(B)
			while A<J-9:
				if B[A]!=255:A+=1;continue
				F=B[A+1]
				if F==255:A+=1;continue
				if F in(192,193,194):
					E=I.from_bytes(B[A+5:A+7],G);C=I.from_bytes(B[A+7:A+9],G)
					if C>0 and E>0:return C,E
				if F in(216,217)or 208<=F<=215 or F==1:A+=2;continue
				H=I.from_bytes(B[A+2:A+4],G)
				if H<2:break
				A+=2+H
	except D:0
def B9(path):
	F=path
	try:C=T.stat(F)
	except OSError:return k
	G=N(F)
	with S:
		E=Ac.get(G)
		if E and E[0]==C.st_mtime_ns and E[1]==C.st_size:return E[2]
	B=A
	try:
		with v(F,'rb')as H:I=H.read(2000000)
		B=B8(I)
	except D:0
	B=B or k
	with S:Ac[G]=C.st_mtime_ns,C.st_size,B
	return B
def BA(mid):return mid.replace('_',' ').replace('-',' ').title()
def Ad(fname,url):B=fname.rsplit('.',1)[0];C='kin'in B.lower();return{a:B,M:BA(B),'url':url,w:Ay if C else AG,R:AW if C else A,x:n(k)}
def AJ():
	I=H.time()
	with S:K=A0[AK];N=A0[o]
	if K is not A and I-N<B1:return K
	C=[]
	try:
		O=urllib.request.Request(A_,headers={A7:A8})
		with urllib.request.urlopen(O,timeout=15)as Q:R=L.loads(Q.read().decode(b))
		for E in R:
			if not J(E,W)or E.get('type')!='file':continue
			F=E.get(M)or P;G=F.lower()
			if not(G.endswith('.png')or G.endswith('.jpg')or G.endswith('.jpeg')):continue
			T=E.get('download_url')or AX+AV(F);C.append(Ad(F,T))
	except D as U:B('map list fetch failed: %s'%U)
	if not C:C=[Ad(A,AX+AV(A))for A in B0]
	with S:A0[AK]=C;A0[o]=I
	return C
def BB(map_id):
	for A in AJ():
		if A[a]==map_id:return A
def BC(url):
	L='image/png';E=url;J=H.time()
	with S:F=Ab.get(E)
	if F and J-F[0]<B2:return F[1],F[2]
	try:
		M=urllib.request.Request(E,headers={A7:A8})
		with urllib.request.urlopen(M,timeout=60)as K:G=K.read();C=K.headers.get(A9)or L
		if not G:return A,A
		I=(C+' '+E).lower()
		if'png'in I:C=L
		elif'jpeg'in I or'jpg'in I:C='image/jpeg'
		with S:Ab[E]=J,G,C
		return G,C
	except D as N:B('map image fetch failed: %s'%N);return A,A
def Z(v):
	if J(v,bool):return
	if J(v,(I,A6)):
		A=A6(v)
		if A!=A or A in(A6('inf'),A6('-inf')):return
		return A
def Ae(ref):
	B=ref
	if J(B,W):C=Z(B.get(f));D=Z(B.get(g));E=Z(B.get(h))
	else:C=D=E=A
	if C is A:C=K
	if D is A:D=K
	if E is A:E=K
	return C,D,E
def Af(p,ref):
	J='dead';I='health';H='equipped';G='team';C=Z(p.get(f));B=Z(p.get(g));D=Z(p.get(h))
	if C is A or D is A:return
	if B is A:B=K
	E={M:N(p.get(M)or'?'),f:X(C,1),g:X(B,1),h:X(D,1),G:p.get(G),H:p.get(H),I:p.get(I),J:bool(p.get(J))};L,O,P=Ae(ref);F=B-O;Q=math.sqrt((C-L)**2+F*F+(D-P)**2)*AH;E[AA]=X(Q,1);return E
def Ag(e,ref):
	G='category';C=Z(e.get(f));B=Z(e.get(g));D=Z(e.get(h))
	if C is A or D is A:return
	if B is A:B=K
	E={M:N(e.get(M)or e.get('label')or'?'),G:N(e.get(G)or'other'),f:X(C,1),g:X(B,1),h:X(D,1)};H,I,J=Ae(ref);F=B-I;L=math.sqrt((C-H)**2+F*F+(D-J)**2)*AH;E[AA]=X(L,1);return E
def BD(snap,sel_name):
	C=sel_name;B=snap
	if not C:return{f:K,g:K,h:K}
	D=B.get(y)if J(B.get(y),W)else A
	if D and N(D.get(M)or P)==C:return D
	F=B.get(AB)
	if J(F,n):
		for E in F:
			if J(E,W)and N(E.get(M)or P)==C:return E
	return{f:K,g:K,h:K}
def BE(sel_name=P):
	h='self';g='age';f='has_data';V='vehicles';T='events'
	with S:B=Y[AL];Z=Y[o];i=Y[R];j=Y[p]
	k=H.time()
	if not B:return{U:F,f:E,g:A,AB:[],T:[],V:[],AM:AI()}
	l=max(K,k-Z);I=BD(B,sel_name);a=B.get(y)if J(B.get(y),W)else A;D=[];L=A
	if a:
		N=Af(a,I)
		if N:N[h]=F;L=N;D.append(N)
	O=set()
	if L:O.add(L[M])
	b=B.get(AB)
	if J(b,n):
		for Q in b:
			if not J(Q,W):continue
			q=Q.get(M)
			if q in O:continue
			C=Af(Q,I)
			if not C:continue
			C[h]=E;O.add(C[M]);D.append(C)
	D.sort(key=lambda r:(r.get(AA)if r.get(AA)is not A else 1e12,r.get(M)or P));c=[]
	for C in B.get(T)or[]:
		if J(C,W):
			G=Ag(C,I)
			if G:c.append(G)
	d=[]
	for e in B.get(V)or[]:
		if J(e,W):
			G=Ag(e,I)
			if G:d.append(G)
	return{U:F,f:F,g:X(l,3),'received':X(Z,3),'count':m(D),y:L,R:i,p:j,AM:AI(),AB:D,T:c,V:d}
def BF():
	A=AS.which(AN)
	if A:return A
	C=d(__file__).resolve().parent;D=Ak if T.name==i else AN;B=C/D
	if B.is_file():return N(B)
def BG():
	if T.name!=i:return
	C=d(__file__).resolve().parent;A=C/Ak;E='https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe'
	try:
		B('downloading cloudflared (one time, ~35 MB)...');F=urllib.request.Request(E,headers={A7:A8})
		with urllib.request.urlopen(F,timeout=120)as G,v(A,'wb')as H:AS.copyfileobj(G,H)
		return N(A)
	except D as I:
		B('could not download cloudflared: %s'%I)
		try:A.unlink()
		except D:0
		return
def BH():
	try:
		with v(A3,'r',encoding=b)as B:A=L.load(B)
		return A if J(A,W)else{}
	except D:return{}
def V():
	try:
		with S:E={z:Q,Al:G or P,Am:I(C or 0),AO:I(r)}
		A=A3.with_name(A3.name+'.tmp')
		with v(A,'w',encoding=b)as F:L.dump(E,F)
		T.replace(A,A3)
	except D as H:B('could not save state: %s'%H)
def A4(pid):
	A=pid
	try:A=I(A or 0)
	except D:return E
	if A<=0:return E
	try:
		if T.name==i:B=e(O,AP,0);C=O.run(['tasklist','/FI','PID eq %d'%A,'/FO','CSV','/NH'],capture_output=F,text=F,creationflags=B).stdout.lower();return AN in C
		T.kill(A,0);return F
	except D:return E
def A5(pid):
	A=pid
	try:A=I(A or 0)
	except D:return
	if A<=0:return
	try:
		if T.name==i:B=e(O,AP,0);O.run(['taskkill','/PID',N(A),'/F'],capture_output=F,creationflags=B)
		else:T.kill(A,15)
	except D:0
def BI(url):
	try:
		C=url.split('//',1)[1].rstrip('/');G=urllib.request.Request('https://'+C+An,method=AQ,headers={A7:A8})
		with urllib.request.urlopen(G,timeout=6)as H:return 200<=e(H,'status',200)<400
	except D as K:
		B=e(K,'code',A)
		if J(B,I)and 200<=B<400:return F
		return E
def Ah(port):
	global G,A2,l,s,C
	if H.time()<t:return E
	s=E
	if C:A5(C)
	K=A2
	if K is not A and K.poll()is A:
		try:K.terminate()
		except D:0
	G=A;C=0;A2=A;l=H.time();V();M=BF()or BG()
	if not M:return E
	R=d(Au.gettempdir())
	for W in n(R.glob('ar2radar-cloudflared-*.log'))+n(Aa.glob('cloudflared-*.log')):
		try:W.unlink()
		except D:0
	Q=R/('ar2radar-cloudflared-%d.log'%I(H.time()*1000))
	try:
		if T.name==i:S=e(O,AP,0)|e(O,'DETACHED_PROCESS',0)|e(O,'CREATE_NEW_PROCESS_GROUP',0)
		else:S=0
		J=O.Popen([M,'tunnel','--url','http://127.0.0.1:%d'%port,'--no-autoupdate','--protocol','http2','--logfile',N(Q)],stdin=O.DEVNULL,stdout=O.DEVNULL,stderr=O.DEVNULL,creationflags=S,start_new_session=T.name!=i)
	except D as X:B('tunnel failed to start: %s'%X);return E
	A2=J;C=J.pid;V();L=J.pid;Z=re.compile('https://[a-zA-Z0-9-]+\\.trycloudflare\\.com')
	def U(url):
		global G
		if C!=L or J.poll()is not A:return
		G=url;V()
	def a(url):
		H.sleep(8)
		if C==L and G is A:U(url)
	def Y():
		Y='cloudflared: %s';global G,s,t,C;K=A;M=0;O=P;R=E
		while C==L and not R:
			try:
				if Q.is_file():
					T=Q.stat().st_size
					if T<M:M=0
					if T>M:
						with v(Q,'rb')as S:S.seek(M);d=S.read();M=S.tell()
						O+=d.decode(b,Ao);W=O.split('\n');O=W.pop()
						for e in W:
							I=e.rstrip('\r');N=I.lower()
							if'err'in N or'failed'in N or c in N:B(Y%I.strip())
							if'429'in I or'too many'in N or'rate limit'in N:s=F;t=H.time()+AZ;B('cloudflared: rate limited by Cloudflare (429) - cooling down for %d minutes'%(AZ//60));B('cloudflared: leaving the server running; a link will appear when the cooldown ends');G=A;C=0;V();A5(L);R=F;break
							if K is A:
								X=Z.search(I)
								if X:K=X.group(0);B(Y%I.strip());j.Thread(target=a,args=(K,),daemon=F).start()
							if K and('Registered tunnel connection'in I or'Connection registered'in I):U(K);K=A
				if J.poll()is not A:break
			except D:0
			H.sleep(.2)
		if not R and C==L:G=A;C=0;V()
	j.Thread(target=Y,daemon=F).start();f=H.time()+60
	while G is A and H.time()<f:
		if J.poll()is not A:break
		H.sleep(.1)
	return G is not A
def BN(text):
	A=text
	try:
		if T.name==i:O.run(['clip'],input=A,text=F,check=E)
		elif sys.platform=='darwin':O.run(['pbcopy'],input=A.encode(b),check=E)
		else:O.run(['xclip','-selection','clipboard'],input=A.encode(b),check=E)
		return F
	except D:return E
def Ai():
	if G:return G.rstrip('/')+'/?t='+Q
	return P
def Aj():return{U:F,'link':Ai(),z:Q,AM:AI(),AO:r}
class BJ(Aw):
	daemon_threads=F
	def handle_error(E,request,client_address):
		import sys as C;B=C.exc_info()[1]
		if J(B,(ConnectionError,BrokenPipeError,ConnectionAbortedError,ConnectionResetError,TimeoutError,socket.timeout)):return
		D=type(B).__name__ if B is not A else P
		if D in('ConnectionResetError','BrokenPipeError','ConnectionAbortedError','ConnectionError','TimeoutError'):return
		super().handle_error(request,client_address)
class BK(Av):
	protocol_version='HTTP/1.1';server_version='AR2Radar'
	def log_message(A,fmt,*B):0
	def _send(A,code,body=b'',ctype='application/json'):
		B=body
		if J(B,N):B=B.encode(b)
		A.send_response(code);A.send_header(A9,ctype);A.send_header(AC,N(m(B)));A.send_header(AR,'*');A.send_header(Ap,'no-store');A.end_headers()
		if A.command!=AQ and B:
			try:A.wfile.write(B)
			except D:0
	def _local(A):
		if A.headers.get('CF-Connecting-IP')or A.headers.get('X-Forwarded-For'):return E
		return B6(A.client_address[0])
	def do_OPTIONS(A):A.send_response(204);A.send_header(AR,'*');A.send_header('Access-Control-Allow-Methods','GET, POST, OPTIONS');A.send_header('Access-Control-Allow-Headers',A9);A.send_header(AC,'0');A.end_headers()
	def do_HEAD(A):A.do_GET()
	def do_GET(B):
		g='/api/config';f='/api/players';e='text/html; charset=utf-8';K='halsey';Z=AT(B.path);H=Z.path;J=AU(Z.query);O=u(J,'t');S=B._local()
		if H in('/','/index.html'):
			if not(S or O==Q):B._send(403,B4,e);return
			B._send(200,B3,e);return
		if H=='/api/link':
			if not(S or O==Q):B._send(403,L.dumps({U:E,c:Aq}));return
			B._send(200,L.dumps(Aj()));return
		if H in(f,g,'/map.png','/map.jpg'):
			if not(S or O==Q):B._send(403,L.dumps({U:E,c:Ar}));return
			if H==f:B7(u(J,'cid'),B.client_address[0]);h=u(J,'sel');B._send(200,L.dumps(BE(h)));return
			if H==g:
				F=AJ();b=[]
				for C in F:b.append({a:C[a],M:C[M],w:C.get(w,AG),R:C.get(R),x:n(C.get(x)or k)})
				T=Y[R]
				try:V=I(T)if T is not A else 0
				except D:V=0
				G=A
				for C in F:
					if V and C.get(R)is not A and I(C[R])==V:G=C;break
				if G is A:
					for C in F:
						if K in C[a].lower()or K in C[M].lower():G=C;break
				if G is A:G=F[0]if F else{}
				d=G.get(x)or k;i={w:G.get(w,AG),x:[d[0],d[1]],'studs_to_meters':AH,'has_map':bool(F),'maps':b,'default_map':G.get(a,P),R:T,'kin_place':AW};B._send(200,L.dumps(i));return
			W=u(J,'m');F=AJ()
			if not W and F:W=next((A[a]for A in F if K in A[a].lower()or K in A[M].lower()),F[0][a])
			C=BB(W)
			if not C:B._send(404,'map image not found',AD);return
			X,j=BC(C['url'])
			if X is A:B._send(502,'map image fetch failed',AD);return
			B.send_response(200);B.send_header(A9,j);B.send_header(AC,N(m(X)));B.send_header(AR,'*');B.send_header(Ap,'max-age=300');B.end_headers()
			if B.command!=AQ:
				try:B.wfile.write(X)
				except D:0
			return
		if H==An:B._send(204,b'','image/x-icon');return
		B._send(404,As,AD)
	def do_POST(A):
		G=AT(A.path);K=G.path;O=AU(G.query);P=u(O,'t');M=A._local()
		if K=='/api/rotate':
			if not M:A._send(403,L.dumps({U:E,c:Aq}));return
			global Q
			with S:Q=AE.token_urlsafe(6);q.clear()
			V();A._send(200,L.dumps(Aj()));return
		if K!='/update':A._send(404,As,AD);return
		if not(M or P==Q):A._send(403,L.dumps({U:E,c:Ar}));return
		try:C=I(A.headers.get(AC)or 0)
		except ValueError:C=0
		if C<=0 or C>Ax:A._send(413,L.dumps({U:E,c:'bad length'}));return
		T=A.rfile.read(C)
		try:B=L.loads(T.decode(b,Ao))
		except D as X:A._send(400,L.dumps({U:E,c:'bad json: '+N(X)}));return
		if not J(B,W):A._send(400,L.dumps({U:E,c:'expected object'}));return
		with S:
			Y[AL]=B;Y[o]=H.time()
			if R in B:Y[R]=B.get(R)
			if p in B:Y[p]=B.get(p)
		A._send(200,L.dumps({U:F}))
def BL(explicit):
	C=explicit
	if C:B=d(C).expanduser();return B if B.is_file()else A
	D=d(__file__).resolve().parent;E=[D,d.cwd()]
	for F in Az:
		for G in E:
			B=G/F
			if B.is_file():return B
def BM():
	W='----------------------------------------------';global A1,AY,r,Q,G,C,l;R=At.ArgumentParser(description='AR2 Radar server - live 2D player map for Apocalypse Rising 2');R.add_argument('--host',default='0.0.0.0',help='bind address (default 0.0.0.0 - visible on your LAN)');R.add_argument('--port',type=I,default=AF,help='port (default %d)'%AF);R.add_argument('--map',default=A,help='path to the AR2 map image (png/jpg)');L=R.parse_args();r=L.port;A1=BL(L.map)
	if A1:AY=B9(A1)
	try:S=BJ((L.host,L.port),BK)
	except OSError as X:B('ERROR: could not bind %s:%d - %s'%(L.host,L.port,X));B('Try a different port:  python ar2_radar_server.py --port 9000');return 1
	S.daemon_threads=F;M=BH()
	if J(M.get(z),N)and M.get(z):Q=M[z]
	else:Q=AE.token_urlsafe(6)
	T=M.get(Al)or P
	try:O=I(M.get(Am)or 0)
	except D:O=0
	try:U=I(M.get(AO)or 0)
	except D:U=0
	if T and U==r and A4(O):G=T;C=O;l=H.time()
	else:
		if O and A4(O):A5(O)
		G=A;C=0
	V()
	if not G:j.Thread(target=Ah,args=(L.port,),daemon=F).start()
	def Y():
		global G,C,l;E=0;J=K
		while F:
			H.sleep(5)
			if H.time()<t:E=0;continue
			if G:
				if C and not A4(C):B('cloudflared exited - tunnel lost');G=A;C=0;V();E=0;continue
				I=H.time()
				if I-l>45 and I-J>10:
					J=I
					if BI(G):E=0
					else:
						E+=1
						if E>=3:
							B('tunnel health check failed - starting a new tunnel');E=0;G=A
							if C:A5(C);C=0
							V()
				continue
			if C and not A4(C):C=0;V()
			if C==0:
				try:Ah(L.port)
				except D as M:B('tunnel start failed: %s'%M)
	j.Thread(target=Y,daemon=F).start()
	def Z():
		C=A;D=E
		while F:
			if s and not D:D=F;L=max(0,I(t-H.time()));B('Waiting for Cloudflare rate limit to clear (~%d min left)...'%max(1,L//60))
			J=G;K=J,Q
			if J and K!=C:C=K;B(P);B('PUBLIC LINK (send this to friends):  %s'%Ai());B(P)
			H.sleep(1)
	j.Thread(target=Z,daemon=F).start();B('AR2 Radar Server');B(W);B('Server Loaded')
	if G:B('Reusing existing tunnel (same link as before)')
	else:B('Waiting for cloudflared tunnel link...')
	B('Maps: GitHub (skirbe/AR2-Web-Radar/maps)');B('Now Load Ar2 Radar in Matcha');B(W)
	try:S.serve_forever()
	except KeyboardInterrupt:B('\nbye')
	finally:S.server_close()
	return 0
if __name__=='__main__':sys.exit(BM())