#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extraction du contenu de l'ancien site https://www.hba-serina.com/
- Télécharge logo, photos produits, photos équipe, images, brochure PDF, emballages
- Exporte le texte extrait dans contenu-extrait.md
Usage: python extraire_ancien_site.py
"""
import os, re, time, json, urllib.request, urllib.parse, html
from pathlib import Path

BASE = "https://www.hba-serina.com/"
OUT = Path(__file__).parent / "extraction-ancien-site"
IMG_OUT = OUT / "images"
PDF_OUT = OUT / "pdf"
TXT_OUT = OUT / "texte"
for p in [IMG_OUT, PDF_OUT, TXT_OUT, IMG_OUT / "produits", IMG_OUT / "equipe", IMG_OUT / "emballages", IMG_OUT / "divers"]:
    p.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

def fetch_bytes(url):
    url = urllib.parse.urljoin(BASE, url)
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read(), r.geturl()

def download(url, dest: Path):
    if dest.exists() and dest.stat().st_size > 0:
        print(f"  = deja   {dest.name}")
        return True
    try:
        data, final = fetch_bytes(url)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        print(f"  + ok     {dest.relative_to(OUT)} ({len(data)//1024} Ko)")
        return True
    except Exception as e:
        print(f"  ! echec  {url} -> {e}")
        return False

def fetch_text(url):
    data, _ = fetch_bytes(url)
    try:
        return data.decode("utf-8")
    except:
        return data.decode("latin-1", errors="ignore")

def clean_html(raw):
    # very rough text extraction
    raw = re.sub(r'<script[\s\S]*?</script>', ' ', raw, flags=re.I)
    raw = re.sub(r'<style[\s\S]*?</style>', ' ', raw, flags=re.I)
    raw = re.sub(r'<br\s*/?>', '\n', raw, flags=re.I)
    raw = re.sub(r'</(p|div|h1|h2|h3|h4|h5|li|tr|section)>', '\n', raw, flags=re.I)
    text = re.sub(r'<[^>]+>', ' ', raw)
    text = html.unescape(text)
    lines = []
    for line in text.splitlines():
        line = re.sub(r'\s+', ' ', line).strip()
        if line:
            lines.append(line)
    # dedupe consecutive
    out = []
    for l in lines:
        if not out or out[-1] != l:
            out.append(l)
    return '\n'.join(out)

def main():
    print("=== Extraction ancien site SERINA ===")
    # 1. Pages
    pages = {
        "index": BASE,
        "emballages": urllib.parse.urljoin(BASE, "emballages.html"),
    }
    page_texts = {}
    for name, url in pages.items():
        print(f"\n[Page] {name} -> {url}")
        try:
            raw = fetch_text(url)
            (TXT_OUT / f"{name}.html.raw").write_text(raw, encoding="utf-8")
            txt = clean_html(raw)
            (TXT_OUT / f"{name}.txt").write_text(txt, encoding="utf-8")
            page_texts[name] = txt
            print(f"  texte extrait: {len(txt)} caracteres")
        except Exception as e:
            print(f"  ! echec page {url}: {e}")

    # 2. Logo
    print("\n[Logo]")
    download("asset/logo/logo-colored.png", IMG_OUT / "divers" / "logo-colored.png")

    # 3. Brochure PDF
    print("\n[PDF]")
    download("fichiers/catalogue serina.pdf", PDF_OUT / "catalogue-serina.pdf")
    # also try other common names
    download("fichiers/catalogue-serina.pdf", PDF_OUT / "catalogue-serina-alt.pdf")

    # 4. Images hero/about
    print("\n[Images divers]")
    for img in ["asset/img/pasta.jpg", "asset/img/couscous-11.jpg", "asset/img/pasta2.jpg",
                "asset/img/pasta3.jpg", "asset/img/pasta4.jpg", "asset/img/couscous-1%20.jpg",
                "asset/img/couscous-2.jpg", "asset/img/couscous-3.jpg"]:
        name = os.path.basename(urllib.parse.unquote(img))
        download(img, IMG_OUT / "divers" / name)

    # 5. Team
    print("\n[Equipe]")
    for img in ["asset/img/dg.jpg", "asset/img/externe.jpg", "asset/img/secretariat.jpg", "asset/img/ressource.jpg"]:
        download(img, IMG_OUT / "equipe" / os.path.basename(img))

    # 6. Products - from homepage raw
    print("\n[Produits]")
    raw_index = (TXT_OUT / "index.html.raw").read_text(encoding="utf-8") if (TXT_OUT / "index.html.raw").exists() else ""
    # find product image refs
    prod_imgs = re.findall(r'(?:produits/[^"\')\s]+)', raw_index, flags=re.I)
    # normalize and unique
    seen = set()
    clean = []
    for p in prod_imgs:
        p = html.unescape(p)
        # fix spaces
        p_norm = p.replace(' ', '%20')
        if p_norm.lower() not in seen:
            seen.add(p_norm.lower())
            clean.append((p, p_norm))
    for orig, p in clean:
        # keep folder structure hint
        fname = os.path.basename(urllib.parse.unquote(p))
        # prefix lowres to avoid name clash
        sub = "lowres_" if "lowresolution" in p.lower() else ""
        dest = IMG_OUT / "produits" / (sub + fname)
        download(p, dest)
        # also try to grab high-res version if we only saw lowres
        if "lowResolution" in orig or "lowresolution" in orig.lower():
            hi = orig.replace("lowResolution/", "").replace("lowresolution/", "")
            hi_norm = hi.replace(' ', '%20')
            fname_hi = os.path.basename(urllib.parse.unquote(hi))
            download(hi_norm, IMG_OUT / "produits" / fname_hi)

    # 7. Emballages / caisses
    print("\n[Emballages]")
    raw_emb = (TXT_OUT / "emballages.html.raw").read_text(encoding="utf-8") if (TXT_OUT / "emballages.html.raw").exists() else ""
    caisse_imgs = re.findall(r'(?:caisse/[^"\')\s]+)', raw_emb, flags=re.I)
    seen = set()
    for p in caisse_imgs:
        p = html.unescape(p)
        if p.lower() in seen: 
            continue
        seen.add(p.lower())
        download(p, IMG_OUT / "emballages" / os.path.basename(p))

    # 8. Structured content summary
    print("\n[Synthese contenu]")
    summary = []
    summary.append("# Contenu extrait de l'ancien site SERINA (hba-serina.com)\n")
    summary.append("Source: https://www.hba-serina.com/\n")
    summary.append("Date d'extraction: 2026-12-25\n")
    summary.append("\n## Pages extraites\n- Accueil (index)\n- Emballages (emballages.html)\n")
    summary.append("\n## PDF\n- fichiers/catalogue serina.pdf\n")
    summary.append("\n## Textes bruts\nVoir les fichiers dans `texte/` (index.txt, emballages.txt).\n")
    summary.append("\n## Images téléchargées\n")
    for root, dirs, files in os.walk(IMG_OUT):
        for f in sorted(files):
            rel = Path(root, f).relative_to(OUT)
            summary.append(f"- {rel.as_posix()}\n")
    (OUT / "contenu-extrait.md").write_text("".join(summary), encoding="utf-8")

    # manifest
    manifest = {"source": BASE, "pages": list(pages.keys()), "images": [], "pdfs": []}
    for root, dirs, files in os.walk(IMG_OUT):
        for f in files:
            manifest["images"].append(str(Path(root, f).relative_to(OUT).as_posix()))
    for root, dirs, files in os.walk(PDF_OUT):
        for f in files:
            manifest["pdfs"].append(str(Path(root, f).relative_to(OUT).as_posix()))
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\n=== Termine. Dossier: {OUT} ===")
    print(f"Images: {len(manifest['images'])}, PDFs: {len(manifest['pdfs'])}")

if __name__ == "__main__":
    main()
