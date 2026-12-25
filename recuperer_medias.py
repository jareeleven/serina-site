# Récupère le vrai logo, les photos et la brochure de l'ancien site.
# Usage (dans le dossier src) : python recuperer_medias.py
# À lancer AVANT de remplacer l'ancien site. Aucun module à installer.
import os, subprocess, sys, time, urllib.request
from data import PHOTOS, LOGO_URL, BROCHURE

ICI = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(ICI, "produits"), exist_ok=True)

def valide(b, nom):
    if nom.endswith(".pdf"):
        return b.startswith(b"%PDF")
    return b.startswith((b"\xff\xd8", b"\x89PNG", b"GIF8")) or b[8:12] == b"WEBP"

def telecharger(url, nom):
    chemin = os.path.join(ICI, nom)
    if os.path.exists(chemin):
        print("déjà là ", nom); return True
    erreur = ""
    for essai in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                contenu = r.read()
            if not valide(contenu, nom):
                raise ValueError("le serveur n'a pas renvoyé le bon type de fichier")
            with open(chemin, "wb") as f:
                f.write(contenu)
            print("OK      ", nom); return True
        except Exception as x:
            erreur = str(x); time.sleep(2)
    print("ECHEC   ", nom, "|", url, "|", erreur); return False

liste = [(LOGO_URL, "logo.png"), (BROCHURE, "brochure-serina.pdf")]
liste += [(u, "produits/%s.jpg" % k) for k, u in PHOTOS.items()]
echecs = [n for u, n in liste if not telecharger(u, n)]
print("\n%d fichier(s) sur %d récupéré(s)." % (len(liste) - len(echecs), len(liste)))
print("Reconstruction du site...")
subprocess.run([sys.executable, os.path.join(ICI, "build.py")], check=True)
