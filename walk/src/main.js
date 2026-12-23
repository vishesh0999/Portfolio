import { mountStudy } from './tools.js';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], root = document.documentElement;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a + (b - a) * t;
if (root.classList.contains('page')) { const s = $('.sheet'); mountStudy(s); if (location.hash) $(`.tabs a[href="${CSS.escape ? location.hash.replace(/[^#\w-]/g, '') : ''}"]`)?.click(); }
else home();

function home() {
  const body = document.body, still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // clock, copy, menu
  const tick = () => { $('#clock').textContent = new Date().toLocaleTimeString('en-US', { timeZone: 'America/Chicago', hour: 'numeric', minute: '2-digit' }); }; tick(); setInterval(tick, 20000);
  $('#copy').onclick = async () => { const m = $('.mail a').textContent; try { await navigator.clipboard.writeText(m); $('#copy').textContent = 'Copied'; $('#said').textContent = 'Email address copied'; } catch { getSelection().selectAllChildren($('.mail a')); $('#copy').textContent = 'Selected, press copy'; } setTimeout(() => { $('#copy').textContent = 'Copy email'; }, 2500); };
  const menu = $('.menu'), setMenu = o => { root.classList.toggle('open', o); menu.setAttribute('aria-expanded', o); menu.textContent = o ? 'Close' : 'Menu'; }; menu.onclick = () => setMenu(!root.classList.contains('open')); $('#nav').addEventListener('click', () => setMenu(false)); addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });

  // case studies open over the walk; the same address also works on its own
  const reader = $('#reader'), rb = $('.rbody'), homeUrl = location.pathname + location.search; let from = null;
  const open = async (href, push = true) => { try { const r = await fetch(href); if (!r.ok) throw 0; const doc = new DOMParser().parseFromString(await r.text(), 'text/html'), art = doc.querySelector('.sheet'); art.querySelectorAll('a[href]').forEach(a => { const h = a.getAttribute('href'); if (!h.startsWith('#')) a.href = new URL(h, href).href; }); rb.replaceChildren(document.importNode(art, true)); mountStudy(rb.firstChild); if (!reader.open) { reader.dataset.theme = 'night'; reader.showModal(); root.style.overflow = 'hidden'; } rb.scrollTop = 0; $('.close').focus({ preventScroll: true }); if (push) history.pushState({ read: href }, '', href); document.title = doc.title; } catch { location.href = href; } };
  const shut = () => { if (reader.open) reader.close(); root.style.overflow = ''; document.title = title; from?.focus({ preventScroll: true }); }, title = document.title;
  document.addEventListener('click', e => { const a = e.target.closest('a[data-open]'); if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return; e.preventDefault(); if (!reader.open) from = a; open(a.href); });
  const back = () => { shut(); history.pushState(null, '', homeUrl); }; $('.close').onclick = back; reader.addEventListener('cancel', e => { e.preventDefault(); back(); }); addEventListener('popstate', e => { e.state?.read ? open(e.state.read, false) : shut(); });

  // ---------- the walk ----------
  const secs = Object.fromEntries(['home', 'about', 'skills', 'experience', 'work', 'more', 'contact'].map(i => [i, $('#' + i)])), jobs = $$('.job'), studies = $$('.study'), items = $$('.skills>li'), veil = $$('#veil i:not(.vt)'), navs = $$('#nav a');
  let K = [], wide = true, W = innerWidth, H = innerHeight, S = null, lab = [], active = 0;
  const Z = [-142, -176, -210, -244, -278]; // where the five data pieces stand
  const top = el => { let y = 0; while (el) { y += el.offsetTop; el = el.offsetParent; } return y; };
  function measure() {
    W = innerWidth; H = innerHeight; wide = !matchMedia('(max-width:820px),(max-aspect-ratio:17/20)').matches; root.classList.toggle('wide', wide);
    const p = !wide, hz = S ? S.heroZ() : 60, k = (y, o) => K.push({ y, x: 0, h: 2.1, sx: 0, sy: 0, l: 0, r: 0, b: 0, c: 0, f: 0, ...o }); K = [];
    const A = top(secs.about), Sk = top(secs.skills), Ex = top(secs.experience), J2 = top(jobs[1]), Wk = top(secs.work), Mo = top(secs.more), Co = top(secs.contact), end = document.documentElement.scrollHeight - H;
    const side = s => p ? { b: 1, sy: -.2 } : s > 0 ? { l: 1, sx: .215 } : { r: 1, sx: -.215 };
    k(0, { z: hz, t: 0, h: 2.5, sy: p ? .12 : .27, f: 1 }); k(A - H * .85, { z: 13, t: .1, h: 2, sy: p ? .1 : .14 }); k(A - H * .15, { z: -3, t: .16, ...side(1), sx: p ? 0 : .12, ...(p ? { b: 0, c: 1.15, sy: 0 } : {}) });
    k(Sk - H * .6, { z: -15, t: .22, ...side(1), sx: p ? 0 : .12, ...(p ? { b: 0, c: 1.15, sy: 0 } : {}) }); k(Sk, { z: -20, t: .25, ...side(1), sx: p ? 0 : .16, sy: p ? -.1 : 0 }); k(Ex - H, { z: -62, t: .38, ...side(1), sx: p ? 0 : .16, sy: p ? -.1 : 0 });
    const J = s => ({ ...side(s), sx: p ? 0 : .14 * s, ...(p ? { b: 0, c: 1.1, sy: 0 } : {}) }); k(Ex + (p ? H * .3 : 0), { z: -70, t: .44, ...J(1) }); k(J2 - H * .7, { z: -84, t: .5, ...J(1), h: 2.6 }); k(J2, { z: -95, t: .56, ...J(-1), h: 3.2, ...(p ? { c: .5 } : {}) }); if (p) k(J2 + H * .35, { z: -97, t: .58, ...J(-1), h: 3.2 }); k(Wk - H * .6, { z: -106, t: .63, ...J(-1), h: 3.2 });
    k(Wk, { z: -112, t: .74, ...side(1), h: 3 });
    studies.forEach((s, i) => { const y = top(s), sd = i % 2 ? -1 : 1, d = p ? 19 : 17.5; k(y - H * .1, { z: Z[i] + d + 1.5, t: .77 + i * .02, h: 3.3, ...side(sd) }); k(y + s.offsetHeight - H * 1.1, { z: Z[i] + d - .7, t: .78 + i * .02, h: 3.3, ...side(sd) }); });
    k(Mo - H * .2, { z: Z[4] - 6, t: .88, h: 3, c: 1 }); k(Co - H * .75, { z: Z[4] - 22, t: .92, h: 2.8, c: .9 }); k(Math.min(Co + H * .1, end - 10), { z: Z[4] - 36, t: .97, h: 2.4, c: .18, sy: .14 }); k(end + 1, { z: Z[4] - 42, t: 1, h: 2.4, c: .12, sy: .14 });
    for (let i = 1; i < K.length; i++) if (K[i].y <= K[i - 1].y) K[i].y = K[i - 1].y + 1;
  }
  const at = y => { let i = 0; while (i < K.length - 2 && y > K[i + 1].y) i++; const a = K[i], b = K[i + 1], t = clamp((y - a.y) / (b.y - a.y)), s = t * t * (3 - 2 * t), o = {}; for (const k in a) o[k] = lerp(a[k], b[k], k === 'z' || k === 't' ? t : s); return o; };
  const cur = {}; let mx = 0, my = 0, tx = 0, ty = 0, last = 0, theme = 'day', vcol = '', heroO = -1, solid = false; const heroEls = $$('.facts,.cta');
  function setSkill(n) { if (n === active) return; active = n; items.forEach((li, i) => li.classList.toggle('on', i === n)); }
  items.forEach((li, i) => { $('button', li).onclick = () => { const y = top(secs.skills), span = secs.skills.offsetHeight - H; scrollTo({ top: y + span * (i + .5) / 5, behavior: still ? 'auto' : 'smooth' }); }; });
  const fades = $$('.long .in,.study .in,.job .in,.intro .in'); let fv = [];
  function ui(y, st) {
    let tall = false; if (wide) fades.forEach((e, i) => { const t = e.getBoundingClientRect(), o = clamp(1 + (t.bottom - H) / (H * .2)); if (t.height > H + 4 && t.top < 0 && t.bottom > 0) tall = true; if (o !== fv[i]) { fv[i] = o; e.style.opacity = o; } }); else if (fv.length) { fades.forEach(e => { e.style.opacity = ''; }); fv = []; }
    setSkill(Math.floor(clamp((y - top0.skills) / top0.span, 0, .999) * 5));
    const th = st.t > .535 ? 'night' : 'day'; if (th !== theme) { theme = th; body.dataset.theme = th; } const so = !wide || tall || y > top0.more - H * .5; if (so !== solid) { solid = so; root.classList.toggle('solid', so); }
    let id = null; for (const n of ['about', 'skills', 'experience', 'work', 'contact']) if (y + H * .45 >= top0[n]) id = n; navs.forEach(a => a.getAttribute('href') === '#' + id ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
    veil[0].style.opacity = st.l; veil[1].style.opacity = st.r; veil[2].style.opacity = st.b; veil[3].style.opacity = st.c; veil[4].style.opacity = st.f; const ho = clamp(1.15 - y / H * 2.4); if (ho !== heroO) { heroO = ho; heroEls.forEach(e => { e.style.opacity = ho; e.style.visibility = ho ? '' : 'hidden'; }); }
    const c = S && theme === 'day' ? S.fogHex() : ''; if (c !== vcol) { vcol = c; c ? root.style.setProperty('--veil', c) : root.style.removeProperty('--veil'); body.style.setProperty('--veil', c || '#03161c'); }
  }
  let top0 = {}; const remeasure = () => { measure(); for (const k in secs) top0[k] = top(secs[k]); top0.span = secs.skills.offsetHeight - H; };
  function words() {
    if (!S) return; const box = $('#labels'); box.textContent = ''; lab = []; const add = (cls, text, o) => { const el = document.createElement('span'); el.className = cls; el.textContent = text; box.append(el); lab.push({ el, ...o }); };
    if (wide) items.forEach((li, g) => $$('ul li', li).forEach((w, i) => { const c = i % 2, r = Math.floor(i / 2), z = -20 - (g + .5) / 5 * 42 - 9.5 - ((i * 37) % 5) * .55; add('w', w.textContent, { g, at: () => [-1.55 + c * 3.3 + ((i * 53) % 7) * .1, 3.95 - r * .93 + (c ? -.4 : 0), z] }); }));
    S.pieceLabels.forEach((L, i) => L.forEach(l => add('p', l.text, { piece: i, al: l.al, at: l.at })));
  }
  let snap = false; function place(st) { for (const l of lab) { const p = S.project(l.at()); let a = 0, sc = 1; if (l.g !== undefined) { const on = l.g === active; const w = on && st.z < -17 && st.z > -66 ? 1 : 0; l.a = snap ? w : lerp(l.a || 0, w, .09); a = p.on && p.d > 3 ? l.a * clamp((p.d - 3) / 2) : 0; sc = clamp(11 / p.d, .6, 1.45) * clamp(H / 780, .6, 1.15); } else { const d = st.z - Z[l.piece]; a = clamp((21 - d) / 3) * clamp((d - 9) / 4); }
      if (a < .01) { if (l.vis) { l.el.style.opacity = 0; l.vis = false; } continue; } l.vis = true; l.el.style.opacity = a; const ox = l.al === 'l' ? '0' : '-50%'; l.el.style.transform = `translate(${p.x.toFixed(1)}px,${p.y.toFixed(1)}px) translate(${ox},-50%) scale(${sc.toFixed(3)})`; } }
  remeasure(); Object.assign(cur, at(scrollY)); ui(scrollY, cur);
  addEventListener('scroll', () => { if (!S) ui(scrollY, at(scrollY)); }, { passive: true });
  let rz; addEventListener('resize', () => { const nw = innerWidth; if (!wide && nw === W && Math.abs(innerHeight - H) < 140) return; clearTimeout(rz); rz = setTimeout(() => { S?.resize(); remeasure(); words(); }, 80); });
  document.fonts?.ready.then(remeasure); addEventListener('load', remeasure);
  if (matchMedia('(hover:hover)').matches && !still) addEventListener('pointermove', e => { tx = e.clientX / innerWidth - .5; ty = e.clientY / innerHeight - .5; }, { passive: true });

  const canvas = $('#world'); let ok = true; try { const t = document.createElement('canvas'); ok = !!(t.getContext('webgl2')); } catch { ok = false; } if (!ok) return;
  import('./scene.js').then(({ createScene }) => {
    S = createScene(canvas, { small: !wide }); remeasure(); words(); Object.assign(cur, at(scrollY)); let first = true, hidden = false; document.addEventListener('visibilitychange', () => { hidden = document.hidden; last = 0; if (!hidden) requestAnimationFrame(loop); });
    canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); root.classList.remove('ready'); S = null; });
    function loop(ms) {
      if (hidden || !S) return; const dt = last ? Math.min(.1, (ms - last) / 1000) : 0, raw = last ? (ms - last) / 1000 : 0; last = ms;
      if (!reader.open) { const y = scrollY, to = at(y), e = still || !dt ? 1 : 1 - Math.exp(-dt * 5.5), far = Math.abs(to.z - cur.z) > 60; for (const k in to) cur[k] = lerp(cur[k], to[k], far ? Math.max(e, .16) : e); mx = lerp(mx, tx, .05); my = lerp(my, ty, .05); ui(y, cur); S.render({ ...cur, y: cur.h, mx, my, still }, still ? 4 : ms / 1000, raw); place(cur); if (first) { first = false; root.classList.add('ready'); } }
      if (!window.__hold) requestAnimationFrame(loop); }
    window.__walk = { S, at, cur, K: () => K, step: t => { last = 0; Object.assign(cur, at(scrollY)); snap = true; loop(t); last = 0; loop(t); snap = false; } };
    requestAnimationFrame(loop);
  }).catch(() => {});
}
