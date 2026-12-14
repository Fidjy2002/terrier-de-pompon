# Le terrier de Pompon

Jeux éducatifs de maths, de français et de logique pour le CE1, avec Pompon le lapin (dont « La fusée de Pompon », une initiation aux ET, OU, PAS).
Site statique en HTML/CSS/JS, sans dépendance, installable comme application (PWA) et jouable hors ligne.

**Jouer :** https://fidjy2002.github.io/terrier-de-pompon/

## Installer sur une tablette ou un téléphone

- **iPad / iPhone** : ouvrir le lien dans Safari, bouton Partager, puis « Sur l'écran d'accueil ».
- **Android** : ouvrir le lien dans Chrome, menu ⋮, puis « Installer l'application » (ou « Ajouter à l'écran d'accueil »).

Après la première ouverture, le jeu marche sans connexion. La progression reste enregistrée sur l'appareil (localStorage).

## Organisation

- `source/terrier-de-pompon.html` : le jeu en un seul fichier, jouable tel quel (double-clic, sans serveur).
- `index.html`, `sw.js` : générés par `python3 outils/build.py` à partir de la source (polices locales, manifest, service worker).
- `manifest.webmanifest`, `icons/`, `fonts/` : fichiers de la PWA.

## Publier une nouvelle version

1. Remplacer `source/terrier-de-pompon.html` par la nouvelle version.
2. Lancer `python3 outils/build.py` (recalcule la version du cache).
3. Committer et pousser sur `main` : GitHub Pages republie en une minute, et les appareils récupèrent la mise à jour à la prochaine ouverture avec connexion.
