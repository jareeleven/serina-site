import re
def sub(f,a,b,c=1):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,c))

# --- données
s=open('data.py').read()
def add(after,line):
    global s
    i=s.index(f' ("{after}"'); j=s.index('\n',i)+1; s=s[:j]+line+'\n'+s[j:]
add("penne-500g",' ("penne-400g", "pates", "penne", "400 g", ("Penne", "Penne", "بيني")),')
add("penne-400g",' ("macaroni-ressort-500g", "pates", "ressort", "500 g", ("Macaroni ressort", "Spiral macaroni", "معكرونة حلزونية")),')
add("spaghetti-1-7-500g",' ("spaghetti-1-7-250g", "pates", "spaghetti", "250 g", ("Spaghetti 1.7", "Spaghetti 1.7", "سباغيتي 1.7")),')
add("spaghetti-1-2-250g",' ("spaghetti-1-2-500g", "pates", "spaghetti", "500 g", ("Spaghetti 1.2", "Spaghetti 1.2", "سباغيتي 1.2")),')
oil="".join(f' ("huile-tournesol-{n}l", "huiles", "huile", "{n} L", ("Huile de tournesol", "Sunflower oil", "زيت دوار الشمس")),\n' for n in (1,3,5,10))
s=s.rstrip()[:-1]+oil+' ("sucre", "sucre", "sucre", "", ("Sucre", "Sugar", "سكر")),\n]\n'
s=s.replace('("+213552758103", "+213 552 75 81 03"),','("+213552758103", "+213 552 75 81 03"), ("+213560056737", "+213 560 05 67 37"),')
s+='''
EMAILS = [EMAIL, "sect@hba-serina.com", "serina.hba@yahoo.fr", "hba-serina@yahoo.fr"]
TEAM = [("Koceila Merar", "r1", "+213560068647"), ("Derrouiche Youcef", "r2", "+213771996056"), ("Bougueteb Assia", "r3", "+213560056737"), ("Hocine Mekdad", "r4", "+213774180998")]
SOCIAL = [("Facebook", "https://www.facebook.com/Hba-serina-101403241898171"), ("Twitter / X", "https://twitter.com/HbaSerina")]
RECIPES = [("3Lff5Qjz4YI", ("Spaghetti au fromage", "Spaghetti with cheese", "سباغيتي بالجبن")), ("049t9gXixMg", ("Penne au fromage", "Penne with cheese", "بيني بالجبن")),
 ("tLnoCXXPItA", ("Spaghetti aux crevettes", "Prawn spaghetti", "سباغيتي بالجمبري")), ("7t7ZBJhcNq0", ("Couscous à la viande de veau", "Veal couscous", "كسكس بلحم العجل")),
 ("1PfNvMh9pT4", ("Couscous à la viande de mouton", "Mutton couscous", "كسكس بلحم الغنم")), ("abG8-Je8IT8", ("Couscous végétarien", "Vegetarian couscous", "كسكس نباتي"))]
OLD = "https://www.hba-serina.com/"
LOGO_URL = OLD + "asset/logo/logo-colored.png"
BROCHURE = OLD + "fichiers/catalogue%20serina.pdf"
_L = "produits/lowResolution/"
PHOTOS = {k: OLD + _L + v for k, v in {"couscous-fin-1kg": "couscous%20fin1kg.jpg", "couscous-fin-500g": "couscous-fin-500.jpg", "couscous-moyen-1kg": "couscous1kg.jpg",
 "couscous-moyen-500g": "couscous-moyen-500.jpg", "couscous-gros": "couscous-gros-1kg.jpg", "penne-500g": "penne-500.jpg", "penne-400g": "penne-400.jpg",
 "macaroni-ressort-500g": "ressort-500.jpg", "macaroni-ressort-400g": "ressort-400.jpg", "vermicelle-500g": "vermicelle-500.jpg", "vermicelle-400g": "vermicelle-400.jpg",
 "tube-500g": "tube-500.jpg", "coude-4-500g": "coude4-500.jpg", "spaghetti-1-7-500g": "spaghitti-black500.jpg", "spaghetti-1-7-250g": "spaghitti-black250.jpg",
 "spaghetti-1-2-250g": "spaghiti-250.jpg", "spaghetti-1-2-500g": "spaghiti-500.jpg", "langue-d-oiseau": "oiseau.jpg", "plomb": "plomb.jpg", "sucre": "sucre.jpg"}.items()}
PHOTOS.update({f"huile-tournesol-{n}l": f"{OLD}produits/oil{n}litre{'' if n == 1 else 's'}.jpg" for n in (1, 3, 5, 10)})
'''
open('data.py','w').write(s)

# --- textes
X={
"fr":dict(recipes="Recettes",rec_t="En cuisine avec Serina",rec_d="Spaghetti, penne et couscous en vidéo.",huiles="Huiles de tournesol",sucre="Sucre",oil_d="En bouteilles de 1, 3, 5 et 10 litres.",sugar_d="Le sucre Serina.",oilc="Huile de tournesol",passion="Des produits réalisés avec amour et passion, avec une attention forte portée à la qualité.",
 hist="Le couscous, un héritage partagé",h1="Les historiens en attribuent souvent l'origine aux Berbères d'Afrique du Nord. Le plus ancien couscoussier connu, daté du XIe siècle, a été retrouvé en Kabylie, où le blé était déjà cultivé. Le mot viendrait du berbère « seksu ».",h2="Le plat s'est diffusé autour de la Méditerranée. En 2020, les savoirs et pratiques liés au couscous ont été inscrits par l'UNESCO au patrimoine culturel immatériel, sur proposition notamment de l'Algérie.",h3="Au quotidien comme lors des mariages, des naissances, des cérémonies et de l'Aïd el-Kebir, il symbolise le partage, la solidarité et l'hospitalité.",
 team="Notre équipe",r1="Directeur général",r2="Relations extérieures",r3="Secrétariat",r4="Ressources humaines",inv="Investissement",inv_d="Serina a investi dans plusieurs pays africains pour proposer un produit de qualité accessible à tous les Africains.",idea="Vos idées",idea_d="Une idée pour développer Serina en Afrique ? Écrivez-nous.",goal="Notre objectif",goal_d="Rendre nos produits accessibles aux consommateurs africains.",broch="Brochure officielle",follow="Suivez-nous"),
"en":dict(recipes="Recipes",rec_t="Cooking with Serina",rec_d="Spaghetti, penne and couscous on video.",huiles="Sunflower oils",sucre="Sugar",oil_d="In 1, 3, 5 and 10 litre bottles.",sugar_d="Serina sugar.",oilc="Sunflower oil",passion="Products made with love and passion, with a strong focus on quality.",
 hist="Couscous, a shared heritage",h1="Historians often credit the Berbers of North Africa with its origin. The oldest known couscous steamer, from the 11th century, was found in Kabylie, where wheat was already grown. The word is said to come from the Berber 'seksu'.",h2="The dish spread around the Mediterranean. In 2020 UNESCO listed the knowledge and practices around couscous as intangible cultural heritage, following a nomination that included Algeria.",h3="Eaten every day as well as at weddings, births, ceremonies and Eid al-Adha, it stands for sharing, solidarity and hospitality.",
 team="Our team",r1="General Director",r2="External Relations",r3="Secretariat",r4="Human Resources",inv="Investment",inv_d="Serina has invested in several African countries to offer a quality product accessible to all Africans.",idea="Your ideas",idea_d="An idea to grow Serina in Africa? Write to us.",goal="Our goal",goal_d="Making our products accessible to African consumers.",broch="Official brochure",follow="Follow us"),
"ar":dict(recipes="وصفات",rec_t="في المطبخ مع سيرينا",rec_d="سباغيتي وبيني وكسكس بالفيديو.",huiles="زيوت دوار الشمس",sucre="السكر",oil_d="قارورات سعة 1 و3 و5 و10 لترات.",sugar_d="سكر سيرينا.",oilc="زيت دوار الشمس",passion="منتجات محضرة بحب وشغف مع عناية كبيرة بالجودة.",
 hist="الكسكس، إرث مشترك",h1="كثيرًا ما ينسب المؤرخون أصله إلى الأمازيغ في شمال إفريقيا. وقد عُثر على أقدم كسكاس معروف، ويعود للقرن الحادي عشر، في منطقة القبائل حيث كان القمح يُزرع. ويقال إن الكلمة مشتقة من الأمازيغية «سكسو».",h2="انتشر هذا الطبق حول البحر المتوسط، وفي سنة 2020 أدرجت اليونسكو المعارف والممارسات المرتبطة بالكسكس ضمن التراث الثقافي غير المادي، بملف شاركت فيه الجزائر.",h3="يُؤكل يوميًا وفي الأعراس والولادات والمناسبات وعيد الأضحى، وهو رمز المشاركة والتضامن وكرم الضيافة.",
 team="فريقنا",r1="المدير العام",r2="العلاقات الخارجية",r3="الأمانة",r4="الموارد البشرية",inv="الاستثمار",inv_d="استثمرت سيرينا في عدة بلدان إفريقية لتقديم منتج ذي جودة في متناول كل الأفارقة.",idea="أفكاركم",idea_d="لديكم فكرة لتطوير سيرينا في إفريقيا؟ راسلونا.",goal="هدفنا",goal_d="جعل منتجاتنا في متناول المستهلك الإفريقي.",broch="الكتيّب الرسمي",follow="تابعونا")}
open('i18n.py','a').write("\nX = "+repr(X)+"\nfor _k, _v in X.items(): T[_k].update(_v)\n")

f='build.py'
# logo réel avec repli
sub(f,'''    logo = f'<img src="{base}assets/{LOGO}" alt="Serina">\'''','''    logo = f'<img src="{base}assets/{LOGO}" alt="Serina">' if LOGO != "logo-provisoire.svg" else f'<img src="{LOGO_URL}" alt="Serina" onerror="this.onerror=null;this.src=\\'{base}assets/{LOGO}\\'">\'''')
sub(f,'"installations", "engagements", "professionnel"','"installations", "engagements", "recettes", "professionnel"')
sub(f,'"facilities", "commit", "pro"','"facilities", "commit", "recipes", "pro"')
# photos
sub(f,'''    pic = f'<img src="{base}{img}" alt="{e(n)}" loading="lazy">' if img else ART[shape]''','''    pic = f'<img src="{base}{img}" alt="{e(n)}" loading="lazy">' if img else ART[shape] + f'<img src="{PHOTOS[pid]}" alt="{e(n)}" loading="lazy" onerror="this.remove()">\'''')
sub(f,'''        pic = f'<img src="{base}{img}" alt="{e(n)}">' if img else ART[shape]''','''        pic = f'<img src="{base}{img}" alt="{e(n)}">' if img else ART[shape] + f'<img src="{PHOTOS[pid]}" alt="{e(n)}" onerror="this.closest(\\'section\\').querySelector(\\'.note\\').hidden=false;this.remove()">\'''')
sub(f,'''f"<p class=note>{t['illus']}</p>"''','''f"<p class=note hidden>{t['illus']}</p>"''')
sub(f,'(t["comp"],t["comp_v"]),','*([(t["comp"],t["comp_v"])] if cat in ("pates","couscous") else [(t["comp"],t["oilc"])] if cat=="huiles" else []),')
sub(f,'''f"{n} {fmt} Serina. {t['comp_v']}."''','''f"{n} {fmt} Serina, Oran."''')
# catégories et gammes
sub(f,'("pates","pates")))','("pates","pates"),("huiles","huiles"),("sucre","sucre")))')
sub(f,'<a class="range g3 rv" href="contact.html">{ART["vermicelle"]}<h3>{t["oil"]}</h3><p>{t["oil_d"]}</p></a>','<a class="range g3 rv" href="produits.html#huiles">{ART["huile"]}<h3>{t["huiles"]}</h3><p>{t["oil_d"]}</p></a>\n<a class="range g4 rv" href="produits.html#sucre">{ART["sucre"]}<h3>{t["sucre"]}</h3><p>{t["sugar_d"]}</p></a>')
sub(f,'<a class="btn line" href="assets/catalogue-serina-{lang}.pdf" data-pdf download>{t["dl"]}</a></div></div></section>\'\'\')','<a class="btn line" href="assets/catalogue-serina-{lang}.pdf" data-pdf download>{t["dl"]}</a><a class="btn line" href="{BROCHURE}" target="_blank" rel="noopener">{t["broch"]}</a></div></div></section>\'\'\')')
# entreprise, recettes, services, contact
sub(f,'    chips = "".join','''    team = "".join(f'<article class="box rv"><h3 class="ltr">{n}</h3><p>{t[r]}</p><p><a class="ltr" href="tel:{p}">{dict(PHONES)[p]}</a></p></article>' for n,r,p in TEAM)
    ti, de, bo = out["entreprise"]
    out["entreprise"] = (ti, de, bo + f'<section><div class="wrap split"><div class="rv"><h2>{t["hist"]}</h2></div><div class="rv"><p>{t["h1"]}</p><p>{t["h2"]}</p><p>{t["h3"]}</p></div></div></section><section class="cream"><div class="wrap"><h2 class="rv">{t["team"]}</h2><p class="rv">{t["passion"]}</p><div class="grid">{team}</div></div></section>')
    vids = "".join(f'<article class="card rv"><iframe src="https://www.youtube-nocookie.com/embed/{v}" title="{e(n[idx])}" loading="lazy" allowfullscreen style="width:100%;aspect-ratio:16/9;border:0"></iframe><div class="card-b"><h3>{e(n[idx])}</h3></div></article>' for v,n in RECIPES)
    out["recettes"] = (t["recipes"], t["rec_d"], head(t, t["recipes"], t["rec_t"], t["rec_d"]) + f'<section style="padding-top:0"><div class="wrap"><div class="grid">{vids}</div></div></section>')
    chips = "".join''')
sub(f,'<section class="cream" id="form">','<section><div class="wrap"><div class="grid" style="margin-top:0">{"".join(f"<article class=\\\'box rv\\\'><h3>{t[a]}</h3><p>{t[a+chr(95)+chr(100)]}</p></article>" for a in ("inv","idea","goal"))}</div></div></section><section class="cream" id="form">')
sub(f,'    q = "Rue Boushaba Abdellah Hai El Badr Oran".replace(" ", "+")','''    q = "35.679529,-0.664106"
    mails = "".join(f'<p><a class="ltr" href="mailto:{m}">{m}</a></p>' for m in EMAILS[1:]) + f'<p>{t["follow"]} : ' + " · ".join(f'<a href="{u}" rel="noopener" target="_blank">{n}</a>' for n,u in SOCIAL) + "</p>"''')
sub(f,'<p><a href="mailto:{EMAIL}">{EMAIL}</a></p><h3 style','<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>{mails}<h3 style')
# formes huile et sucre
sub(f,'    if shape in ("fin", "moyen", "gros"):','''    if shape == "huile":
        s.append('<rect x="85" y="18" width="30" height="18" rx="4" fill="#0f3b2a"/><path d="M84 36h32c0 18 24 24 24 50v82q0 14-14 14H74q-14 0-14-14V86c0-26 24-32 24-50Z" fill="#f4c23c" stroke="#c98c1c" stroke-width="2"/><rect x="60" y="102" width="80" height="44" fill="#fdfcf8"/><circle cx="100" cy="124" r="13" fill="#e8b23a"/><path d="M74 66v90" stroke="#fff" stroke-width="6" opacity=".5" stroke-linecap="round"/>')
    elif shape == "sucre":
        for x, y in ((52,110),(104,116),(78,68),(130,78),(40,62),(100,28)):
            s.append(f'<g transform="translate({x} {y}) rotate({rnd.uniform(-14,14):.0f})"><rect width="44" height="44" rx="6" fill="#fff" stroke="#cfc7b0" stroke-width="2"/><path d="M8 12h10M24 30h12" stroke="#e5dfcd" stroke-width="3"/></g>')
    elif shape in ("fin", "moyen", "gros"):''')

sub('style.css','.shot img{width:100%;height:100%;object-fit:contain;padding:8%}','.shot img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;padding:8%;background:#fff}')
sub('style.css','.shot{aspect-ratio:1;','.shot{position:relative;aspect-ratio:1;')
sub('style.css','.g3{','.g4{background:linear-gradient(160deg,#4f7f9c,#1d3b4f)}.g3{')
sub('style.css','max-width:1100px','max-width:1320px')
sub('style.css','gap:20px;font-size:.9rem','gap:16px;font-size:.86rem')
sub('app.js',"i.src = src; i.alt = name; $('.shot', old)","i.src = src; i.alt = name; $('.shot', old)")
sub('admin.html','<option value="couscous">Couscous</option>','<option value="couscous">Couscous</option><option value="huiles">Huiles</option><option value="sucre">Sucre</option>')

# script de récupération des fichiers officiels
open('recuperer_medias.py','w').write('''# À lancer sur votre ordinateur AVANT de remplacer l'ancien site : python recuperer_medias.py, puis python build.py
import os, urllib.request
from data import PHOTOS, LOGO_URL, BROCHURE
ICI = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(ICI, "produits"), exist_ok=True)
todo = [(LOGO_URL, "logo.png"), (BROCHURE, "brochure-serina.pdf")] + [(u, "produits/%s.jpg" % k) for k, u in PHOTOS.items()]
for url, nom in todo:
    try:
        urllib.request.urlretrieve(url, os.path.join(ICI, nom)); print("OK ", nom)
    except Exception as x:
        print("ÉCHEC", url, x)
''')
# conserver la brochure locale
sub(f,'    urls = []\n','''    if os.path.exists(SRC + "/brochure-serina.pdf"): shutil.copy(SRC + "/brochure-serina.pdf", OUT + "/assets/brochure-serina.pdf")
    urls = []
''')
sub(f,'href="{BROCHURE}"','href="{(base+"assets/brochure-serina.pdf") if os.path.exists(SRC+"/brochure-serina.pdf") else BROCHURE}"')

r='../LISEZ-MOI.md'; s=open(r).read(); s=s[:s.index('## Logo et photos')]+'''## Logo, photos et brochure : À FAIRE AVANT LA MISE EN LIGNE
Le site affiche pour l'instant ceux de l'ancien site (liens vers www.hba-serina.com).
Ces liens casseront quand l'ancien site sera remplacé. Depuis `src/` :
`python recuperer_medias.py`, puis `python build.py`, puis `python extras.py`.

'''+s[s.index('## Administration'):s.index('## À confirmer')]+'''## À confirmer avec SERINA
- Catalogue : 24 références. L'ancien site répétait « coude4-500g » (avec la photo du tube) et « Spaghitti 1.7 500g » : une seule fiche chacun.
- Format du couscous gros (le nom du fichier photo indique 1 kg, la page ne le dit pas), de la langue d'oiseau, du plomb et du sucre.
- Équipe, numéros directs et les 4 e-mails toujours valables.
- Carte : les coordonnées de l'ancien site pointent sur un lieu nommé « Room Care Hai El Badr ».
- Mention « disponible 24 h/24 » de l'ancien site : non reprise.
- Histoire du couscous : la partie sur l'inscription à l'UNESCO (2020) a été mise à jour.
- Histoire de l'entreprise (dates), usine, processus, certifications : rien de détaillé relevé.
- Brochure emballage (la page emballages.html n'a pas pu être relue en entier).
- Redirection de l'ancienne adresse /emballages.html.
- Relecture des textes arabes et anglais.
'''
open(r,'w').write(s)
