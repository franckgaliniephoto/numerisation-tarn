#!/usr/bin/env bash
# Bascule le site vers un nouveau nom de domaine.
#
#   ./scripts/set-domain.sh numerisationtarn.fr
#
# À NE LANCER QU'APRÈS avoir vérifié que le domaine répond réellement
# (voir README, § « Brancher un nom de domaine »). Une adresse canonique
# qui pointe vers un domaine inexistant fait sortir le site de l'index.
set -euo pipefail

if [ $# -ne 1 ]; then
  echo "Usage : $0 <domaine>        exemple : $0 numerisationtarn.fr" >&2
  exit 1
fi

DOMAIN="${1#https://}"; DOMAIN="${DOMAIN#http://}"; DOMAIN="${DOMAIN%/}"
NEW="https://${DOMAIN}/"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

OLD="$(grep -oE 'https://[a-z0-9.-]+\.github\.io/numerisation-tarn/|https://[a-z0-9.-]+/' index.html \
        | grep -m1 -oE 'https://[^"]+/' || true)"
OLD="$(sed -n 's|.*<link rel="canonical" href="\([^"]*\)".*|\1|p' index.html | head -1)"

if [ -z "$OLD" ]; then echo "Adresse actuelle introuvable dans index.html" >&2; exit 1; fi
if [ "$OLD" = "$NEW" ]; then echo "Le site utilise déjà $NEW — rien à faire."; exit 0; fi

echo "Ancienne adresse : $OLD"
echo "Nouvelle adresse : $NEW"
echo

FILES=(index.html 404.html sitemap.xml robots.txt llms.txt README.md
       numerisation-vhs-albi.html numerisation-super-8-tarn.html
       numerisation-diapositives-negatifs-albi.html scripts/guides_lib.py)

for f in "${FILES[@]}"; do
  [ -f "$f" ] || continue
  before=$(grep -c -F "$OLD" "$f" || true)
  [ "$before" -eq 0 ] && continue
  # Remplace l'adresse absolue
  python3 - "$f" "$OLD" "$NEW" <<'PY'
import sys
path, old, new = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(path, encoding='utf-8').read()
open(path, 'w', encoding='utf-8').write(s.replace(old, new))
PY
  printf '  %-46s %3d remplacement(s)\n' "$f" "$before"
done

# Les liens racine de la page 404 : /numerisation-tarn/... devient /...
if [ -f 404.html ]; then
  python3 - <<'PY'
s = open('404.html', encoding='utf-8').read()
n = s.count('"/numerisation-tarn/')
if n:
    s = s.replace('"/numerisation-tarn/', '"/')
    open('404.html', 'w', encoding='utf-8').write(s)
    print('  404.html : %d lien(s) racine corrigé(s)' % n)
PY
fi

# Fichier CNAME : c'est lui qui déclare le domaine personnalisé à GitHub Pages
echo "$DOMAIN" > CNAME
echo "  CNAME                                          -> $DOMAIN"

echo
echo "Terminé. Vérifiez puis publiez :"
echo "  git add -A && git commit -m 'Bascule le site vers $DOMAIN' && git push"
echo
echo "Ensuite, sur GitHub : Settings > Pages > Custom domain doit afficher"
echo "$DOMAIN, puis cochez « Enforce HTTPS » dès que le certificat est émis."
echo "Enfin, créez une nouvelle propriété dans Search Console pour $DOMAIN"
echo "et soumettez-y ${NEW}sitemap.xml."
