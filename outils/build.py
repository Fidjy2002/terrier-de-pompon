#!/usr/bin/env python3
"""Transforme la page unique du jeu (version fichier seul) en site PWA.

Usage : python3 outils/build.py [source.html]
Par défaut la source est source/terrier-de-pompon.html. Écrit index.html et sw.js
à la racine du dépôt. La source reste jouable seule (double-clic, tablette hors ligne).
"""
import hashlib, json, pathlib, re, sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
source = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE / "source" / "terrier-de-pompon.html"
html = source.read_text(encoding="utf-8")

TETE = """<meta name="theme-color" content="#f26b1d">
<meta name="description" content="Jeux éducatifs de maths et de français pour le CE1, avec Pompon le lapin.">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/svg+xml" href="icons/icon.svg">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Pompon">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="stylesheet" href="fonts/fonts.css">"""

ENREGISTREMENT = """<script>
if ("serviceWorker" in navigator && location.protocol.startsWith("http")) {
  addEventListener("load", () => navigator.serviceWorker.register("sw.js"));
}
</script>
</body>"""

# Polices Google -> polices locales (pour le hors ligne)
html, n = re.subn(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*<link href="https://fonts\.googleapis\.com/[^"]*" rel="stylesheet">', TETE, html)
if n != 1:
    sys.exit("Balises Google Fonts introuvables : vérifier l'en-tête de la source.")
if html.count("</body>") != 1:
    sys.exit("</body> introuvable ou en double.")
html = html.replace("</body>", ENREGISTREMENT)
(RACINE / "index.html").write_text(html, encoding="utf-8")

fichiers = ["./", "manifest.webmanifest", "fonts/fonts.css"]
fichiers += sorted(p.relative_to(RACINE).as_posix() for p in (RACINE / "fonts").glob("*.woff2"))
fichiers += sorted(p.relative_to(RACINE).as_posix() for p in (RACINE / "icons").iterdir() if p.is_file())

h = hashlib.sha256()
for f in ["index.html"] + fichiers[1:]:
    h.update((RACINE / f).read_bytes())
version = h.hexdigest()[:12]

sw = (RACINE / "sw.template.js").read_text(encoding="utf-8")
sw = sw.replace("__VERSION__", version).replace("__FICHIERS__", json.dumps(fichiers, indent=2))
(RACINE / "sw.js").write_text(sw, encoding="utf-8")
print(f"index.html et sw.js écrits (version {version}, {len(fichiers)} fichiers en cache).")
