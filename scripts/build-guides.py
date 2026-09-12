#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Contenu des trois guides par support. Lancer : python3 scripts/build-guides.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guides_lib import build  # noqa: E402

S = ('<section class="section" aria-labelledby="{i}-t">\n  <div class="wrap">\n'
     '    <div class="section__head">\n      <h2 id="{i}-t">{h}</h2>\n    </div>\n'
     '    {c}\n  </div>\n</section>')


def sec(i, h, c):
    return S.format(i=i, h=h, c=c)


def tbl(pairs):
    r = "".join(
        '\n      <div class="tbl__row"><span class="tbl__k">%s</span>'
        '<p class="tbl__v">%s</p></div>' % (k, v) for k, v in pairs)
    return '<div class="tbl">%s\n    </div>' % r


def prose(*paras):
    return '<div class="prose">%s\n    </div>' % "".join(
        "\n      %s" % p for p in paras)


def note(*paras):
    return '<div class="note">%s\n    </div>' % "".join(
        "\n      <p>%s</p>" % p for p in paras)


# ─────────────────────────────────────────────────────────── VHS ──
vhs = {
    "slug": "numerisation-vhs-albi.html",
    "title": "Numérisation de cassettes VHS à Albi : formats, état des bandes et délais",
    "og_title": "Numériser ses cassettes VHS — le guide, studio près d'Albi",
    "desc": "Reconnaître VHS, VHS-C, Hi8, Video8 et MiniDV, juger l'état d'une bande, comprendre le transfert en temps réel et la qualité réellement atteignable. Studio à Saint-Juéry, à 5 min d'Albi (Tarn).",
    "crumb": "Guide VHS et cassettes vidéo",
    "eyebrow": "Guide par support — cassettes vidéo",
    "h1": "Numériser ses <em>cassettes VHS</em> : ce qu'il faut savoir avant de venir",
    "lede": "VHS, VHS-C, Hi8, Video8, Digital8, MiniDV, Betamax : six formats qui se ressemblent, vieillissent différemment et ne se lisent pas sur le même matériel. Ce guide explique comment reconnaître le vôtre, ce qu'une bande de trente ans a encore à donner, et comment se déroule le transfert au studio de Saint-Juéry.",
    "service_name": "Numérisation de cassettes VHS, VHS-C, Hi8, Video8, Digital8, MiniDV et Betamax",
    "service_type": "Numérisation de cassettes vidéo",
    "service_desc": "Transfert des bandes vidéo familiales en fichiers MP4, livrés sur clé USB, disque dur externe, DVD ou lien de téléchargement, au studio de Saint-Juéry près d'Albi. Les cassettes originales sont restituées.",
    "brief_intro": "La numérisation d'une cassette vidéo consiste à relire la bande sur un magnétoscope ou un caméscope adapté au format, à capturer le signal en temps réel et à l'enregistrer en fichier numérique. Le studio Franck G Photographie, 23 avenue Germain Téqui à Saint-Juéry (à environ 6 km d'Albi), prend en charge les formats VHS, VHS-C, S-VHS, Hi8, Video8, Digital8, MiniDV et Betamax. Le dépôt se fait sur place sans rendez-vous, le devis est gratuit et les cassettes d'origine vous sont rendues avec les fichiers.",
    "brief": [
        ("Formats traités", "VHS · VHS-C · S-VHS · Hi8 · Video8 · Digital8 · MiniDV · Betamax · DVD-R gravé"),
        ("Durée du transfert", "<strong>En temps réel</strong> : une cassette de 3 heures occupe 3 heures de banc. Le délai dépend donc du volume déposé."),
        ("Fichiers livrés", "MP4, lisibles sur téléviseur, ordinateur, tablette et téléphone"),
        ("Restitution", "Clé USB, votre disque dur externe, DVD ou lien de téléchargement"),
        ("Vos originaux", "Rendus systématiquement — la numérisation double vos cassettes, elle ne les remplace pas"),
        ("Où", "<strong>23 avenue Germain Téqui, 81160 Saint-Juéry</strong> — sans rendez-vous, du lundi au vendredi"),
    ],
    "faq_title": "Ce que l'on demande le plus souvent à propos des cassettes",
    "cta_title": "Apportez vos cassettes, on regarde ensemble",
    "cta_text": "Inutile de trier ou d'identifier quoi que ce soit à l'avance : apportez le carton tel quel. L'identification des formats et le diagnostic de l'état des bandes sont gratuits, et le prix vous est annoncé avant que le travail ne commence.",
    "faq": [
        {"id": "q-vhs-vhsc", "q": "Quelle différence entre une VHS et une VHS-C ?",
         "a": "La VHS est la grande cassette de magnétoscope, environ 19 cm de long. La VHS-C fait à peu près la moitié : c'est une cassette de caméscope, qui se glissait dans un adaptateur de la taille d'une VHS pour être relue sur un magnétoscope de salon. La bande est identique, seule la cassette change. Les deux se numérisent, et il n'est pas nécessaire de retrouver l'adaptateur."},
        {"id": "q-vhs-age", "q": "Mes cassettes ont trente ans, est-il encore temps ?",
         "a": "Dans la grande majorité des cas oui, mais il n'y a aucune raison d'attendre. Une bande magnétique perd lentement son signal, ses couches peuvent se décoller et elle se déforme si elle a été stockée au chaud, à l'humidité ou à plat pendant des années. Une VHS des années 1990 se lit encore très correctement aujourd'hui ; personne ne peut garantir la même chose dans dix ans."},
        {"id": "q-vhs-qualite", "q": "La numérisation améliore-t-elle l'image ?",
         "a": "Non, et il faut s'en méfier quand on vous le promet. Une VHS contient environ 240 lignes de définition horizontale : c'est tout ce que la bande a enregistré, et aucun traitement ne peut inventer des détails absents. Le travail consiste à capturer ce signal sans le dégrader davantage, à stabiliser l'image et à corriger l'exposition ou les couleurs quand c'est utile. Le résultat ressemble à la cassette d'origine, en mieux stabilisé et définitivement à l'abri."},
        {"id": "q-vhs-moisi", "q": "Une cassette moisie ou qui grince est-elle perdue ?",
         "a": "Pas nécessairement. Un voile blanchâtre sur la bande, un boîtier qui sent le renfermé ou une bande qui adhère à elle-même sont des dégradations connues, souvent traitables. En revanche elles progressent tant que la cassette dort dans un carton, et une bande réellement collée peut casser à la première lecture. C'est typiquement le cas où il vaut mieux venir tôt que tard : le diagnostic au studio est gratuit."},
        {"id": "q-vhs-magnetoscope", "q": "Je n'ai plus de magnétoscope ni de caméscope, est-ce un problème ?",
         "a": "Aucun, et c'est même la raison principale pour laquelle les gens viennent : le matériel de lecture a disparu des maisons alors que les cassettes, elles, sont toujours là. Vous n'avez rien à brancher, rien à tester et rien à vérifier chez vous. Cela vaut en particulier pour les MiniDV et les Hi8, qui exigent le caméscope d'origine — souvent introuvable ou en panne."},
        {"id": "q-vhs-montage", "q": "Pouvez-vous couper les passages vides ou regrouper plusieurs cassettes ?",
         "a": "Dites-le au dépôt. Par défaut, la numérisation restitue l'intégralité de la bande, ce qui est presque toujours ce que l'on veut pour un film de famille : les passages qu'on croit sans intérêt sont souvent ceux qu'on regarde le plus. Les découpes, les regroupements et le nommage des fichiers se discutent au cas par cas."},
        {"id": "q-vhs-nombre", "q": "J'ai une trentaine de cassettes, faut-il tout apporter d'un coup ?",
         "a": "Oui, c'est même préférable. Le prix unitaire baisse avec le volume, l'organisation des fichiers est plus cohérente quand tout est traité ensemble, et cela évite plusieurs allers-retours depuis Albi, Carmaux ou Gaillac. Un appel au 07 57 81 36 40 avant de faire la route permet de caler le dépôt si le carton est important."},
    ],
}
vhs["body"] = "\n\n".join([
    sec("formats", "Reconnaître son format en trente secondes", tbl([
        ("VHS", "La grande cassette noire de magnétoscope, environ 19 × 10 cm. Format de salon par excellence : films enregistrés à la télévision, cassettes du commerce, et parfois des films de famille copiés depuis un caméscope."),
        ("VHS-C", "Même bande, boîtier deux fois plus petit. C'est une cassette de caméscope. Elle se reconnaît au fait qu'elle ne rentre pas seule dans un magnétoscope : il fallait un adaptateur de la taille d'une VHS."),
        ("Hi8 et Video8", "Petites cassettes de caméscope, un peu plus épaisses qu'une cassette audio. L'inscription figure sur la tranche. Le Video8 est antérieur, le Hi8 offre une meilleure définition — à l'œil, elles sont identiques."),
        ("Digital8", "Même boîtier que le Hi8, mais l'enregistrement est numérique. On la distingue presque uniquement à l'étiquette. Rien à trier de votre côté : les trois se traitent."),
        ("MiniDV", "La plus petite, environ 6,5 × 4,8 cm, courante de la fin des années 1990 à 2010. Malgré son enregistrement numérique, elle exige un caméscope pour être relue — c'est le matériel qui manque presque toujours."),
        ("Betamax", "Proche de la VHS mais plus compacte et plus épaisse. Format Sony des années 1980, moins répandu en France. Il se numérise également."),
    ])),
    sec("degradation", "Pourquoi une bande magnétique ne dure pas", prose(
        "<p>Une cassette vidéo n'est pas un objet stable. La bande est un ruban de plastique recouvert de particules magnétiques tenues par un liant, et ce liant vieillit. Trois phénomènes reviennent constamment sur les cassettes déposées au studio.</p>",
        "<h3>La perte de signal</h3>",
        "<p>Les particules magnétiques se démagnétisent lentement. Le phénomène est progressif et longtemps invisible, puis l'image commence à neiger, les couleurs se délavent et le son se voile. Une cassette stockée correctement tient facilement trente ans ; une cassette oubliée dans un grenier qui monte à 45 °C l'été vieillit beaucoup plus vite.</p>",
        "<h3>Le collage de la bande</h3>",
        "<p>Avec l'humidité, le liant peut redevenir poisseux : les spires adhèrent entre elles et la bande se décolle par à-coups à la lecture, en laissant des dépôts sur les têtes. Une cassette dans cet état doit être traitée avant lecture, jamais forcée — c'est ainsi qu'on casse définitivement un film de famille.</p>",
        "<h3>Les moisissures</h3>",
        "<p>Un voile blanchâtre ou des points sombres sur la tranche de la bobine signalent une contamination. Elle se traite, mais elle se propage aux cassettes voisines : si vous en repérez une, séparez-la des autres dans un sac à part avant de venir.</p>",
    )),
    sec("studio", "Ce qui se passe une fois la cassette déposée", prose(
        "<p>Chaque cassette est d'abord identifiée et examinée : format, état de la bande, présence d'un onglet de protection, indications portées sur l'étiquette. C'est à ce moment que le prix et le délai vous sont annoncés, et que les cas fragiles sont signalés.</p>",
        "<p>Le transfert lui-même se fait <strong>en temps réel</strong> : il n'existe aucun moyen d'accélérer la lecture d'une bande magnétique sans perdre l'image. Trois heures de cassette occupent trois heures de banc, et c'est ce qui détermine l'essentiel du délai quand vous déposez un carton entier. La capture est surveillée, pas lancée puis oubliée : c'est pendant la lecture que l'on repère un décrochage, une bande qui patine ou une portion enregistrée à une autre vitesse.</p>",
        "<p>Les fichiers sont ensuite contrôlés, nommés de façon lisible — pas « CAPTURE_001 » — et regroupés selon ce que vous avez indiqué au dépôt. Vous récupérez le tout sur le support de votre choix, avec vos cassettes.</p>",
    )),
    sec("apres", "Après la numérisation : la partie que l'on oublie", note(
        "<p><strong>Une clé USB n'est pas une archive.</strong> Elle est faite pour transporter des données, pas pour les conserver vingt ans. Dès que vous récupérez vos fichiers, copiez-les à un deuxième endroit : l'ordinateur de la maison, un disque dur externe, ou un espace en ligne. Deux copies sur deux supports distincts, c'est la seule règle qui compte vraiment.</p>",
        "<p><strong>Gardez vos cassettes.</strong> Elles vous sont rendues pour une raison : tant qu'elles existent, une nouvelle numérisation reste possible si un fichier se perd ou si vous voulez un jour une meilleure capture. Rangez-les debout, au sec, à température ambiante — pas au grenier, pas à la cave.</p>",
    )),
])

# ────────────────────────────────────────────────────── Super 8 ──
s8 = {
    "slug": "numerisation-super-8-tarn.html",
    "title": "Numérisation de films Super 8 et 8 mm dans le Tarn : formats, bobines et état",
    "og_title": "Numériser ses bobines Super 8 — le guide, studio près d'Albi",
    "desc": "Distinguer Super 8, Double 8 et 9,5 mm Pathé, estimer la durée d'une bobine, repérer le syndrome du vinaigre et les collures. Numérisation image par image au studio de Saint-Juéry, près d'Albi (Tarn).",
    "crumb": "Guide Super 8 et films de famille",
    "eyebrow": "Guide par support — bobines de film",
    "h1": "Numériser ses bobines <em>Super 8</em> et 8 mm : le guide",
    "lede": "Une boîte de bobines retrouvée dans un placard pose toujours les mêmes questions : quel format, quelle durée, dans quel état, et que peut-on encore en tirer ? Voici de quoi y voir clair avant de faire la route jusqu'au studio de Saint-Juéry.",
    "service_name": "Numérisation de bobines de films Super 8, 8 mm (Double 8) et 9,5 mm Pathé",
    "service_type": "Numérisation de films de famille",
    "service_desc": "Numérisation image par image des films de famille en Super 8, 8 mm et 9,5 mm Pathé, bobines de 15 à 240 mètres, muettes ou sonores, livrées en fichier vidéo MP4. Studio à Saint-Juéry, près d'Albi.",
    "brief_intro": "Les films de famille tournés entre les années 1930 et 1980 existent en trois formats principaux en France : le 9,5 mm Pathé, le 8 mm dit « Double 8 » et le Super 8. Tous trois se numérisent image par image, c'est-à-dire en photographiant chaque photogramme séparément plutôt qu'en filmant un écran de projection. Le studio Franck G Photographie, à Saint-Juéry (à environ 6 km d'Albi), traite les bobines de 15 à 240 mètres, muettes ou sonores, et restitue les bobines d'origine avec les fichiers.",
    "brief": [
        ("Formats traités", "Super 8 · 8 mm (Double 8) · 9,5 mm Pathé"),
        ("Bobines", "De 15 m à 240 m, muettes ou à piste sonore magnétique"),
        ("Méthode", "<strong>Image par image</strong> — chaque photogramme est numérisé individuellement"),
        ("Fichiers livrés", "MP4, lisibles sur téléviseur, ordinateur, tablette et téléphone"),
        ("Restitution", "Clé USB, votre disque dur externe, DVD ou lien de téléchargement"),
        ("Vos bobines", "Rendues systématiquement, avec leurs boîtes"),
        ("Où", "<strong>23 avenue Germain Téqui, 81160 Saint-Juéry</strong> — sans rendez-vous, du lundi au vendredi"),
    ],
    "faq_title": "Ce que l'on demande le plus souvent à propos des bobines",
    "cta_title": "Apportez la boîte entière, on l'ouvre ensemble",
    "cta_text": "Il n'est pas nécessaire d'identifier les formats ni de dérouler quoi que ce soit : manipuler un vieux film sans précaution est le meilleur moyen de l'abîmer. L'identification et le diagnostic sont gratuits au studio, et le prix vous est annoncé avant tout travail.",
    "faq": [
        {"id": "q-s8-difference", "q": "Comment distinguer le Super 8 du 8 mm classique ?",
         "a": "Les deux films font exactement 8 mm de large, mais les perforations les séparent au premier coup d'œil. Sur le 8 mm classique, dit Double 8, les perforations sont grandes et l'image est petite. Sur le Super 8, les perforations sont nettement plus petites, ce qui libère une image environ 50 % plus grande — donc une meilleure définition une fois numérisée. Le Super 8 apparaît en 1965 : une bobine antérieure à cette date est forcément du Double 8 ou du 9,5 mm."},
        {"id": "q-s8-95", "q": "Qu'est-ce que le 9,5 mm Pathé ?",
         "a": "Un format français, lancé dans les années 1920 et très répandu dans les familles jusqu'aux années 1950. Il se reconnaît immédiatement : la perforation est unique et se trouve au milieu du film, entre les images, alors que tous les autres formats ont leurs perforations sur le bord. C'est souvent le format des bobines les plus anciennes d'une famille, et il se numérise."},
        {"id": "q-s8-duree", "q": "Combien de temps de film y a-t-il sur une bobine ?",
         "a": "Cela dépend de la longueur, pas du diamètre apparent. En Super 8 projeté à 18 images par seconde, une bobine de 15 mètres — la petite, la plus courante — représente environ 3 à 4 minutes. Une bobine de 60 mètres tourne autour d'un quart d'heure, une de 120 mètres autour d'une demi-heure, et une grande bobine de 240 mètres approche l'heure. C'est pourquoi une boîte de vingt petites bobines représente souvent moins d'une heure de film au total."},
        {"id": "q-s8-vinaigre", "q": "Mon film sent le vinaigre, est-ce grave ?",
         "a": "C'est un signal à ne pas ignorer. Cette odeur caractéristique est le syndrome du vinaigre : le support acétate du film se décompose, en libérant de l'acide acétique. Le processus s'accélère tout seul et se propage aux bobines rangées à côté. Le film se rétracte, gondole et finit par devenir impossible à faire défiler correctement. Une bobine à ce stade est numérisable tant qu'elle défile encore — mais c'est une course contre la montre, et il faut l'isoler des autres dès maintenant."},
        {"id": "q-s8-projecteur", "q": "Filmer l'écran avec mon téléphone, est-ce que ça suffirait ?",
         "a": "C'est possible, mais le résultat est très inférieur et abîme le film. La projection expose la pellicule à une lampe chaude et à un entraînement brutal ; un film fragile peut y casser. Surtout, la différence entre la cadence du projecteur et celle de la caméra produit un scintillement et des bandes qui gâchent l'image. La numérisation image par image évite les deux problèmes : le film défile lentement, sans lampe chaude, et chaque photogramme est capturé isolément."},
        {"id": "q-s8-son", "q": "Mes films ont-ils du son ?",
         "a": "Rarement, et cela se vérifie facilement. Le Super 8 sonore porte une fine bande magnétique brune ou dorée le long d'un bord du film, ajoutée après coup. Si vos bobines n'en ont pas — c'est le cas de la grande majorité des films de famille — elles sont muettes d'origine, et aucun son n'a jamais été enregistré. Précisez-le au dépôt si vous constatez la présence d'une piste."},
        {"id": "q-s8-colle", "q": "Les collures de mes bobines lâchent, faut-il les réparer avant ?",
         "a": "Surtout pas : les adhésifs de bureau laissent des résidus qui encrassent le matériel et peuvent marquer le film définitivement. Les collures d'origine, faites au ruban ou à la colle, sèchent et cèdent avec le temps — c'est normal sur un montage de cinquante ans. Elles sont reprises au studio avant numérisation. Apportez le film tel quel, même en plusieurs morceaux."},
    ],
}
s8["body"] = "\n\n".join([
    sec("formats", "Les trois formats que l'on trouve en France", tbl([
        ("Super 8", "À partir de 1965. Petites perforations rectangulaires sur un bord, grande image. Cartouche plastique à l'achat, bobine à la projection. C'est le format le plus courant des films de famille des années 1970."),
        ("8 mm (Double 8)", "Des années 1930 aux années 1960. Même largeur que le Super 8, mais grandes perforations et image nettement plus petite. Le film était tourné sur du 16 mm exposé deux fois puis refendu — d'où son nom."),
        ("9,5 mm Pathé", "Des années 1920 aux années 1950. Reconnaissable instantanément : une seule perforation, au centre du film, entre les images. Format français, très présent dans les familles d'avant-guerre."),
        ("16 mm", "Plus large, avec perforations sur un bord ou les deux. Plutôt semi-professionnel, mais on en trouve dans les familles pour les grandes occasions. Signalez-le au dépôt."),
    ])),
    sec("duree", "Estimer ce que représente votre boîte", prose(
        "<p>La question revient à chaque dépôt : « combien de temps de film ai-je là-dedans ? » La réponse tient à la longueur des bobines, pas à leur nombre. Voici les ordres de grandeur usuels, pour du Super 8 projeté à 18 images par seconde.</p>",
        "<p>Une <strong>bobine de 15 mètres</strong> — le petit disque de 7,5 cm de diamètre, de loin le plus répandu — contient environ <strong>3 à 4 minutes</strong>. Une <strong>bobine de 60 mètres</strong> approche le <strong>quart d'heure</strong>. Une <strong>bobine de 120 mètres</strong> tourne autour de la <strong>demi-heure</strong>, et une grande <strong>bobine de 240 mètres</strong> avoisine l'<strong>heure</strong>.</p>",
        "<p>Autrement dit, une boîte à chaussures pleine de petites bobines représente souvent bien moins de film qu'on ne l'imagine — une heure ou deux au total. C'est une bonne nouvelle pour le budget, et cela explique qu'il vaut mieux tout apporter d'un coup.</p>",
    )),
    sec("etat", "Les quatre choses à vérifier avant de venir", prose(
        "<h3>1. L'odeur</h3>",
        "<p>Ouvrez la boîte et sentez. Une odeur piquante de vinaigre signale la décomposition du support acétate. C'est le problème le plus sérieux et le plus urgent, parce qu'il s'auto-entretient et contamine les bobines voisines. Isolez la bobine concernée dans un sac séparé.</p>",
        "<h3>2. La planéité</h3>",
        "<p>Regardez la tranche de la bobine enroulée. Si elle est bombée, ondulée ou si les spires ne sont plus parallèles, le film s'est rétracté. Il reste souvent numérisable, mais il demande d'être manipulé avec précaution.</p>",
        "<h3>3. Le voile blanc</h3>",
        "<p>Un dépôt blanchâtre ou poudreux indique des moisissures. Elles se traitent, mais comme pour les cassettes, elles se propagent : séparez la bobine du reste.</p>",
        "<h3>4. Les amorces</h3>",
        "<p>Le bout de film transparent ou coloré au début de la bobine est l'amorce. Si elle manque ou si elle est cassée net, ce n'est pas grave — c'est même fréquent. Ne tentez pas de la recoller.</p>",
        "<p>Dans tous les cas : ne déroulez pas le film pour « voir ce qu'il y a dessus ». Un film ancien se raye au moindre frottement, et les traces de doigts sur l'émulsion sont définitives. Le contrôle se fait au studio, sur table, gratuitement.</p>",
    )),
    sec("methode", "Pourquoi image par image, et pas par projection", prose(
        "<p>Il existe deux façons de numériser un film. La première consiste à le projeter sur un écran et à filmer l'écran. C'est rapide et peu coûteux, mais le résultat porte toujours les mêmes défauts : un scintillement dû à la différence entre la cadence du projecteur et celle de la caméra, un point chaud au centre de l'image, des bords assombris, et une perte importante de contraste dans les zones sombres.</p>",
        "<p>La seconde méthode fait défiler le film lentement et capture <strong>chaque photogramme séparément</strong>, en lumière froide et diffuse. Il n'y a plus de scintillement, l'éclairage est uniforme d'un bord à l'autre, et la pellicule n'est jamais exposée à la chaleur d'une lampe de projection — un point qui compte beaucoup sur un film déjà rétracté ou cassant.</p>",
        "<p>C'est la méthode utilisée au studio. Elle est plus lente, mais c'est la seule qui rende justice à ce que la pellicule contient réellement — et le grain d'un Super 8 bien numérisé surprend souvent ceux qui n'avaient vu leurs films qu'au projecteur.</p>",
    )),
])

# ──────────────────────────────────────── Diapositives / négatifs ──
dia = {
    "slug": "numerisation-diapositives-negatifs-albi.html",
    "title": "Numérisation de diapositives et de négatifs à Albi : formats, tri et résolution",
    "og_title": "Numériser ses diapositives et négatifs — le guide, près d'Albi",
    "desc": "Distinguer négatif, diapositive et plan-film, estimer le volume d'un lot, choisir la résolution utile selon l'usage. Numérisation haute définition au studio de Saint-Juéry, à 5 min d'Albi (Tarn).",
    "crumb": "Guide diapositives et négatifs",
    "eyebrow": "Guide par support — photographie argentique",
    "h1": "Numériser ses <em>diapositives</em> et ses négatifs : le guide",
    "lede": "Des paniers de diapositives au grenier, des pochettes de négatifs dans un tiroir, parfois des plaques de verre. Ces images sont souvent les seules qui restent de toute une époque familiale — et ce sont aussi les plus simples à sauver, à condition de savoir ce que l'on a.",
    "service_name": "Numérisation haute définition de diapositives, de négatifs et de plan-films",
    "service_type": "Numérisation de diapositives et de négatifs",
    "service_desc": "Numérisation haute définition des diapositives sous cache 5×5, des négatifs 135 et 120, des formats 6×6 et 6×9, des plan-films et des planches contact, avec dépoussiérage et redressement, livrée en JPEG. Studio à Saint-Juéry, près d'Albi.",
    "brief_intro": "Une diapositive est une image positive montée dans un cadre de 5 × 5 cm, visible telle quelle en la tenant à la lumière. Un négatif est une image inversée, généralement sur un film orangé, découpée en bandes et rangée en pochettes. Les deux se numérisent, mais pas avec le même réglage. Le studio Franck G Photographie, à Saint-Juéry (à environ 6 km d'Albi), traite les diapositives sous cache, les négatifs 135 et 120, les formats 6×6 et 6×9, les plan-films et les planches contact, avec dépoussiérage et redressement.",
    "brief": [
        ("Supports traités", "Diapositives sous cache 5×5 · négatifs 135 (24×36) et 120 · 6×6 · 6×9 · plan-film · planches contact"),
        ("Traitement", "Dépoussiérage, redressement, correction d'exposition et de couleur quand c'est utile"),
        ("Fichiers livrés", "JPEG haute définition, exploitables à l'écran comme au tirage"),
        ("Restitution", "Clé USB, votre disque dur externe, DVD ou lien de téléchargement"),
        ("Vos originaux", "Rendus systématiquement, dans leurs paniers et leurs pochettes"),
        ("Tri préalable", "<strong>Inutile</strong> — les lots complets se traitent plus vite que des vues éparpillées"),
        ("Où", "<strong>23 avenue Germain Téqui, 81160 Saint-Juéry</strong> — sans rendez-vous, du lundi au vendredi"),
    ],
    "faq_title": "Ce que l'on demande le plus souvent à propos des diapositives",
    "cta_title": "Apportez les paniers tels quels",
    "cta_text": "Les boîtes complètes, les paniers pleins et les pochettes en vrac se traitent plus vite et coûtent moins cher que des vues triées une à une. Le volume est estimé ensemble au dépôt, et le devis est gratuit.",
    "faq": [
        {"id": "q-dia-difference", "q": "Comment savoir si j'ai des négatifs ou des diapositives ?",
         "a": "Tenez le film à la lumière. Si l'image apparaît telle qu'elle a été photographiée, avec les bonnes couleurs, c'est une diapositive — elle est presque toujours montée dans un petit cadre carton ou plastique de 5 × 5 cm. Si les couleurs sont inversées et que le film a une dominante orangée, c'est un négatif couleur. Un négatif noir et blanc, lui, montre simplement une image inversée sur un film gris. Les trois se numérisent."},
        {"id": "q-dia-trier", "q": "J'ai des centaines de vues, faut-il les trier avant de venir ?",
         "a": "Non, et c'est même souvent contre-productif. Les paniers et les boîtes complètes se traitent en série, donc plus vite et à un prix unitaire plus bas que des vues sorties une par une. Surtout, le tri se fait infiniment mieux une fois les images à l'écran, où l'on voit vraiment ce qu'elles contiennent — devant une table lumineuse ou à bout de bras, on élimine à tort. Apportez tout, on estime le volume ensemble."},
        {"id": "q-dia-combien", "q": "Comment estimer le nombre de vues que je possède ?",
         "a": "Comptez par contenants plutôt que par images. Les paniers circulaires de type Carousel contiennent 80 ou 140 vues, les magasins droits en contiennent généralement 36 ou 50. Pour les négatifs, une pellicule de 36 poses occupe le plus souvent une pochette de six bandes de six vues. Une estimation approximative suffit pour un premier ordre de prix par téléphone."},
        {"id": "q-dia-resolution", "q": "Quelle résolution faut-il demander ?",
         "a": "Cela dépend de ce que vous comptez faire des images, et il est inutile de viser systématiquement le maximum. Pour regarder à l'écran, partager en famille ou imprimer en 10 × 15 cm, une numérisation haute définition courante suffit très largement. Ce n'est que pour un agrandissement important — un tirage mural, un recadrage serré — que la résolution la plus fine se justifie, sur un nombre de vues nécessairement plus restreint. Dites au dépôt ce que vous voulez en faire, c'est ce qui détermine le réglage."},
        {"id": "q-dia-qualite", "q": "Une diapositive un peu terne redeviendra-t-elle belle ?",
         "a": "Souvent oui, dans une certaine mesure. Les films couleur des années 1960 à 1980 ont mal vieilli de façon prévisible : les Ektachrome virent au bleu-magenta, d'autres émulsions rosissent ou perdent leurs bleus. Une correction rétablit un équilibre crédible. En revanche, une diapositive sous-exposée à la prise de vue restera sombre : la numérisation révèle ce que le film contient, elle ne recrée pas ce qui n'y a jamais été enregistré."},
        {"id": "q-dia-poussiere", "q": "Mes diapositives sont poussiéreuses et pleines de traces, est-ce gênant ?",
         "a": "La poussière de surface et les petites peluches sont traitées au dépoussiérage, c'est le cas courant. En revanche, les rayures dans l'émulsion, les moisissures installées et les traces de doigts anciennes sont des dommages physiques du film : on les atténue, on ne les efface pas toujours. C'est aussi pourquoi il vaut mieux ne pas frotter soi-même une diapositive avant de l'apporter — un chiffon sec sur une émulsion poussiéreuse crée exactement les rayures que l'on cherchait à éviter."},
        {"id": "q-dia-plaques", "q": "J'ai des plaques de verre, se numérisent-elles aussi ?",
         "a": "Signalez-les au dépôt : ce sont des supports anciens, souvent les plus précieux d'un fonds familial, et ils demandent une manipulation particulière. Transportez-les à plat, séparées les unes des autres par du papier, et jamais en vrac dans une boîte où elles s'entrechoquent."},
    ],
}
dia["body"] = "\n\n".join([
    sec("supports", "Ce que vous avez probablement dans la boîte", tbl([
        ("Diapositive sous cache", "Image positive montée dans un cadre de 5 × 5 cm, en carton ou en plastique. Visible telle quelle à la lumière. C'est le support des projections familiales des années 1950 à 1990."),
        ("Négatif 135", "Le format courant du 24 × 36, en bandes de quatre à six vues rangées en pochettes transparentes. Le film couleur a une dominante orangée caractéristique."),
        ("Négatif 120", "Moyen format, film plus large sans perforations, enroulé sur une bobine de papier. Donne des images 6 × 6 ou 6 × 9 — d'une qualité très supérieure au 24 × 36 une fois numérisées."),
        ("Plan-film", "Feuilles individuelles de film, en 9 × 12 cm ou 4 × 5 pouces. Plutôt rares dans les fonds familiaux, mais on en trouve chez les amateurs éclairés."),
        ("Planche contact", "Tirage papier regroupant toutes les vues d'une pellicule en petit format. Utile pour choisir, mais la numérisation se fait toujours sur le négatif d'origine, bien plus détaillé."),
        ("Plaque de verre", "Les supports les plus anciens, d'avant les années 1930. Fragiles et précieux : à transporter à plat et séparées."),
    ])),
    sec("volume", "Estimer son volume sans tout compter", prose(
        "<p>Pour obtenir un ordre de prix par téléphone, il faut une idée du nombre de vues. Inutile de les compter une par une : comptez les contenants.</p>",
        "<p>Les <strong>paniers circulaires</strong> de type Carousel contiennent <strong>80 ou 140 vues</strong> selon le modèle. Les <strong>magasins droits</strong>, ces barrettes rectangulaires qui coulissent dans le projecteur, en contiennent généralement <strong>36 ou 50</strong>. Une <strong>pellicule de 36 poses</strong> développée occupe le plus souvent une pochette de six bandes de six vues.</p>",
        "<p>Trois paniers pleins et une dizaine de pochettes de négatifs, c'est donc de l'ordre de 300 à 400 vues — un volume tout à fait courant, et très largement traitable en une seule commande.</p>",
    )),
    sec("resolution", "Choisir la bonne définition, et pas la plus grosse", prose(
        "<p>Il existe une tentation naturelle : demander la résolution maximale pour tout. C'est rarement le bon calcul, parce que la définition la plus fine coûte plus cher, produit des fichiers lourds à stocker et n'apporte rien de visible si les images finissent sur un écran ou dans un album 10 × 15.</p>",
        "<p>Le raisonnement utile part de l'usage. Pour <strong>regarder, partager et imprimer en petit format</strong>, une numérisation haute définition courante est très au-delà du nécessaire. Pour un <strong>tirage d'exposition ou un recadrage serré</strong>, la définition maximale se justifie — mais sur une sélection de quelques dizaines d'images, pas sur les huit cents vues du grenier.</p>",
        "<p>La stratégie la plus économique consiste souvent à numériser l'ensemble du fonds à une définition confortable, à trier tranquillement chez soi une fois les images à l'écran, puis à revenir faire numériser finement les quelques vues qui méritent un grand tirage. Les originaux vous ayant été rendus, c'est toujours possible.</p>",
    )),
    sec("couleur", "Ce que le temps a fait à vos couleurs", prose(
        "<p>Les films couleur n'ont pas tous vieilli de la même façon, et les dérives sont assez prévisibles pour être corrigées intelligemment.</p>",
        "<p>Les diapositives <strong>Ektachrome</strong> et les émulsions apparentées des années 1960 et 1970 virent typiquement vers le bleu-magenta, parfois violemment. D'autres films perdent leurs bleus et rosissent. Les <strong>Kodachrome</strong>, à l'inverse, sont réputés pour leur stabilité remarquable : une Kodachrome de 1965 bien conservée sort souvent avec des couleurs étonnamment justes.</p>",
        "<p>Ces dérives se corrigent, et c'est l'un des apports réels de la numérisation. Ce qui ne se corrige pas, c'est l'information absente : une diapositive très sous-exposée restera sombre, une zone brûlée restera blanche. La numérisation révèle ce que le film contient — tout ce qu'il contient, mais rien de plus.</p>",
    )),
])

PAGES = [vhs, s8, dia]
LINKS = {
    vhs["slug"]: ("Cassettes VHS et vidéo", "Reconnaître son format, juger l'état d'une bande, comprendre le transfert en temps réel."),
    s8["slug"]: ("Bobines Super 8 et 8 mm", "Super 8, Double 8 ou 9,5 mm Pathé, durée des bobines, syndrome du vinaigre."),
    dia["slug"]: ("Diapositives et négatifs", "Trier, estimer un volume, choisir la définition utile selon l'usage."),
}

for pg in PAGES:
    others = [(s, LINKS[s][0], LINKS[s][1]) for s in LINKS if s != pg["slug"]]
    path, size = build(pg, others)
    print("%-48s %6.1f Ko" % (os.path.basename(path), size / 1024))
