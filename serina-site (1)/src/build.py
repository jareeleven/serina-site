import json, math, os, random, shutil, html
from data import *
from i18n import T

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(SRC, "..", "site")
DOMAIN = "https://www.hba-serina.com"
LANGS = ["fr", "ar", "en"]
e = html.escape

# ---------- illustrations originales des formes ----------
def art(shape):
    rnd = random.Random(shape); s = []
    W, D = "#f0bd45", "#c98c1c"
    def scatter(n, fn):
        for i in range(n):
            a = i * 2.39996; r = 82 * math.sqrt((i + .5) / n)
            fn(100 + r * math.cos(a), 100 + r * math.sin(a), rnd.uniform(0, 360))
    if shape == "huile":
        s.append('<rect x="85" y="18" width="30" height="18" rx="4" fill="#0f3b2a"/><path d="M84 36h32c0 18 24 24 24 50v82q0 14-14 14H74q-14 0-14-14V86c0-26 24-32 24-50Z" fill="#f4c23c" stroke="#c98c1c" stroke-width="2"/><rect x="60" y="102" width="80" height="44" fill="#fdfcf8"/><circle cx="100" cy="124" r="13" fill="#e8b23a"/><path d="M74 66v90" stroke="#fff" stroke-width="6" opacity=".5" stroke-linecap="round"/>')
    elif shape == "sucre":
        for x, y in ((52,110),(104,116),(78,68),(130,78),(40,62),(100,28)):
            s.append(f'<g transform="translate({x} {y}) rotate({rnd.uniform(-14,14):.0f})"><rect width="44" height="44" rx="6" fill="#fff" stroke="#cfc7b0" stroke-width="2"/><path d="M8 12h10M24 30h12" stroke="#e5dfcd" stroke-width="3"/></g>')
    elif shape in ("fin", "moyen", "gros"):
        n, sz = {"fin": (320, 4), "moyen": (180, 5.6), "gros": (90, 8.2)}[shape]
        scatter(n, lambda x, y, a: s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{sz}" ry="{sz*.78}" transform="rotate({a:.0f} {x:.1f} {y:.1f})" fill="{rnd.choice([W,"#e8ae2f","#f8d171"])}" stroke="{D}" stroke-width=".6"/>'))
    elif shape in ("plomb", "orzo"):
        rx, ry = (8, 8) if shape == "plomb" else (10, 4.4)
        scatter(70, lambda x, y, a: s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" transform="rotate({a:.0f} {x:.1f} {y:.1f})" fill="{W}" stroke="{D}" stroke-width="1.2"/>'))
    elif shape in ("penne", "tube"):
        def one(x, y, a):
            p = "M-24-9L16-9 26 9-14 9Z" if shape == "penne" else "M-18-10H18V10H-18Z"
            lines = '<path d="M-17-3H18M-12 3H22" stroke="#d99b26" stroke-width="2" fill="none"/>' if shape == "penne" else f'<ellipse cx="18" rx="5" ry="10" fill="{D}"/>'
            s.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})"><path d="{p}" fill="{W}" stroke="{D}" stroke-width="1.5"/>{lines}</g>')
        scatter(17, one)
    elif shape in ("coude", "ressort"):
        def one(x, y, a):
            p = "M-16 8C-14-16 14-16 16 8" if shape == "coude" else "M-24 0q6-14 12 0t12 0t12 0t12 0"
            s.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})" fill="none" stroke-linecap="round"><path d="{p}" stroke="{D}" stroke-width="13"/><path d="{p}" stroke="{W}" stroke-width="9"/></g>')
        scatter(17, one)
    elif shape == "spaghetti":
        for i in range(34):
            o = (i - 17) * 2.1
            s.append(f'<path d="M{40+o:.1f} {176+o*.35:.1f}L{128+o*1.5:.1f} {22+o*.7:.1f}" stroke="{W if i%3 else D}" stroke-width="2.3" stroke-linecap="round"/>')
        s.append('<path d="M57 98L111 130" stroke="#c8432b" stroke-width="13" stroke-linecap="round"/>')
    else:
        for i in range(60):
            cx, cy = 100 + rnd.uniform(-28, 28), 100 + rnd.uniform(-28, 28); r = rnd.uniform(24, 56); a = rnd.uniform(0, 360)
            s.append(f'<path d="M{cx-r:.0f} {cy:.0f}a{r:.0f} {r*.6:.0f} {a:.0f} 1 1 {r*1.7:.0f} {r*.4:.0f}" fill="none" stroke="{rnd.choice([W,D,"#f8d171"])}" stroke-width="2.2"/>')
    return f'<svg viewBox="0 0 200 200" aria-hidden="true">{"".join(s)}</svg>'

ART = {k: art(k) for k in sorted({p[2] for p in PRODUCTS})}

def logo_src():
    for n in ("logo.svg", "logo.png", "logo.webp", "logo.jpg"):
        if os.path.exists(os.path.join(SRC, n)): return n
LOGO = logo_src()
if not LOGO:  # logotype provisoire
    open(os.path.join(SRC, "logo-provisoire.svg"), "w", encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 80" width="260" height="80"><text x="130" y="58" text-anchor="middle" font-family="Georgia,serif" font-size="56" font-weight="700" fill="#0f3b2a">Serina</text><path d="M62 70q68 12 136 0" fill="none" stroke="#e8b23a" stroke-width="5" stroke-linecap="round"/></svg>')
    LOGO = "logo-provisoire.svg"

def image_of(pid):
    for x in ("webp", "png", "jpg"):
        if os.path.exists(os.path.join(SRC, "produits", f"{pid}.{x}")): return f"assets/produits/{pid}.{x}"

PAGES = ["index", "entreprise", "produits", "installations", "engagements", "recettes", "professionnel", "contact"]
NAVK = ["home", "company", "products", "facilities", "commit", "recipes", "pro", "contact"]

def url(lang, page):
    path = "" if lang == "fr" else lang + "/"
    return path + ("" if page == "index" else page + ".html")

def layout(lang, page, title, desc, body, extra=""):
    t = T[lang]; base = "" if lang == "fr" else "../"
    if page.startswith("produit-"): base = base
    slogan = "".join(f'<span style="animation-delay:{1.5+i*.14:.2f}s">{w}</span>' for i, w in enumerate(t["tag"].split()))
    nav = "".join(f'<a href="{p}.html"{" aria-current=page" if p==page else ""}>{t[k]}</a>' for p, k in zip(PAGES, NAVK))
    langs = "".join(f'<a href="{base}{"" if l=="fr" else l+"/"}{page}.html" lang="{l}"{" aria-current=true" if l==lang else ""}>{dict(fr="FR",ar="ع",en="EN")[l]}</a>' for l in LANGS)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}/{url(l,page)}">' for l in LANGS)
    logo = f'<img src="{base}assets/{LOGO}" alt="Serina">' if LOGO != "logo-provisoire.svg" else f'<img src="{LOGO_URL}" alt="Serina" onerror="this.onerror=null;this.src=\'{base}assets/{LOGO}\'">'
    cfg = json.dumps(dict(lang=lang, base=base, email=EMAIL, t={k: t[k] for k in ("add", "added", "ok", "mail", "err", "ondemand")}), ensure_ascii=False)
    ld = json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": "Serina-Hba", "brand": "Serina", "url": DOMAIN, "email": EMAIL, "telephone": PHONES[0][0], "address": {"@type": "PostalAddress", "streetAddress": "Rue Boushaba Abdellah, Hai El Badr N° 96, lot N° 4", "addressLocality": "Oran", "addressCountry": "DZ"}}, ensure_ascii=False)
    tel = "".join(f'<li><a class="ltr" href="tel:{a}">{b}</a></li>' for a, b in PHONES)
    return f'''<!doctype html>
<html lang="{lang}" dir="{t["dir"]}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | Serina</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{DOMAIN}/{url(lang,page)}">{alts}
<meta property="og:title" content="{e(title)} | Serina"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<meta name="theme-color" content="#0f3b2a"><link rel="icon" href="{base}assets/{LOGO}">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,600;1,600&family=Manrope:wght@400;600;800&family=Tajawal:wght@400;700;800&display=swap" rel="stylesheet">
<script>var h=document.documentElement;h.classList.add('js');setTimeout(function(){{if(!window.SERINA_OK)h.classList.remove('js')}},7000);try{{if(sessionStorage.getItem('intro')&&!/[?&]intro/.test(location.search))h.classList.add('no-intro')}}catch(e){{}}</script>
<link rel="stylesheet" href="{base}assets/style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<div id="intro" aria-hidden="true"><canvas></canvas><div class="stage"><div class="halo"></div><svg class="ring" viewBox="0 0 100 100"><circle class="c1" cx="50" cy="50" r="48" pathLength="100"/><circle class="c2" cx="50" cy="50" r="43" pathLength="100"/><circle class="c3" cx="50" cy="50" r="38" pathLength="100"/></svg><div class="logo-big">{logo}</div></div><div class="slogan">{slogan}</div><div class="track"><div class="fill"></div></div><div class="pc">0 %</div></div><div id="veil" aria-hidden="true"></div>
<a class="skip" href="#main">{t["skip"]}</a><div class="progress"></div>
<header><div class="wrap bar"><a class="logo" href="index.html">{logo}</a><nav>{nav}</nav><div class="langs">{langs}</div><button class="burger" aria-expanded="false">{t["menu"]}</button></div></header>
<main id="main">{body}</main>
<footer><div class="wrap cols"><div><h3>Serina</h3><p>{t["tag"]}</p></div><div><h3>{t["address"]}</h3><p class="ltr">{ADDRESS}</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div><div><h3>{t["call"]}</h3><ul>{tel}</ul></div></div><div class="wrap" style="margin-top:36px;font-size:.85rem">© Serina-Hba. {t["rights"]}</div></footer>
<script>window.SERINA={cfg}</script><script src="{base}assets/firebase-config.js"></script><script defer src="{base}assets/app.js"></script>
</body></html>'''

def head(t, eyebrow, title, text=""):
    return f'<section class="page-head"><div class="wrap rv"><span class="eyebrow">{eyebrow}</span><h1>{title}</h1>{f"<p class=lead>{text}</p>" if text else ""}</div></section>'

def pcard(lang, p, base):
    pid, cat, shape, fmt, names = p; t = T[lang]; n = names[["fr","en","ar"].index(lang)]
    img = image_of(pid)
    pic = f'<img src="{base}{img}" alt="{e(n)}" loading="lazy">' if img else ART[shape] + f'<img src="{PHOTOS[pid]}" alt="{e(n)}" loading="lazy" onerror="this.remove()">'
    return f'<article class="card rv" data-cat="{cat}" data-id="{pid}"><a class="shot" href="{pid}.html" aria-label="{e(t["view"]+" : "+n+" "+fmt)}">{pic}</a><div class="card-b"><h3><a href="{pid}.html">{e(n)}</a></h3><span class="fmt">{fmt or t["ondemand"]}</span><button class="btn" data-add="{e((n+" "+fmt).strip())}">{t["add"]}</button></div></article>'

def form(t, default="devis"):
    opts = "".join(f'<option value="{v}"{" selected" if v==default else ""}>{t[k]}</option>' for v, k in (("devis","f_q"),("partenariat","f_p"),("message","f_c")))
    return f'''<form data-send class="rv"><label class="full">{t["f_type"]}<select name="type">{opts}</select></label>
<label>{t["name"]}<input name="nom" required maxlength="120" autocomplete="name"></label><label>{t["org"]}<input name="societe" maxlength="160" autocomplete="organization"></label>
<label>{t["phone"]}<input name="telephone" type="tel" required maxlength="40" autocomplete="tel" dir="ltr"></label><label>{t["email"]}<input name="email" type="email" maxlength="160" autocomplete="email" dir="ltr"></label>
<label class="full">{t["country"]}<input name="pays" maxlength="120"></label>
<div class="full" hidden><strong>{t["sel"]}</strong><div id="cart"></div></div>
<label class="full">{t["msg"]}<textarea name="message" rows="5" required maxlength="3000"></textarea></label>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="full"><button class="btn">{t["send"]}</button><p role="status" class="note"></p></div></form>'''

def route(t, lang):
    return f'<svg class="route rv" viewBox="0 0 700 260" role="img" aria-label="{e(t["export"])}"><path d="M110 50C250 40 300 200 430 190"/><path d="M110 50C330-10 560 60 590 150"/><circle cx="110" cy="50" r="10"/><circle cx="430" cy="190" r="8"/><circle cx="590" cy="150" r="8"/><text x="80" y="88" text-anchor="middle">{t["oran"]}</text><text x="430" y="228" text-anchor="middle">{t["burkina"]}</text><text x="610" y="190" text-anchor="middle">{t["niger"]}</text></svg>'

def pages(lang):
    t = T[lang]; base = "" if lang == "fr" else "../"; idx = ["fr","en","ar"].index(lang)
    export = f'<section class="dark"><div class="wrap split"><div class="rv"><span class="eyebrow">Export</span><h2>{t["export_t"]}</h2><p class="muted" style="margin-top:18px">{t["export"]}</p><div class="btns"><a class="btn gold" href="professionnel.html">{t["cta2"]}</a></div></div>{route(t,lang)}</div></section>'
    quality = f'<div class="grid">' + "".join(f'<article class="box rv"><h3>{t[a]}</h3><p>{t[b]}</p></article>' for a,b in (("quality","quality_d"),("pack","pack_d"),("hyg","hyg_d"),("certs","certs_d"))) + '</div>'
    sats = "".join(f'<div class="sat s{i+1}">{ART[s]}</div>' for i,s in enumerate(["penne","ressort","coude","spaghetti"]))
    marq = "".join(f'<span>{e(n)}</span>' for n in dict.fromkeys(p[4][idx] for p in PRODUCTS))
    out = {}
    out["index"] = (t["tag"], t["lead"], f'''
<section class="hero"><canvas id="grains" aria-hidden="true"></canvas><div class="wrap hero-grid"><div><span class="eyebrow rv">{t["tag"]}</span><h1 class="rv"><span>{t["h1a"]}</span><span>{t["h1b"]}</span></h1><p class="lead rv">{t["lead"]}</p><div class="btns rv"><a class="btn" href="produits.html">{t["cta"]}</a><a class="btn line" href="professionnel.html">{t["cta2"]}</a></div></div>
<div class="orbit rv"><div class="plate">{ART["moyen"]}</div>{sats}</div></div></section>
<div class="marquee" aria-hidden="true"><div>{marq}{marq}</div></div>
<section><div class="wrap stats"><div class="stat rv"><b data-count="100">100<span>%</span></b>{t["pct"]}</div><div class="stat rv"><b data-count="{len(PRODUCTS)}">{len(PRODUCTS)}<span></span></b>{t["refs"]}</div><div class="stat rv"><b class="ltr">0<span>%</span></b><br>{t["noflour"]}</div></div></section>
<section class="cream"><div class="wrap split"><div class="rv"><span class="eyebrow">Serina</span><h2>{t["about_t"]}</h2></div><div class="rv"><p>{t["about"]}</p><p>{t["about2"]}</p><div class="btns"><a class="btn line" href="entreprise.html">{t["more"]}</a></div></div></div></section>
<section><div class="wrap"><h2 class="rv">{t["ranges"]}</h2><div class="grid">
<a class="range g1 rv" href="produits.html#couscous">{ART["gros"]}<h3>{t["couscous"]}</h3><p>{t["couscous_d"]}</p></a>
<a class="range g2 rv" href="produits.html#pates">{ART["ressort"]}<h3>{t["pates"]}</h3><p>{t["pates_d"]}</p></a>
<a class="range g3 rv" href="produits.html#huiles">{ART["huile"]}<h3>{t["huiles"]}</h3><p>{t["oil_d"]}</p></a>
<a class="range g4 rv" href="produits.html#sucre">{ART["sucre"]}<h3>{t["sucre"]}</h3><p>{t["sugar_d"]}</p></a></div></div></section>
{export}
<section><div class="wrap"><h2 class="rv">{t["commit"]}</h2>{quality}<div class="btns rv"><a class="btn" href="produits.html">{t["catalogue"]}</a><a class="btn line" href="assets/catalogue-serina-{lang}.pdf" data-pdf download>{t["dl"]}</a><a class="btn line" href="{(base+"assets/brochure-serina.pdf") if os.path.exists(SRC+"/brochure-serina.pdf") else BROCHURE}" target="_blank" rel="noopener">{t["broch"]}</a></div></div></section>''')
    values = "".join(f'<article class="box rv"><h3>{t[f"v{i}"]}</h3><p>{t[f"v{i}d"]}</p></article>' for i in (1,2,3))
    out["entreprise"] = (t["company"], t["about"], head(t, t["company"], t["about_t"]) + f'<section><div class="wrap split"><div class="rv"><span class="eyebrow">{t["history"]}</span><h2>Serina-Hba</h2><p style="margin-top:18px">{t["about"]}</p><p>{t["about2"]}</p></div><div class="panel rv">{ART["fin"]}</div></div></section><section class="cream"><div class="wrap"><h2 class="rv">{t["values"]}</h2><div class="grid">{values}</div></div></section>' + export)
    team = "".join(f'<article class="box rv"><h3 class="ltr">{n}</h3><p>{t[r]}</p><p><a class="ltr" href="tel:{p}">{dict(PHONES)[p]}</a></p></article>' for n,r,p in TEAM)
    ti, de, bo = out["entreprise"]
    out["entreprise"] = (ti, de, bo + f'<section><div class="wrap split"><div class="rv"><h2>{t["hist"]}</h2></div><div class="rv"><p>{t["h1"]}</p><p>{t["h2"]}</p><p>{t["h3"]}</p></div></div></section><section class="cream"><div class="wrap"><h2 class="rv">{t["team"]}</h2><p class="rv">{t["passion"]}</p><div class="grid">{team}</div></div></section>')
    vids = "".join(f'<article class="card rv"><iframe src="https://www.youtube-nocookie.com/embed/{v}" title="{e(n[idx])}" loading="lazy" allowfullscreen style="width:100%;aspect-ratio:16/9;border:0"></iframe><div class="card-b"><h3>{e(n[idx])}</h3></div></article>' for v,n in RECIPES)
    out["recettes"] = (t["recipes"], t["rec_d"], head(t, t["recipes"], t["rec_t"], t["rec_d"]) + f'<section style="padding-top:0"><div class="wrap"><div class="grid">{vids}</div></div></section>')
    chips = "".join(f'<button class="chip" data-filter="{k}" aria-pressed="false">{t[v]}</button>' for k,v in (("all","all"),("couscous","couscous"),("pates","pates"),("huiles","huiles"),("sucre","sucre")))
    out["produits"] = (t["products"], t["lead"], head(t, t["catalogue"], t["products"], t["lead"]) + f'<section style="padding-top:20px"><div class="wrap"><div class="tools">{chips}<input id="q" type="search" placeholder="{t["search"]}" aria-label="{t["search"]}"></div><div class="grid" id="catalog" style="margin-top:24px">{"".join(pcard(lang,p,base) for p in PRODUCTS)}</div><p id="none" hidden>{t["none"]}</p><p class="note">{t["illus"]}</p><div class="btns"><a class="btn" href="professionnel.html#form">{t["quote"]}</a><a class="btn line" href="assets/catalogue-serina-{lang}.pdf" data-pdf download>{t["dl"]}</a></div></div></section>')
    gal = "".join(f'<article class="box rv" style="text-align:center">{v}</article>' for v in ART.values())
    out["installations"] = (t["facilities"], t["fac"], head(t, t["facilities"], t["fac_t"], t["fac"]) + f'<section><div class="wrap split"><div class="rv"><span class="eyebrow">{t["seat"]}</span><h2>{t["oran"]}</h2><p class="ltr" style="margin-top:14px">{ADDRESS}</p><p>{t["fac_req"]}</p><div class="btns"><a class="btn" href="contact.html">{t["contact"]}</a></div></div><div class="panel rv">{ART["spaghetti"]}</div></div></section><section class="cream"><div class="wrap"><h2 class="rv">{t["gallery"]}</h2><div class="grid">{gal}</div></div></section>')
    out["engagements"] = (t["commit"], t["quality_d"], head(t, t["commit"], t["quality"], t["quality_d"]) + f'<section style="padding-top:20px"><div class="wrap">{quality}</div></section>' + export)
    pros = "".join(f'<article class="box rv"><h3>{t[a]}</h3><p>{t[b]}</p></article>' for a,b in (("dist","dist_d"),("gros","gros_d"),("part","part_d")))
    boites = "".join(f'<article class="box rv"><h3>{t[a]}</h3><p>{t[a + "_d"]}</p></article>' for a in ("inv","idea","goal"))
    services = f'<section><div class="wrap"><div class="grid" style="margin-top:0">{boites}</div></div></section>'
    out["professionnel"] = (t["pro"], t["pro_d"], head(t, t["pro"], t["pro_t"], t["pro_d"]) + f'<section style="padding-top:0"><div class="wrap"><div class="grid">{pros}</div></div></section>{services}<section class="cream" id="form"><div class="wrap" style="max-width:820px">{form(t)}</div></section>')
    q = "35.679529,-0.664106"
    mails = "".join(f'<p><a class="ltr" href="mailto:{m}">{m}</a></p>' for m in EMAILS[1:]) + f'<p>{t["follow"]} : ' + " · ".join(f'<a href="{u}" rel="noopener" target="_blank">{n}</a>' for n,u in SOCIAL) + "</p>"
    tel = "".join(f'<p><a class="ltr" href="tel:{a}">{b}</a></p>' for a,b in PHONES)
    out["contact"] = (t["contact"], ADDRESS, head(t, t["contact"], t["contact"]) + f'<section style="padding-top:0"><div class="wrap split" style="align-items:start"><div class="rv"><h3>{t["address"]}</h3><p class="ltr">{ADDRESS}</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>{mails}<h3 style="margin-top:28px">{t["call"]}</h3>{tel}<iframe title="Maps" loading="lazy" src="https://maps.google.com/maps?q={q}&output=embed" style="width:100%;height:300px;border:0;border-radius:24px;margin-top:20px"></iframe><p><a href="https://www.google.com/maps/search/?api=1&query={q}" rel="noopener" target="_blank">{t["map"]} ↗</a></p></div>{form(t,"message")}</div></section>')
    for p in PRODUCTS:
        pid, cat, shape, fmt, names = p; n = names[idx]; img = image_of(pid)
        pic = f'<img src="{base}{img}" alt="{e(n)}">' if img else ART[shape] + f'<img src="{PHOTOS[pid]}" alt="{e(n)}" onerror="this.closest(\'section\').querySelector(\'.note\').hidden=false;this.remove()">'
        rows = [(t["brand"],"Serina"),(t["cat"],t[cat]),(t["fmt"],fmt or t["ondemand"]),*([(t["comp"],t["comp_v"])] if cat in ("pates","couscous") else [(t["comp"],t["oilc"])] if cat=="huiles" else []),(t["origin"],t["origin_v"])]
        sim = [x for x in PRODUCTS if x[1]==cat and x[0]!=pid][:4]
        lignes = "".join(f"<tr><th>{a}</th><td>{e(b)}</td></tr>" for a, b in rows)
        note = "" if img else f'<p class=note hidden>{t["illus"]}</p>'
        ajout = e((n + " " + fmt).strip())
        retour, devis, ajouter, proches = t["back"], t["quote"], t["add"], t["similar"]
        cartes = "".join(pcard(lang, x, base) for x in sim)
        out[pid] = (f"{n} {fmt}".strip(), f"{n} {fmt} Serina, Oran.", f'<section style="padding-top:130px"><div class="wrap product"><div class="shot rv">{pic}</div><div class="rv"><a class="muted" href="produits.html">{retour}</a><h1 style="font-size:clamp(2.2rem,5vw,3.8rem);margin-top:14px">{e(n)}</h1><table>{lignes}</table>{note}<div class="btns"><button class="btn" data-add="{ajout}">{ajouter}</button><a class="btn line" href="professionnel.html#form">{devis}</a></div></div></div></section><section class="cream"><div class="wrap"><h2 class="rv">{proches}</h2><div class="grid">{cartes}</div></div></section>')
    return out

def main():
    cfg_path = OUT + "/assets/firebase-config.js"
    ancienne = None
    if os.path.exists(cfg_path):
        with open(cfg_path, encoding="utf-8") as f: ancienne = f.read()
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + "/assets/produits")
    for f in ("style.css", "app.js", LOGO): shutil.copy(os.path.join(SRC, f), OUT + "/assets/" + f)
    for p in PRODUCTS:
        if image_of(p[0]): shutil.copy(os.path.join(SRC, image_of(p[0])[7:]), OUT + "/" + image_of(p[0]))
    open(OUT + "/assets/firebase-config.js", "w", encoding="utf-8").write("// Collez ici la configuration de votre projet Firebase (voir LISEZ-MOI).\n// window.FIREBASE_CONFIG = { apiKey:'', authDomain:'', projectId:'', appId:'' };\n")
    if os.path.exists(SRC + "/brochure-serina.pdf"): shutil.copy(SRC + "/brochure-serina.pdf", OUT + "/assets/brochure-serina.pdf")
    if ancienne:
        with open(cfg_path, "w", encoding="utf-8") as f: f.write(ancienne)
    for l in LANGS:
        pdf = os.path.join(SRC, "pdf", f"catalogue-serina-{l}.pdf")
        if os.path.exists(pdf): shutil.copy(pdf, OUT + "/assets/")
    urls = []
    for lang in LANGS:
        d = OUT if lang == "fr" else f"{OUT}/{lang}"; os.makedirs(d, exist_ok=True)
        for page, (title, desc, body) in pages(lang).items():
            if lang != "fr": body = body.replace('href="assets/', 'href="../assets/')
            open(f"{d}/{page}.html", "w", encoding="utf-8").write(layout(lang, page, title, desc, body))
            urls.append(f"{DOMAIN}/{url(lang,page)}")
    open(OUT + "/sitemap.xml", "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>")
    open(OUT + "/robots.txt", "w", encoding="utf-8").write(f"User-agent: *\nDisallow: /admin.html\nSitemap: {DOMAIN}/sitemap.xml\n")
    shutil.copy(SRC + "/admin.html", OUT + "/admin.html")
    shutil.copy(SRC + "/firestore.rules", OUT + "/../firestore.rules")
    print(len(urls), "pages")

if __name__ == "__main__": main()
