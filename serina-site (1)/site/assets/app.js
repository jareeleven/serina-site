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
/* Cart drawer + FAB */
const cartFab = document.createElement('button');
cartFab.className = 'cart-fab'; cartFab.type='button'; cartFab.setAttribute('aria-label','Devis');
cartFab.innerHTML = '<span aria-hidden="true">&#128722;</span><span class="badge">0</span>';
document.body.appendChild(cartFab);
const cartOverlay = document.createElement('div'); cartOverlay.className='cart-overlay'; document.body.appendChild(cartOverlay);
const cartDrawer = document.createElement('aside'); cartDrawer.className='cart-drawer'; cartDrawer.innerHTML = `
  <div class="cart-head"><h3 id="cartTitle">Votre demande de devis</h3><button class="cart-close" type="button" aria-label="Fermer">&times;</button></div>
  <div class="cart-body"><div id="cartDrawerList"></div></div>
  <div class="cart-foot">
    <a class="btn" id="cartGo" href="${(window.SERINA&&SERINA.base)||''}contact.html?type=devis">Demander un devis</a>
    <button class="btn line" type="button" id="cartClear">Vider la liste</button>
  </div>`;
document.body.appendChild(cartDrawer);
const cartBadge = cartFab.querySelector('.badge');
const cartDrawerList = cartDrawer.querySelector('#cartDrawerList');
const cartClose = cartDrawer.querySelector('.cart-close');
const cartClear = cartDrawer.querySelector('#cartClear');
function openCart(){ cartDrawer.classList.add('open'); cartOverlay.classList.add('open'); }
function closeCart(){ cartDrawer.classList.remove('open'); cartOverlay.classList.remove('open'); }
cartFab.onclick = openCart; cartOverlay.onclick = closeCart; cartClose.onclick = closeCart;
cartClear.onclick = () => { cart = []; saveCart(); showCart(); };

function showCart() {
  const box = $('#cart');
  if (box) {
    box.replaceChildren();
    cart.forEach(n => { const b = d.createElement('button'); b.type = 'button'; b.className = 'chip'; b.textContent = n + ' \u00d7'; b.onclick = () => { cart = cart.filter(x => x !== n); saveCart(); showCart(); }; box.append(b, ' '); });
    box.parentElement.hidden = !cart.length;
  }
  if (cartBadge) { cartBadge.textContent = String(cart.length); cartBadge.style.display = cart.length ? 'grid' : 'none'; }
  if (cartDrawerList) {
    cartDrawerList.replaceChildren();
    if (!cart.length) { const p = d.createElement('p'); p.className='cart-empty'; p.textContent = (C && C.lang==='ar') ? 'Aucun produit ajoute pour le moment.' : (C && C.lang==='en') ? 'No products added yet.' : 'Aucun produit ajoute pour le moment.'; cartDrawerList.append(p); }
    cart.forEach(n => {
      const row = d.createElement('div'); row.className='cart-item';
      const span = d.createElement('span'); span.textContent = n;
      const del = d.createElement('button'); del.type='button'; del.textContent='\u00d7'; del.onclick = () => { cart = cart.filter(x=>x!==n); saveCart(); showCart(); };
      row.append(span, del); cartDrawerList.append(row);
    });
  }
}
showCart();

// auto-open drawer when product added
d.addEventListener('click', e => {
  const b = e.target.closest('[data-add]');
  if (b) setTimeout(openCart, 120);
}, true);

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
      const routing = (()=>{ try { return Object.assign({}, (window.SERINA_ROUTING||{}), JSON.parse(localStorage.getItem('serina_routing')||'{}')); } catch { return (window.SERINA_ROUTING||{}); } })();
      const routeEmail = (routing[data.type] || routing.default || C.email || 'dg@hba-serina.com');
      data.routed_to = routeEmail;
      data.date = new Date().toLocaleString('fr-DZ');
      try { const local = JSON.parse(localStorage.getItem('serina_requests_local')||'[]'); local.push(data); localStorage.setItem('serina_requests_local', JSON.stringify(local.slice(-200))); } catch {}
      const f = await firebase();
      if (f) { await f.fs.addDoc(f.fs.collection(f.db, 'demandes'), { ...data, lang: C.lang, date: f.fs.serverTimestamp() }); form.reset(); cart = []; saveCart(); showCart(); out.textContent = C.t.ok; }
      else { out.textContent = C.t.mail; location.href = `mailto:${routeEmail}?subject=${encodeURIComponent('[Site Serina] ' + (data.type||'message') + ' - ' + (data.nom||''))}&body=${encodeURIComponent(Object.entries(data).map(([k, v]) => k + ' : ' + v).join('\n'))}`; }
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

/* Back to top */
const topBtn = document.createElement('button');
topBtn.id = 'topBtn'; topBtn.type='button'; topBtn.setAttribute('aria-label','Retour en haut');
topBtn.innerHTML = '&#8593;';
topBtn.onclick = () => window.scrollTo({top:0, behavior: reduce ? 'auto' : 'smooth'});
document.body.appendChild(topBtn);
addEventListener('scroll', () => { topBtn.classList.toggle('show', scrollY > 500); }, {passive:true});



/* ===== Form: wilayas + countries + phone indicatives ===== */
(function(){
  const WILAYAS = [
"01 - Adrar","02 - Chlef","03 - Laghouat","04 - Oum El Bouaghi","05 - Batna","06 - Bejaia","07 - Biskra","08 - Bechar","09 - Blida","10 - Bouira",
"11 - Tamanrasset","12 - Tebessa","13 - Tlemcen","14 - Tiaret","15 - Tizi Ouzou","16 - Alger","17 - Djelfa","18 - Jijel","19 - Setif","20 - Saida",
"21 - Skikda","22 - Sidi Bel Abbes","23 - Annaba","24 - Guelma","25 - Constantine","26 - Medea","27 - Mostaganem","28 - M'Sila","29 - Mascara","30 - Ouargla",
"31 - Oran","32 - El Bayadh","33 - Illizi","34 - Bordj Bou Arreridj","35 - Boumerdes","36 - El Tarf","37 - Tindouf","38 - Tissemsilt","39 - El Oued","40 - Khenchela",
"41 - Souk Ahras","42 - Tipaza","43 - Mila","44 - Ain Defla","45 - Naama","46 - Ain Temouchent","47 - Ghardaia","48 - Relizane",
"49 - Timimoun","50 - Bordj Badji Mokhtar","51 - Ouled Djellal","52 - Beni Abbes","53 - In Salah","54 - In Guezzam","55 - Touggourt","56 - Djanet","57 - El M'Ghair","58 - El Meniaa",
"59 - Aflou","60 - Barika","61 - Ksar Chellala","62 - Messaad","63 - Ain Oussera","64 - Bou Saada","65 - El Abiodh Sidi Cheikh","66 - El Kantara","67 - Bir El Ater","68 - Ksar El Boukhari","69 - El Aricha"
  ];
  const COUNTRIES = [
    {name:"Algerie", code:"DZ", iso3:"DZA", dial:"+213", group:"dz"},
    {name:"Tunisie", code:"TN", iso3:"TUN", dial:"+216", group:"arab"},
    {name:"Libye", code:"LY", iso3:"LBY", dial:"+218", group:"arab"},
    {name:"Egypte", code:"EG", iso3:"EGY", dial:"+20", group:"arab"},
    {name:"Mauritanie", code:"MR", iso3:"MRT", dial:"+222", group:"arab"},
    {name:"Soudan", code:"SD", iso3:"SDN", dial:"+249", group:"arab"},
    {name:"Somalie", code:"SO", iso3:"SOM", dial:"+252", group:"arab"},
    {name:"Djibouti", code:"DJ", iso3:"DJI", dial:"+253", group:"arab"},
    {name:"Comores", code:"KM", iso3:"COM", dial:"+269", group:"arab"},
    {name:"Palestine", code:"PS", iso3:"PSE", dial:"+970", group:"arab"},
    {name:"Liban", code:"LB", iso3:"LBN", dial:"+961", group:"arab"},
    {name:"Jordanie", code:"JO", iso3:"JOR", dial:"+962", group:"arab"},
    {name:"Syrie", code:"SY", iso3:"SYR", dial:"+963", group:"arab"},
    {name:"Irak", code:"IQ", iso3:"IRQ", dial:"+964", group:"arab"},
    {name:"Koweit", code:"KW", iso3:"KWT", dial:"+965", group:"arab"},
    {name:"Arabie saoudite", code:"SA", iso3:"SAU", dial:"+966", group:"arab"},
    {name:"Yemen", code:"YE", iso3:"YEM", dial:"+967", group:"arab"},
    {name:"Oman", code:"OM", iso3:"OMN", dial:"+968", group:"arab"},
    {name:"Qatar", code:"QA", iso3:"QAT", dial:"+974", group:"arab"},
    {name:"Bahrein", code:"BH", iso3:"BHR", dial:"+973", group:"arab"},
    {name:"Afrique du Sud", code:"ZA", iso3:"ZAF", dial:"+27", group:"africa"},
    {name:"Angola", code:"AO", iso3:"AGO", dial:"+244", group:"africa"},
    {name:"Benin", code:"BJ", iso3:"BEN", dial:"+229", group:"africa"},
    {name:"Botswana", code:"BW", iso3:"BWA", dial:"+267", group:"africa"},
    {name:"Burkina Faso", code:"BF", iso3:"BFA", dial:"+226", group:"africa"},
    {name:"Burundi", code:"BI", iso3:"BDI", dial:"+257", group:"africa"},
    {name:"Cap-Vert", code:"CV", iso3:"CPV", dial:"+238", group:"africa"},
    {name:"Cameroun", code:"CM", iso3:"CMR", dial:"+237", group:"africa"},
    {name:"Centrafrique", code:"CF", iso3:"CAF", dial:"+236", group:"africa"},
    {name:"Tchad", code:"TD", iso3:"TCD", dial:"+235", group:"africa"},
    {name:"Congo", code:"CG", iso3:"COG", dial:"+242", group:"africa"},
    {name:"RD Congo", code:"CD", iso3:"COD", dial:"+243", group:"africa"},
    {name:"Cote d'Ivoire", code:"CI", iso3:"CIV", dial:"+225", group:"africa"},
    {name:"Erythree", code:"ER", iso3:"ERI", dial:"+291", group:"africa"},
    {name:"Eswatini", code:"SZ", iso3:"SWZ", dial:"+268", group:"africa"},
    {name:"Ethiopie", code:"ET", iso3:"ETH", dial:"+251", group:"africa"},
    {name:"Gabon", code:"GA", iso3:"GAB", dial:"+241", group:"africa"},
    {name:"Gambie", code:"GM", iso3:"GMB", dial:"+220", group:"africa"},
    {name:"Ghana", code:"GH", iso3:"GHA", dial:"+233", group:"africa"},
    {name:"Guinee", code:"GN", iso3:"GIN", dial:"+224", group:"africa"},
    {name:"Guinee-Bissau", code:"GW", iso3:"GNB", dial:"+245", group:"africa"},
    {name:"Guinee equatoriale", code:"GQ", iso3:"GNQ", dial:"+240", group:"africa"},
    {name:"Kenya", code:"KE", iso3:"KEN", dial:"+254", group:"africa"},
    {name:"Lesotho", code:"LS", iso3:"LSO", dial:"+266", group:"africa"},
    {name:"Liberia", code:"LR", iso3:"LBR", dial:"+231", group:"africa"},
    {name:"Madagascar", code:"MG", iso3:"MDG", dial:"+261", group:"africa"},
    {name:"Malawi", code:"MW", iso3:"MWI", dial:"+265", group:"africa"},
    {name:"Mali", code:"ML", iso3:"MLI", dial:"+223", group:"africa"},
    {name:"Maurice", code:"MU", iso3:"MUS", dial:"+230", group:"africa"},
    {name:"Mozambique", code:"MZ", iso3:"MOZ", dial:"+258", group:"africa"},
    {name:"Namibie", code:"NA", iso3:"NAM", dial:"+264", group:"africa"},
    {name:"Niger", code:"NE", iso3:"NER", dial:"+227", group:"africa"},
    {name:"Nigeria", code:"NG", iso3:"NGA", dial:"+234", group:"africa"},
    {name:"Ouganda", code:"UG", iso3:"UGA", dial:"+256", group:"africa"},
    {name:"Rwanda", code:"RW", iso3:"RWA", dial:"+250", group:"africa"},
    {name:"Sao Tome-et-Principe", code:"ST", iso3:"STP", dial:"+239", group:"africa"},
    {name:"Senegal", code:"SN", iso3:"SEN", dial:"+221", group:"africa"},
    {name:"Seychelles", code:"SC", iso3:"SYC", dial:"+248", group:"africa"},
    {name:"Sierra Leone", code:"SL", iso3:"SLE", dial:"+232", group:"africa"},
    {name:"Soudan du Sud", code:"SS", iso3:"SSD", dial:"+211", group:"africa"},
    {name:"Tanzanie", code:"TZ", iso3:"TZA", dial:"+255", group:"africa"},
    {name:"Togo", code:"TG", iso3:"TGO", dial:"+228", group:"africa"},
    {name:"Zambie", code:"ZM", iso3:"ZMB", dial:"+260", group:"africa"},
    {name:"Zimbabwe", code:"ZW", iso3:"ZWE", dial:"+263", group:"africa"}
  ];

  function enhanceForm(form){
    const paysInput = form.querySelector('input[name="pays"]');
    const telInput = form.querySelector('input[name="telephone"]');
    if (!paysInput || paysInput.dataset.enhanced) return;
    paysInput.dataset.enhanced = '1';

    const wrap = document.createElement('div');
    wrap.className = 'full';
    wrap.style.display = 'grid';
    wrap.style.gridTemplateColumns = 'repeat(auto-fit,minmax(220px,1fr))';
    wrap.style.gap = '12px';

    const countryLabel = document.createElement('label');
    countryLabel.innerHTML = '<span>Pays</span>';
    const countrySel = document.createElement('select'); countrySel.name='pays_select';
    COUNTRIES.forEach(c=>{ const o=document.createElement('option'); o.value=c.code; o.textContent=c.name; o.dataset.dial=c.dial; o.dataset.name=c.name; o.dataset.iso3=c.iso3; if(c.code==='DZ') o.selected=true; countrySel.appendChild(o); });
    countryLabel.appendChild(countrySel);

    const wilayaLabel = document.createElement('label');
    wilayaLabel.innerHTML = '<span>Wilaya (Algerie)</span>';
    const wilayaSel = document.createElement('select'); wilayaSel.name='wilaya_select';
    const empty = document.createElement('option'); empty.value=''; empty.textContent='Selectionnez une wilaya'; wilayaSel.appendChild(empty);
    WILAYAS.forEach(w=>{ const o=document.createElement('option'); o.value=w; o.textContent=w; wilayaSel.appendChild(o); });
    wilayaLabel.appendChild(wilayaSel);

    // phone row: indicative + number
    const phoneLabel = document.createElement('label');
    phoneLabel.className = 'full';
    phoneLabel.innerHTML = '<span>Telephone</span>';
    const phoneRow = document.createElement('div');
    phoneRow.style.display = 'grid';
    phoneRow.style.gridTemplateColumns = '170px 1fr';
    phoneRow.style.gap = '10px';
    const dialSel = document.createElement('select'); dialSel.name='indicatif';
    dialSel.style.fontWeight = '700';
    COUNTRIES.forEach(c=>{ const o=document.createElement('option'); o.value=c.dial; o.textContent=c.iso3 + ' ' + c.dial; o.dataset.code=c.code; if(c.code==='DZ') o.selected=true; dialSel.appendChild(o); });
    // capture original label BEFORE moving input
    const telLabel = telInput ? telInput.closest('label') : null;
    // move existing tel input into row
    const telWrap = document.createElement('div');
    if (telInput) {
      telInput.style.width='100%';
      telInput.placeholder = 'Numero de telephone';
      telWrap.appendChild(telInput);
    }
    phoneRow.append(dialSel, telWrap);
    phoneLabel.appendChild(phoneRow);

    // hide original pays input but keep it for submission
    paysInput.type = 'hidden';
    paysInput.value = 'Algerie';
    const paysLabel = paysInput.closest('label');
    if (paysLabel) { paysLabel.style.display='none'; paysLabel.after(wrap); } else { paysInput.after(wrap); }
    wrap.append(countryLabel, wilayaLabel);

    if (telLabel) { telLabel.replaceWith(phoneLabel); }

    function sync(){
      const code = countrySel.value;
      const c = COUNTRIES.find(x=>x.code===code) || COUNTRIES[0];
      wilayaLabel.style.display = code==='DZ' ? '' : 'none';
      // set dial select by matching country code
      let found = false;
      for (let i=0;i<dialSel.options.length;i++){
        const o = dialSel.options[i];
        if (o.dataset.code === code) { dialSel.selectedIndex = i; found = true; break; }
      }
      if (!found) dialSel.value = c.dial;
      if (code==='DZ') {
        paysInput.value = wilayaSel.value ? ('Algerie - ' + wilayaSel.value) : 'Algerie';
      } else {
        paysInput.value = c.name;
      }
      if (telInput) {
        const v = telInput.value.trim();
        const m = v.match(/^\+\d+\s*/);
        const rest = m ? v.slice(m[0].length) : v.replace(/^\+?\d*\s*/,'');
        // only auto-replace prefix when user hasn't typed a real number
        if (!rest) telInput.value = c.dial + ' ';
      }
    }
    countrySel.addEventListener('change', sync);
    wilayaSel.addEventListener('change', sync);
    dialSel.addEventListener('change', ()=>{
      const opt = dialSel.options[dialSel.selectedIndex];
      const dial = dialSel.value;
      // sync country select if matching
      if (opt && opt.dataset.code) { countrySel.value = opt.dataset.code; sync(); }
      if (telInput) {
        const v = telInput.value.trim();
        const m = v.match(/^\+\d+\s*/);
        telInput.value = dial + ' ' + (m ? v.slice(m[0].length) : v.replace(/^\+?\d*\s*/,''));
        telInput.focus();
      }
    });
    if (telInput && !telInput.value.trim()) telInput.value = '+213 ';
    sync();
  }

  document.querySelectorAll('form[data-send]').forEach(enhanceForm);
})();
