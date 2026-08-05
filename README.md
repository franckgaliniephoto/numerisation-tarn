# Site vitrine — Numérisation VHS, Super 8, argentique · Albi / Tarn

Page unique, statique, sans dépendance ni formulaire. Elle se charge quasi instantanément (la vitesse est un critère de classement Google).

**Fichiers :** `index.html` · `404.html` · `robots.txt` · `sitemap.xml` · `llms.txt` · `favicon.svg` · `og-numerisation-vhs-super8-albi-tarn.png`

---

## ⚠️ À lire en premier : l'adresse du site

Le site est en ligne à l'adresse **`https://franckgaliniephoto.github.io/numerisation-tarn/`**.

Le sous-domaine `numerisation.franckgphotographie.fr` qui figurait dans les fichiers **n'existe pas** : il n'a aucun enregistrement DNS. Or toutes les balises d'adresse du site pointaient vers lui — `canonical`, Open Graph, sitemap, données structurées.

Concrètement, la page en ligne disait à Google : *« mon adresse officielle n'est pas ici, elle est là-bas »* — en désignant une adresse qui ne répond pas. Une page dans cette situation n'est pas indexée : elle ne peut apparaître sur aucune recherche. C'était, et de loin, le point le plus coûteux du site.

Toutes les adresses ont donc été basculées sur l'URL GitHub Pages réellement en ligne. Le site est désormais indexable **en l'état, sans aucune manipulation de votre part.**

### Si vous voulez malgré tout le sous-domaine (recommandé à terme)

`franckgphotographie.fr` a déjà une ancienneté et une réputation aux yeux de Google. Un `github.io` tout neuf repart de zéro. Le sous-domaine récupérerait une partie de cette confiance — mais il faut d'abord le créer, **dans cet ordre** :

1. Chez votre hébergeur de domaine, créez un enregistrement **CNAME** : `numerisation` → `franckgaliniephoto.github.io`
2. Attendez que l'adresse `numerisation.franckgphotographie.fr` réponde réellement dans un navigateur.
3. Dans **Settings → Pages → Custom domain**, saisissez `numerisation.franckgphotographie.fr`, cochez **Enforce HTTPS**.
4. **Seulement ensuite**, remplacez l'adresse partout, d'un coup :

```bash
sed -i 's|https://franckgaliniephoto.github.io/numerisation-tarn|https://numerisation.franckgphotographie.fr|g' \
  index.html sitemap.xml robots.txt llms.txt 404.html
```

Puis, dans `404.html`, remplacez les liens `/numerisation-tarn/` par `/`.

Ne faites jamais l'étape 4 avant les étapes 1 à 3 : c'est exactement ce qui a mis le site hors index.

---

## 1. Mise en ligne sur GitHub Pages

1. **Settings → Pages** → Source : `Deploy from a branch` → Branch : `main` / dossier `/ (root)` → *Save*.
2. Deux minutes plus tard, le site est en ligne.

---

## 2. Ce qui a été fait pour le référencement

### Corrections techniques

| Point | État |
|---|---|
| Balise `canonical` vers une adresse morte | **Corrigé** — pointe vers l'URL réelle |
| Open Graph, sitemap, données structurées désynchronisés | **Corrigé** — une seule adresse partout |
| Aucune image de partage (`og:image`) | **Ajoutée** — 1200×630, référencée aussi dans le sitemap image |
| Police Google bloquant l'affichage | **Corrigé** — chargement différé, le texte s'affiche immédiatement |
| Pas de page 404 | **Ajoutée** — `404.html`, avec liens de rattrapage |
| Pas de `hreflang` | **Ajouté** — `fr-fr` et `x-default` |

### Contenu ajouté

- Un bloc **« En bref »** en haut de page : adresse, téléphone, horaires, formats traités, restitution, zone desservie. C'est le bloc que Google et les assistants (ChatGPT, Perplexity, AI Overviews) reprennent le plus volontiers, parce qu'il répond à une question sans obliger à lire la page.
- Une section **Tarifs** : ce qui entre dans le calcul du prix. « prix numérisation VHS » est l'une des recherches les plus fréquentes du secteur ; une page qui n'en parle pas du tout perd ces visiteurs. **Il reste à y inscrire vos fourchettes réelles** (voir § 3).
- Un guide **« Reconnaître ce que vous avez trouvé dans le grenier »** : VHS-C, Hi8, MiniDV, Super 8 contre 8 mm, 9,5 mm Pathé, négatif contre diapositive. Ces questions sont très recherchées et personne n'y répond localement.
- Une section **« Qui s'en occupe »** : sans nom, sans visage et sans expérience affichée, Google et les moteurs de réponse n'ont aucun signal de fiabilité à se mettre sous la dent.
- La **FAQ passe de 8 à 19 questions** : prix, délais, confidentialité, qualité obtenue, sauvegarde des fichiers, numérisation offerte, montage, tri des diapositives…
- La **zone desservie** indique les distances approximatives depuis le studio.
- Un **sommaire** en haut de page, qui aide Google à proposer des liens directs vers les sections.

### Données structurées

Le bloc `schema.org` passe de 3 à 14 entités : `WebSite`, `WebPage`, `LocalBusiness`, `Person` (vous), `BreadcrumbList`, `ImageObject`, `HowTo` (le déroulement en 3 étapes), `FAQPage` (19 questions) et **6 fiches `Service`** décrivant chaque prestation séparément, avec sa zone d'intervention.

C'est ce qui permet à Google d'afficher l'adresse, le téléphone et les horaires, et aux assistants IA de citer le studio avec des informations exactes plutôt que de paraphraser approximativement.

### Fichier `llms.txt`

Nouveau fichier destiné aux moteurs de réponse : il résume en texte clair l'ensemble des informations du site (coordonnées, horaires, prestations, formats, zone desservie, points fréquemment demandés). Quand un assistant cherche « où faire numériser une VHS près d'Albi », c'est le genre de fichier qu'il lit en priorité.

`robots.txt` autorise par ailleurs explicitement les robots de ChatGPT, Claude, Perplexity, Gemini, Mistral et Apple.

> **Limite à connaître :** sur une adresse `github.io/numerisation-tarn/`, le fichier `robots.txt` n'est pas lu par les robots — ils ne consultent que `franckgaliniephoto.github.io/robots.txt`, qui appartient à un autre dépôt. Ce fichier ne deviendra pleinement actif qu'avec le sous-domaine. En attendant, **soumettez le sitemap à la main dans Search Console** (voir § 4.e).

---

## 3. À vérifier avant de publier

Ces points sont signalés par des commentaires `<!-- ... -->` dans `index.html` :

| Élément | Où | Pourquoi |
|---|---|---|
| **Fourchettes de prix** | section *Tarifs*, encadré « À COMPLÉTER » | Le seul élément vraiment manquant. Même « à partir de X € la cassette » suffit à retenir la visite — et donne aux assistants IA quelque chose à citer. |
| **Horaires** | section *Infos pratiques*, bloc `En bref` **et** bloc JSON-LD en bas | Ils doivent être identiques aux trois endroits, ainsi que sur Google Business Profile et sur franckgphotographie.fr. |
| **Formats traités** | sections *Prestations* et *Formats* | Retirez ce que vous ne faites pas : une promesse non tenue génère des appels perdus et de mauvais avis. |
| **Coordonnées GPS** | JSON-LD (`43.9582 / 2.2272`) | Approximatives. Clic droit sur votre studio dans Google Maps → les coordonnées exactes s'affichent. |
| **Distances** | section *Zone desservie* | Estimations routières, indiquées « ≈ ». Corrigez si l'une vous paraît fausse. |
| **Réseaux sociaux** | pied de page + `sameAs` | Vérifiez les deux URLs. |

---

## 4. Ce qui décide réellement de votre position

Autant être clair : personne ne peut garantir la première place, et un site seul ne suffit jamais à l'obtenir. Sur une recherche comme « numériser VHS Albi », Google affiche d'abord **trois fiches d'établissement avec une carte** — le *pack local* — et seulement ensuite les sites web. Ce pack capte l'essentiel des clics. Il se joue à 80 % sur votre **fiche Google Business Profile**, pas sur votre site.

Le site est maintenant optimisé au maximum de ce qu'un site peut faire. C'est la moitié du travail. Voici l'autre moitié, par ordre d'impact.

### a) Votre fiche Google Business Profile — le levier n°1

Votre fiche existe déjà (4,9/5, une vingtaine d'avis : c'est un excellent point de départ, beaucoup de concurrents n'ont pas ça).

- **Ajoutez les catégories secondaires** : *Service de transfert vidéo*, *Laboratoire photo*, *Développement et tirage photo*. Sans ces catégories, Google ne sait pas que vous numérisez — il vous classe uniquement comme photographe, et vous n'apparaissez pas sur ces recherches.
- **Ajoutez les services** un par un dans l'onglet Services : « Numérisation VHS », « Numérisation Super 8 », « Développement pellicule », « Transfert vinyle sur clé USB »…
- **Mettez le lien** vers ce site dans le champ « Site web » ou en lien secondaire.
- **Publiez un post par semaine** avec une photo (une pile de cassettes, un projecteur Super 8, une planche de diapos). Les fiches actives sont favorisées.
- **Photos réelles** : la vitrine, l'intérieur, le matériel de numérisation. C'est le premier critère de clic.

### b) Les avis qui contiennent les bons mots

Un avis qui dit « il a numérisé mes 30 VHS, super travail » vaut, pour ce mot-clé, plus que n'importe quelle optimisation technique. Quand un client vient récupérer sa clé USB, c'est le meilleur moment pour lui demander de préciser **ce qu'il a fait numériser** dans son avis. Visez un ou deux avis de ce type par mois, sur la durée.

### c) La cohérence de vos coordonnées (NAP)

Le nom, l'adresse et le téléphone doivent être écrits **exactement pareil** partout : Google Business, PagesJaunes, Mappy, Facebook, votre site actuel, ce site. Le moindre écart (« 23 Av. » vs « 23 avenue ») affaiblit le signal local. Vous êtes déjà présent sur PagesJaunes et Mappy : vérifiez-les.

### d) Un lien depuis votre site actuel

Ajoutez sur `franckgphotographie.fr` un lien bien visible vers ce site, avec un texte de lien explicite : **« Numérisation VHS, Super 8 et diapositives »** — pas « cliquez ici ». C'est un lien gratuit et de qualité, depuis un domaine déjà connu de Google.

### e) Search Console — à faire maintenant

Créez un compte sur [search.google.com/search-console](https://search.google.com/search-console), ajoutez le site en préfixe d'URL `https://franckgaliniephoto.github.io/numerisation-tarn/` (la balise de vérification est déjà dans la page), puis :

1. **Sitemaps** → soumettez `sitemap.xml`. C'est indispensable ici, puisque `robots.txt` n'est pas lu sur une adresse `github.io` de ce type.
2. **Inspection d'URL** → collez l'adresse du site → *Demander une indexation*. La page n'ayant jamais pu être indexée à cause de la balise canonical, il faut relancer Google explicitement.
3. Revenez au bout de deux à trois semaines : vous verrez les vraies requêtes qui vous amènent des visiteurs — souvent surprenantes — et pourrez ajuster le texte en conséquence.

---

## 5. Les trois ajouts qui feraient encore la différence

1. **Vos tarifs réels.** L'encadré est prêt dans la section *Tarifs*, il ne reste qu'à y mettre des chiffres. C'est le seul manque important qui subsiste.
2. **Des photos réelles.** Le site n'utilise aujourd'hui aucune photographie : c'est excellent pour la vitesse, mais une image de votre banc de numérisation ou d'une pile de bobines rassure énormément sur ce type de service. Placez les fichiers dans un dossier `images/`, en `.webp` de moins de 200 Ko, avec un attribut `alt` descriptif (« banc de numérisation Super 8 au studio de Saint-Juéry ») et des attributs `width` et `height` pour ne pas dégrader la vitesse d'affichage.
3. **Un avant/après.** Une image extraite d'une VHS abîmée à côté de la version nettoyée : c'est l'argument le plus convaincant, et le plus partagé.

---

## 6. Modifier le site plus tard

Tout est dans `index.html` — texte, styles et données structurées dans un seul fichier. Sur GitHub, cliquez sur le fichier puis sur l'icône crayon, modifiez, *Commit*. Le site est mis à jour en une minute.

Trois précautions :

- Si vous changez une **réponse de la FAQ**, modifiez-la **aux deux endroits** : dans le texte visible et dans le bloc `FAQPage` en bas de fichier. Les deux doivent dire exactement la même chose, sinon Google ignore les données structurées.
- Si vous changez les **horaires**, modifiez-les **aux trois endroits** : bloc « En bref », tableau *Infos pratiques*, et bloc JSON-LD.
- Si vous ajoutez du contenu important, reportez-le aussi dans `llms.txt` et mettez à jour la date en bas de page ainsi que le `lastmod` du `sitemap.xml`.
