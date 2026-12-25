# Recrée les catalogues PDF (avec les photos si elles sont présentes).
# Une seule fois : pip install playwright  puis  playwright install chromium
import base64, html, os, shutil
from playwright.sync_api import sync_playwright
from build import *

def visuel(p):
    img = image_of(p[0])
    if not img: return ART[p[2]]
    with open(os.path.join(SRC, img[7:]), "rb") as f:
        return '<img src="data:image/jpeg;base64,%s">' % base64.b64encode(f.read()).decode()

def cat_html(l):
    t = T[l]; i = ["fr","en","ar"].index(l)
    cards = "".join(f'<div class=c>{visuel(p)}<b>{html.escape(p[4][i])}</b><span>{p[3] or t["ondemand"]}</span></div>' for p in PRODUCTS)
    tel = " · ".join(f'<bdi dir=ltr>{b}</bdi>' for a,b in PHONES)
    return f'''<html lang={l} dir={t["dir"]}><meta charset=utf-8><style>body{{font-family:Georgia,"Segoe UI",serif;color:#0f3b2a;margin:0}}h1{{font-size:30px;margin:0 0 6px}}.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:18px 0}}.c{{border:1px solid #ddd6bf;border-radius:14px;padding:8px;text-align:center;break-inside:avoid;font-size:13px}}svg,img{{width:110px;height:110px;object-fit:contain;display:block;margin:auto}}b,span{{display:block}}p{{font-size:12px;line-height:1.6}}</style>
<h1>Serina - {t["catalogue"]}</h1><p>{t["lead"]}</p><div class=g>{cards}</div><p><bdi dir=ltr>{ADDRESS}</bdi><br>{EMAIL}<br>{tel}</p></html>'''

os.makedirs(os.path.join(SRC, "pdf"), exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for l in LANGS:
        pg.set_content(cat_html(l))
        cible = os.path.join(SRC, "pdf", f"catalogue-serina-{l}.pdf")
        pg.pdf(path=cible, format="A4", print_background=True, margin=dict(top="14mm", bottom="14mm", left="12mm", right="12mm"))
        shutil.copy(cible, os.path.join(OUT, "assets"))
    b.close()
print("Catalogues PDF créés.")
