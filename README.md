# Site vitrine — Numérisation VHS, Super 8, argentique · Albi / Tarn

Site statique, sans dépendance ni formulaire, hébergé sur GitHub Pages.

**Pages :** accueil (`index.html`) + trois guides par support
(`numerisation-vhs-albi.html`, `numerisation-super-8-tarn.html`,
`numerisation-diapositives-negatifs-albi.html`) + page d'erreur (`404.html`).

**Fichiers techniques :** `robots.txt` · `sitemap.xml` · `llms.txt` · `favicon.svg` ·
`og-numerisation-vhs-super8-albi-tarn.png` · `scripts/` · `.github/workflows/`

Adresse actuelle : **https://numerisationtarn.fr/**

---

## Brancher un nom de domaine (exemple : `numerisationtarn.fr` chez IONOS)

Passer sur un vrai nom de domaine est le meilleur investissement restant. Trois raisons concrètes :

- **`robots.txt` est enfin lu.** Sur l'ancienne adresse `github.io/numerisation-tarn/`, les robots ne consultaient que `franckgaliniephoto.github.io/robots.txt`, qui appartient à un autre dépôt : le `robots.txt` du site était purement décoratif et le sitemap n'était jamais découvert tout seul. Servi à la racine de `numerisationtarn.fr`, il fonctionne normalement.
- **Un nom explicite inspire confiance** dans les résultats de recherche et se dicte au téléphone.
- **L'adresse vous appartient.** Si vous quittez un jour GitHub Pages, vous emportez le référencement acquis ; une adresse `github.io` est perdue.

### Étape 1 — chez IONOS, créer les enregistrements DNS

Achetez le domaine, puis allez dans **Domaines & SSL → `numerisationtarn.fr` → DNS**.

IONOS crée d'office des enregistrements vers sa page de parking : **supprimez ou remplacez les enregistrements A et AAAA existants du domaine nu (`@`)**, et vérifiez qu'aucune **redirection de domaine** n'est active (une redirection IONOS empêche GitHub Pages de fonctionner).

Créez ensuite exactement ceci :

| Type | Nom / Hôte | Valeur | TTL |
|---|---|---|---|
| A | `@` | `185.199.108.153` | 1 h |
| A | `@` | `185.199.109.153` | 1 h |
| A | `@` | `185.199.110.153` | 1 h |
| A | `@` | `185.199.111.153` | 1 h |
| AAAA | `@` | `2606:50c0:8000::153` | 1 h |
| AAAA | `@` | `2606:50c0:8001::153` | 1 h |
| AAAA | `@` | `2606:50c0:8002::153` | 1 h |
| AAAA | `@` | `2606:50c0:8003::153` | 1 h |
| CNAME | `www` | `franckgaliniephoto.github.io` | 1 h |

Les quatre adresses A sont celles de GitHub Pages — elles sont identiques pour tout le monde, il n'y a rien à personnaliser. Les AAAA servent aux visiteurs en IPv6 ; elles sont facultatives mais recommandées. Le `CNAME` sur `www` fait que `www.numerisationtarn.fr` mène au même site.

### Étape 2 — attendre que le domaine réponde vraiment

Comptez de quelques minutes à quelques heures. Tapez `numerisationtarn.fr` dans un navigateur : tant que vous voyez la page de parking IONOS ou une erreur, **n'allez pas plus loin**.

### Étape 3 — basculer le site

Une seule commande met à jour l'adresse partout (balises canonical, Open Graph, sitemap, `llms.txt`, données structurées, liens de la page 404) et crée le fichier `CNAME` :

```bash
./scripts/set-domain.sh numerisationtarn.fr
git add -A && git commit -m "Bascule le site vers numerisationtarn.fr" && git push
```

> **L'ordre compte.** Faire l'étape 3 avant que le DNS ne réponde, c'est exactement l'erreur qui avait mis ce site hors index en juillet : une balise canonical qui désigne une adresse morte fait disparaître la page des résultats. Ne l'inversez jamais.

### Étape 4 — GitHub et Search Console

1. **Settings → Pages** : le champ *Custom domain* doit afficher `numerisationtarn.fr` (le fichier `CNAME` l'a renseigné). Attendez le message vert de vérification DNS, puis cochez **Enforce HTTPS** — le certificat peut mettre jusqu'à une heure à être émis.
2. **Search Console** : créez une **propriété de domaine** pour `numerisationtarn.fr` (vérification par un enregistrement TXT à ajouter chez IONOS). C'est plus complet qu'une propriété par préfixe d'URL : elle couvre `www`, le domaine nu, HTTP et HTTPS d'un coup.
3. Soumettez-y `https://numerisationtarn.fr/sitemap.xml`, puis demandez l'indexation de la page d'accueil.
4. Mettez à jour le lien du site sur votre **fiche Google Business Profile**, sur `franckgphotographie.fr`, sur Facebook et Instagram.

L'ancienne adresse `github.io` continuera de rediriger automatiquement vers le nouveau domaine : rien n'est perdu.

---

## Mise en ligne sur GitHub Pages

**Settings → Pages** → Source : `Deploy from a branch` → Branch : `main` / dossier `/ (root)`.

Chaque `push` sur `main` déclenche un déploiement. **Vérifiez l'onglet Actions après chaque modification** : un déploiement peut échouer (file d'attente GitHub saturée, délai dépassé), et dans ce cas le site en ligne reste figé sur la version précédente sans aucun avertissement. C'est arrivé le 6 août 2026 : les trois guides étaient dans le dépôt mais n'ont jamais été publiés. Un déploiement en échec se relance avec le bouton *Re-run all jobs*.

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

> **Résolu depuis le passage à `numerisationtarn.fr`.** Tant que le site vivait sur `github.io/numerisation-tarn/`, ce fichier n'était pas lu par les robots : ils ne consultent que le `robots.txt` de la racine du domaine, qui appartenait à un autre dépôt. Servi désormais à la racine de `numerisationtarn.fr`, il est pris en compte et le sitemap y est découvert automatiquement.

---

## 3. À vérifier avant de publier

Ces points sont signalés par des commentaires `<!-- ... -->` dans `index.html` :

| Élément | Où | Pourquoi |
|---|---|---|
| **Fourchettes de prix** | section *Tarifs*, encadré « À COMPLÉTER » | Le seul élément vraiment manquant. Même « à partir de X € la cassette » suffit à retenir la visite — et donne aux assistants IA quelque chose à citer. |
| **Horaires** | section *Infos pratiques*, bloc `En bref` **et** bloc JSON-LD en bas | Ils doivent être identiques aux trois endroits, ainsi que sur Google Business Profile et sur franckgphotographie.fr. |
| **Formats traités** | sections *Prestations* et *Formats* | Retirez ce que vous ne faites pas : une promesse non tenue génère des appels perdus et de mauvais avis. |
| **Coordonnées GPS** | JSON-LD (`43.94851456213975 / 2.210739448460117`) | Coordonnées exactes du studio, harmonisées le 6 août 2026. |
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

Créez un compte sur [search.google.com/search-console](https://search.google.com/search-console), ajoutez le site en préfixe d'URL `https://numerisationtarn.fr/` (la balise de vérification est déjà dans la page), puis :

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
