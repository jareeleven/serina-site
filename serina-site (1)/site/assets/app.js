const d = document, C = window.SERINA, root = d.documentElement;
const $ = (s, e = d) => e.querySelector(s), $$ = (s, e = d) => [...e.querySelectorAll(s)];
const store = (s, k, v) => { try { return v === undefined ? s.getItem(k) : s.setItem(k, v); } catch { return null; } };
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* intro animée : 3,8 s, puis flou vers net en 2 s ; les textes s'animent ensuite */
window.SERINA_OK = true;
const intro = $('#intro'), veil = $('#veil');
$$('nav a').forEach((a, i) => a.style.setProperty('--i', i));
$$('main h1, main h2').forEach(h => {
  let i = 0;
  const walk = n => [...n.childNodes].forEach(c => {
    if (c.nodeType !== 3) return walk(c);
    const f = d.createDocumentFragment();
    c.textContent.split(/(\s+)/).forEach(m => {
      if (!m.trim()) return f.append(m);
      const w = d.createElement('span'); w.className = 'w'; w.style.setProperty('--i', i++); w.textContent = m; f.append(w);
    });
    c.replaceWith(f);
  });
  walk(h);
});
$$('tr').forEach((r, i) => r.style.setProperty('--i', i));

function playIntro(done) {
  if (!intro || root.classList.contains('no-intro') || reduce) { intro?.remove(); veil?.remove(); return done(); }
  const DUREE = 3800, pc = $('.pc', intro), fill = $('.fill', intro), cv = $('canvas', intro), g = cv.getContext('2d');
  const W = cv.width = innerWidth, H = cv.height = innerHeight, t0 = performance.now();
  const colors = ['#e8b23a', '#f8d171', '#c98c1c', '#5d8a3c', '#c8432b'];
  const P = Array.from({ length: 170 }, (_, i) => ({ a: i * 2.39996, r: Math.max(W, H) * (.35 + Math.random() * .5), end: 150 + Math.random() * 70, s: 2 + Math.random() * 4, c: colors[i % 11 < 8 ? i % 3 : 3 + i % 2], k: i % 4 }));
  const stage = $('.stage', intro).getBoundingClientRect(), cx = stage.left + stage.width / 2, cy = stage.top + stage.height / 2, ech = stage.width / 340;
  let fini = false;
  (function frame(now) {
    const t = Math.max(0, now - t0), p = Math.min(1, t / DUREE);
    g.clearRect(0, 0, W, H);
    for (const q of P) {
      const e = 1 - (1 - Math.min(1, t / 2400)) ** 4, boom = Math.max(0, (t - 3300) / 500);
      const r = q.r + (q.end * ech - q.r) * e + boom * boom * 420, a = q.a + e * 3.4 + t * .00018;
      const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r;
      g.save(); g.translate(x, y); g.rotate(a * 2); g.fillStyle = g.strokeStyle = q.c; g.globalAlpha = Math.max(0, 1 - boom); g.lineWidth = q.s * .8; g.lineCap = 'round';
      g.beginPath();
      if (q.k === 0) { g.arc(0, 0, q.s * 1.5, 0, Math.PI * 1.1); g.stroke(); }
      else if (q.k === 1) g.fillRect(-q.s * 2, -q.s * .5, q.s * 4, q.s);
      else { g.ellipse(0, 0, q.s, q.s * .65, 0, 0, 7); g.fill(); }
      g.restore();
    }
    const v = p < .5 ? 2 * p * p : 1 - (-2 * p + 2) ** 2 / 2;
    fill.style.transform = `scaleX(${v})`; pc.textContent = Math.round(v * 100) + ' %';
    if (p < 1) return requestAnimationFrame(frame);
    finir();
  })(t0);
  setTimeout(finir, DUREE + 600);
  function finir() {
    if (fini) return; fini = true;
    intro.classList.add('out'); veil.classList.add('clear'); store(sessionStorage, 'intro', '1');
    setTimeout(done, 500);
    setTimeout(() => { intro.remove(); veil.remove(); }, 2100);
  }
}

/* en-tête, menu, progression */
const header = $('header'), prog = $('.progress');
const onScroll = () => { header.classList.toggle('solid', scrollY > 20); prog.style.width = (scrollY / Math.max(1, d.body.scrollHeight - innerHeight) * 100) + '%'; };
addEventListener('scroll', onScroll, { passive: true }); onScroll();
$('.burger').onclick = e => e.currentTarget.setAttribute('aria-expanded', $('nav').classList.toggle('open'));

/* apparitions et compteurs */
const io = new IntersectionObserver(es => es.forEach(e => {
  if (!e.isIntersecting) return;
  e.target.classList.add('in'); io.unobserve(e.target);
  const n = $('[data-count]', e.target);
  if (n && !reduce) { const to = +n.dataset.count, t0 = performance.now(); (function f(t) { const p = Math.min(1, Math.max(0, (t - t0) / 1600)); n.firstChild.textContent = Math.round(to * (1 - (1 - p) ** 3)); if (p < 1) requestAnimationFrame(f); })(t0); }
}), { threshold: .12 });
const reveal = (e = d) => $$('.rv', e).forEach((x, i) => { x.style.transitionDelay = (i % 4) * 90 + 'ms'; io.observe(x); });
playIntro(() => { reveal(); $$('h1, h2, .eyebrow').forEach(x => io.observe(x)); });

/* inclinaison des cartes */
if (matchMedia('(hover:hover)').matches && !reduce) d.addEventListener('pointermove', e => {
  const c = e.target.closest?.('.card,.range'); $$('.card,.range').forEach(x => x !== c && (x.style.transform = ''));
  if (!c) return; const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
  c.style.transform = `perspective(900px) rotateY(${x * 7}deg) rotateX(${-y * 7}deg) translateY(-6px)`;
});

/* grains de semoule */
const cv = $('#grains');
if (cv && !reduce) {
  const g = cv.getContext('2d'); let W, H;
  const size = () => { W = cv.width = cv.offsetWidth; H = cv.height = cv.offsetHeight; }; size(); addEventListener('resize', size);
  const P = Array.from({ length: 90 }, () => ({ x: Math.random(), y: Math.random(), r: 1.5 + Math.random() * 3.5, v: .0002 + Math.random() * .0007, a: Math.random() * 6 }));
  (function f() { g.clearRect(0, 0, W, H); for (const p of P) { p.y = (p.y + p.v) % 1; p.a += .01; g.beginPath(); g.ellipse(p.x * W + Math.sin(p.a) * 14, p.y * H, p.r, p.r * .65, p.a, 0, 7); g.fillStyle = 'rgba(214,160,40,.45)'; g.fill(); } requestAnimationFrame(f); })();
}

/* liste de devis */
let cart = []; try { cart = JSON.parse(store(localStorage, 'devis') || '[]'); } catch {}
const saveCart = () => store(localStorage, 'devis', JSON.stringify(cart));
d.addEventListener('click', e => {
  const b = e.target.closest('[data-add]'); if (!b) return;
  const n = b.dataset.add; if (!cart.includes(n)) cart.push(n); saveCart(); b.textContent = C.t.added; showCart();
});
function showCart() {
  const box = $('#cart'); if (!box) return; box.replaceChildren();
  cart.forEach(n => { const b = d.createElement('button'); b.type = 'button'; b.className = 'chip'; b.textContent = n + ' ✕'; b.onclick = () => { cart = cart.filter(x => x !== n); saveCart(); showCart(); }; box.append(b, ' '); });
  box.parentElement.hidden = !cart.length;
}
showCart();

/* catalogue : filtres */
let filter = location.hash.slice(1) || 'all';
function apply() {
  const q = ($('#q')?.value || '').toLowerCase(); let n = 0;
  $$('#catalog .card').forEach(c => { c.hidden = !((filter === 'all' || c.dataset.cat === filter) && c.textContent.toLowerCase().includes(q)); n += !c.hidden; });
  $$('[data-filter]').forEach(b => b.setAttribute('aria-pressed', b.dataset.filter === filter));
  if ($('#none')) $('#none').hidden = !!n;
}
if ($('#catalog')) { $$('[data-filter]').forEach(b => b.onclick = () => { filter = b.dataset.filter; apply(); }); $('#q').oninput = apply; apply(); }

/* Firebase : actif seulement si assets/firebase-config.js est rempli */
let fb;
async function firebase() {
  if (!window.FIREBASE_CONFIG) return null;
  if (!fb) {
    const v = 'https://www.gstatic.com/firebasejs/10.12.2/';
    const [app, fs] = await Promise.all([import(v + 'firebase-app.js'), import(v + 'firebase-firestore.js')]);
    fb = { fs, db: fs.getFirestore(app.initializeApp(window.FIREBASE_CONFIG)) };
  }
  return fb;
}

/* produits gérés depuis l'administration */
const el = (tag, cls, txt) => { const e = d.createElement(tag); if (cls) e.className = cls; if (txt) e.textContent = txt; return e; };
const safeImg = u => /^(https:\/\/|assets\/)/.test(u || '') ? (u.startsWith('assets/') ? C.base + u : u) : '';
function card(id, p) {
  const name = p['name_' + C.lang] || p.name_fr, a = el('article', 'card'); a.dataset.cat = p.cat; a.dataset.id = id;
  const shot = el('div', 'shot'), src = safeImg(p.image);
  if (src) { const i = el('img'); i.src = src; i.alt = name; i.loading = 'lazy'; shot.append(i); }
  const b = el('div', 'card-b'), btn = el('button', 'btn', C.t.add); btn.dataset.add = (name + ' ' + (p.format || '')).trim();
  b.append(el('h3', '', name), el('span', 'fmt', p.format || C.t.ondemand), btn); a.append(shot, b); return a;
}
if ($('#catalog')) firebase().then(async f => {
  if (!f) return;
  const snap = await f.fs.getDocs(f.fs.collection(f.db, 'produits'));
  snap.forEach(doc => {
    const p = doc.data(), old = $(`#catalog [data-id="${CSS.escape(doc.id)}"]`);
    if (p.hidden) return old?.remove();
    if (!old) return $('#catalog').append(card(doc.id, p));
    const name = p['name_' + C.lang] || p.name_fr;
    if (name) $('h3', old).textContent = name;
    if (p.format) $('.fmt', old).textContent = p.format;
    const src = safeImg(p.image); if (src) { const i = el('img'); i.src = src; i.alt = name; $('.shot', old).replaceChildren(i); }
  });
  apply();
}).catch(console.warn);

/* formulaires */
$$('form[data-send]').forEach(form => {
  const type = new URLSearchParams(location.search).get('type'); if (type) form.type.value = type;
  form.onsubmit = async e => {
    e.preventDefault(); if (form.website.value) return;
    const data = Object.fromEntries(new FormData(form)); delete data.website; data.produits = cart.join(', ');
    const out = $('[role=status]', form);
    try {
      const f = await firebase();
      if (f) { await f.fs.addDoc(f.fs.collection(f.db, 'demandes'), { ...data, lang: C.lang, date: f.fs.serverTimestamp() }); form.reset(); cart = []; saveCart(); showCart(); out.textContent = C.t.ok; }
      else { out.textContent = C.t.mail; location.href = `mailto:${C.email}?subject=${encodeURIComponent('[Site Serina] ' + data.type + ' - ' + data.nom)}&body=${encodeURIComponent(Object.entries(data).map(([k, v]) => k + ' : ' + v).join('\n'))}`; }
    } catch { out.textContent = C.t.err + C.email; }
  };
});

/* parallaxe douce */
if (!reduce) addEventListener('scroll', () => $$('.orbit, .panel').forEach(x => {
  const r = x.getBoundingClientRect(); x.style.translate = `0 ${Math.max(-30, Math.min(30, (r.top + r.height / 2 - innerHeight / 2) * -.06))}px`;
}), { passive: true });


/* Theme toggle (dark/light/auto) */
const themeBtn = document.createElement('button');
themeBtn.className = 'theme-toggle';
themeBtn.type = 'button';
themeBtn.setAttribute('aria-label','Changer le th?me');
const applyThemeIcon = () => {
  const t = document.documentElement.dataset.theme;
  themeBtn.textContent = t === 'dark' ? '\u2600' : t === 'light' ? '\u263E' : '\u25D0';
  themeBtn.title = t === 'dark' ? 'Mode clair' : t === 'light' ? 'Mode sombre' : 'Th\u00e8me auto';
};
const savedTheme = store(localStorage, 'theme');
if (savedTheme === 'dark' || savedTheme === 'light') document.documentElement.dataset.theme = savedTheme;
applyThemeIcon();
const burgerBtn = document.querySelector('.burger');
if (burgerBtn && burgerBtn.parentNode) burgerBtn.parentNode.insertBefore(themeBtn, burgerBtn);
themeBtn.addEventListener('click', () => {
  const cur = document.documentElement.dataset.theme;
  const next = cur === 'dark' ? 'light' : cur === 'light' ? '' : 'dark';
  if (next) { document.documentElement.dataset.theme = next; store(localStorage,'theme',next); }
  else { delete document.documentElement.dataset.theme; try{localStorage.removeItem('theme')}catch{} }
  applyThemeIcon();
});

/* WhatsApp floating contact */
const wa = document.createElement('a');
wa.className = 'wa-float';
wa.href = 'https://wa.me/213560068647';
wa.target = '_blank';
wa.rel = 'noopener';
wa.setAttribute('aria-label','WhatsApp');
wa.innerHTML = '<svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor" aria-hidden="true"><path d="M20.52 3.48A11.94 11.94 0 0 0 12.02 0C5.39 0 .02 5.37.02 12c0 2.12.55 4.19 1.6 6.02L0 24l6.15-1.6A11.95 11.95 0 0 0 12.02 24C18.64 24 24 18.63 24 12c0-3.2-1.25-6.21-3.48-8.52zM12.02 21.8c-1.86 0-3.68-.5-5.27-1.45l-.38-.22-3.65.95.97-3.56-.25-.37A9.77 9.77 0 0 1 2.22 12c0-5.4 4.4-9.8 9.8-9.8 2.62 0 5.08 1.02 6.93 2.87A9.73 9.73 0 0 1 21.82 12c0 5.4-4.4 9.8-9.8 9.8zm5.38-7.34c-.29-.15-1.73-.85-2-.95-.27-.1-.46-.15-.66.15-.2.29-.76.95-.93 1.14-.17.2-.34.22-.63.07-.29-.15-1.23-.45-2.35-1.45-.87-.77-1.45-1.73-1.62-2.02-.17-.29-.02-.45.13-.6.13-.13.29-.34.44-.51.15-.17.2-.29.29-.49.1-.2.05-.37-.02-.52-.07-.15-.66-1.59-.9-2.18-.24-.58-.48-.5-.66-.51h-.56c-.2 0-.52.07-.79.37-.27.29-1.04 1.02-1.04 2.48s1.07 2.88 1.22 3.08c.15.2 2.1 3.21 5.08 4.5.71.31 1.27.49 1.7.63.71.23 1.36.2 1.87.12.57-.08 1.73-.71 1.97-1.39.24-.68.24-1.26.17-1.39-.07-.12-.27-.2-.56-.35z"/></svg>';
wa.title = 'WhatsApp';
document.body.appendChild(wa);

/* PWA install prompt (theme installable) */
let deferredPrompt;
const installBtn = document.createElement('button');
installBtn.className = 'btn line install-app';
installBtn.type = 'button';
installBtn.hidden = false;
installBtn.style.padding = '10px 16px';
installBtn.style.fontSize = '.84rem';
installBtn.style.whiteSpace = 'nowrap';
const setInstallLabel = () => { installBtn.textContent = (C && C.lang==='ar') ? '????? ???????' : (C && C.lang==='en') ? 'Install app' : 'Installer l\u2019app'; };
setInstallLabel();
const burger = document.querySelector('.burger');
if (burger && burger.parentNode) burger.parentNode.insertBefore(installBtn, burger);
window.addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); deferredPrompt = e; installBtn.hidden = false; });
installBtn.addEventListener('click', async () => {
  if (deferredPrompt) {
    deferredPrompt.prompt();
    try { await deferredPrompt.userChoice; } catch {}
    deferredPrompt = null; return;
  }
  // fallback: guide user
  const isIos = /iphone|ipad|ipod/i.test(navigator.userAgent);
  alert(isIos ? "Sur iPhone/iPad : touchez Partager puis \"Sur l'?cran d'accueil\"." : "Pour installer : ouvrez le menu du navigateur puis choisissez \"Installer l'application\" / \"Ajouter ? l'?cran d'accueil\".");
});
window.addEventListener('appinstalled', () => { installBtn.hidden = true; deferredPrompt = null; });


/* Restructure header: row1 = logo + install, row2 = nav + langs + theme + burger */
(function(){
  const bar = document.querySelector('.bar');
  if(!bar || bar.querySelector('.top-row')) return;
  const logo = bar.querySelector('.logo');
  const nav = bar.querySelector('nav');
  const langs = bar.querySelector('.langs');
  const burger = bar.querySelector('.burger');
  const install = bar.querySelector('.install-app');
  const theme = bar.querySelector('.theme-toggle');
  const top = document.createElement('div'); top.className='top-row';
  const bottom = document.createElement('div'); bottom.className='bottom-row';
  if(logo) top.appendChild(logo);
  if(install) top.appendChild(install);
  if(nav) bottom.appendChild(nav);
  if(langs) bottom.appendChild(langs);
  if(theme) bottom.appendChild(theme);
  if(burger) bottom.appendChild(burger);
  bar.insertBefore(top, bar.firstChild);
  bar.appendChild(bottom);
})();
