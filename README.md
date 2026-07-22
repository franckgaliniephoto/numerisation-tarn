# Site vitrine — Numérisation VHS, Super 8, argentique · Albi / Tarn

Page unique, statique, sans dépendance ni formulaire. 42 Ko, se charge quasi instantanément (la vitesse est un critère de classement Google).

**Fichiers :** `index.html` · `robots.txt` · `sitemap.xml` · `favicon.svg`

---

## 1. Mise en ligne sur GitHub Pages (10 minutes)

1. Sur github.com : **New repository** → nom `numerisation-tarn` → **Public** → *Create*.
2. **Add file → Upload files** → glissez les 4 fichiers → *Commit changes*.
3. **Settings → Pages** → Source : `Deploy from a branch` → Branch : `main` / dossier `/ (root)` → *Save*.
4. Deux minutes plus tard le site est en ligne sur `https://VOTRE-PSEUDO.github.io/numerisation-tarn/`.

### Important : utilisez plutôt un sous-domaine de votre domaine actuel

`franckgphotographie.fr` a déjà une ancienneté et une réputation aux yeux de Google. Un `github.io` tout neuf repart de zéro et mettra des mois à se positionner. Le sous-domaine récupère une partie de cette confiance immédiatement.

1. Chez votre hébergeur de domaine, créez un enregistrement **CNAME** : `numerisation` → `VOTRE-PSEUDO.github.io`
2. Dans **Settings → Pages → Custom domain**, saisissez `numerisation.franckgphotographie.fr`, cochez **Enforce HTTPS**.

C'est l'adresse déjà inscrite dans les fichiers — si vous la gardez, vous n'avez rien à modifier.

### Si vous choisissez une autre adresse

Remplacez-la partout d'un coup (Mac/Linux, dans le dossier des fichiers) :

```bash
sed -i '' 's|https://numerisation.franckgphotographie.fr|https://VOTRE-ADRESSE|g' index.html robots.txt sitemap.xml
```

Elle apparaît dans la balise `canonical`, les balises Open Graph, le sitemap et les données structurées : si l'une est fausse, Google se retrouve avec deux adresses concurrentes pour la même page, ce qui coûte des positions.

---

## 2. À vérifier avant de publier

Ces points sont signalés par des commentaires `<!-- ... -->` dans `index.html` :

| Élément | Où | Pourquoi |
|---|---|---|
| **Horaires** | section *Infos pratiques* **et** bloc JSON-LD en bas | Vos deux pages actuelles ne donnent pas les mêmes horaires. Ils doivent être identiques ici, sur Google Business Profile et sur franckgphotographie.fr. |
| **Formats traités** | cartes de la section *Prestations* | J'ai listé les formats habituels d'un labo. Retirez ce que vous ne faites pas : une promesse non tenue génère des appels perdus et de mauvais avis. |
| **Coordonnées GPS** | JSON-LD (`43.9582 / 2.2272`) | Approximatives. Clic droit sur votre studio dans Google Maps → les coordonnées exactes s'affichent. |
| **Réseaux sociaux** | pied de page + `sameAs` | Vérifiez les deux URLs. |

---

## 3. Ce qui décide réellement de votre position

Autant être clair : personne ne peut garantir la première place, et un site seul ne suffit jamais à l'obtenir. Sur une recherche comme « numériser VHS Albi », Google affiche d'abord **trois fiches d'établissement avec une carte** — le *pack local* — et seulement ensuite les sites web. Ce pack capte l'essentiel des clics. Il se joue à 80 % sur votre **fiche Google Business Profile**, pas sur votre site.

Le site que vous avez ici est optimisé au maximum de ce qu'un site peut faire : structure sémantique, données structurées LocalBusiness + FAQPage, mots-clés placés dans les titres, contenu long et original, chargement rapide, mobile. C'est la moitié du travail. Voici l'autre moitié, par ordre d'impact.

### a) Votre fiche Google Business Profile — le levier n°1

Votre fiche existe déjà (4,9/5, une vingtaine d'avis : c'est un excellent point de départ, beaucoup de concurrents n'ont pas ça).

- **Ajoutez les catégories secondaires** : *Service de transfert vidéo*, *Laboratoire photo*, *Développement et tirage photo*. Sans ces catégories, Google ne sait pas que vous numérisez — il vous classe uniquement comme photographe, et vous n'apparaissez pas sur ces recherches.
- **Ajoutez les services** un par un dans l'onglet Services : « Numérisation VHS », « Numérisation Super 8 », « Développement pellicule », « Transfert vinyle sur clé USB »…
- **Mettez le lien** vers ce nouveau site dans le champ « Site web » ou en lien secondaire.
- **Publiez un post par semaine** avec une photo (une pile de cassettes, un projecteur Super 8, une planche de diapos). Les fiches actives sont favorisées.
- **Photos réelles** : la vitrine, l'intérieur, le matériel de numérisation. C'est le premier critère de clic.

### b) Les avis qui contiennent les bons mots

Un avis qui dit « il a numérisé mes 30 VHS, super travail » vaut, pour ce mot-clé, plus que n'importe quelle optimisation technique. Quand un client vient récupérer sa clé USB, c'est le meilleur moment pour lui demander de préciser **ce qu'il a fait numériser** dans son avis. Visez un ou deux avis de ce type par mois, sur la durée.

### c) La cohérence de vos coordonnées (NAP)

Le nom, l'adresse et le téléphone doivent être écrits **exactement pareil** partout : Google Business, PagesJaunes, Mappy, Facebook, votre site actuel, ce site. Le moindre écart (« 23 Av. » vs « 23 avenue ») affaiblit le signal local. Vous êtes déjà présent sur PagesJaunes et Mappy : vérifiez-les.

### d) Un lien depuis votre site actuel

Ajoutez sur `franckgphotographie.fr` un lien bien visible vers ce nouveau site, avec un texte de lien explicite : **« Numérisation VHS, Super 8 et diapositives »** — pas « cliquez ici ». C'est un lien gratuit et de qualité, depuis un domaine déjà connu de Google.

### e) Search Console

Créez un compte sur [search.google.com/search-console](https://search.google.com/search-console), ajoutez le site, envoyez `sitemap.xml`. Vous verrez alors les vraies requêtes qui vous amènent des visiteurs — souvent surprenantes — et pourrez ajuster le texte en conséquence.

---

## 4. Trois ajouts qui feraient encore la différence

1. **Des tarifs indicatifs.** « prix numérisation VHS » est l'une des recherches les plus fréquentes du secteur. Une page sans aucun prix perd ces visiteurs. Même une fourchette (« à partir de X € la cassette ») suffit à retenir la visite.
2. **Des photos réelles.** Le site n'utilise aujourd'hui aucune image : c'est excellent pour la vitesse, mais une photo de votre banc de numérisation ou d'une pile de bobines rassure énormément sur ce type de service. Placez les fichiers dans un dossier `images/`, en `.webp` de moins de 200 Ko, avec un attribut `alt` descriptif (« banc de numérisation Super 8 au studio de Saint-Juéry »).
3. **Un avant/après.** Une image extraite d'une VHS abîmée à côté de la version nettoyée : c'est l'argument le plus convaincant, et le plus partagé.

---

## 5. Modifier le site plus tard

Tout est dans `index.html` — texte, styles et données structurées dans un seul fichier. Sur GitHub, cliquez sur le fichier puis sur l'icône crayon, modifiez, *Commit*. Le site est mis à jour en une minute.

Si vous changez une réponse de la FAQ, pensez à la modifier **aux deux endroits** : dans le texte visible et dans le bloc `FAQPage` en bas de fichier. Les deux doivent dire la même chose, sinon Google ignore les données structurées.
