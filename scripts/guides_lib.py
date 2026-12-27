#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genere les trois guides par support a partir d'un gabarit commun.

Les liens internes sont RELATIFS : seuls canonical, og:url, le sitemap et les
@id JSON-LD portent l'adresse absolue, concentree dans la constante BASE.
Changer de nom de domaine = changer BASE ici et relancer le script.
"""
import json
import os

BASE = "https://numerisationtarn.fr/"
OG = BASE + "og-numerisation-vhs-super8-albi-tarn.png"
TEL_A = "07 57 81 36 40"
TEL_E164 = "+33757813640"
MAPS = ("https://www.google.com/maps/dir/?api=1&destination="
        "23+avenue+Germain+T%C3%A9qui+81160+Saint-Ju%C3%A9ry")
PHOTO_NUM = "https://www.franckgphotographie.fr/numerisation"
GEO = (43.94851456213975, 2.210739448460117)
TODAY = "2026-09-12"

CSS = """
:root{--lightbox:#E8EBEE;--card:#FFF;--ink:#14171B;--ink-2:#4C555F;--line:rgba(20,23,27,.14);
--cyan:#0B6E87;--grease:#D14A1E;
--sans:"IBM Plex Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;
--display:"Archivo",var(--sans);--mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
--pad:clamp(18px,4vw,40px);--gap:clamp(48px,7vw,88px)}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%;scroll-padding-top:76px}
body{margin:0;background:var(--lightbox);color:var(--ink);font-family:var(--sans);
font-size:17.5px;line-height:1.65;-webkit-font-smoothing:antialiased}
img,svg{max-width:100%;display:block}
a{color:var(--cyan)}
:focus-visible{outline:3px solid var(--grease);outline-offset:3px;border-radius:2px}
.wrap{max-width:960px;margin:0 auto;padding-inline:var(--pad)}
.skip{position:absolute;left:-9999px;top:0;background:var(--ink);color:#fff;padding:12px 18px;z-index:99}
.skip:focus{left:8px;top:8px}
h1,h2,h3{font-family:var(--display);font-weight:800;line-height:1.07;letter-spacing:-.022em;margin:0}
h2{font-size:clamp(1.5rem,3.6vw,2.2rem);text-wrap:balance;margin-top:0}
h3{font-size:1.1rem;font-weight:600;letter-spacing:-.01em;line-height:1.28}
p{margin:0 0 1em}
.eyebrow{font-family:var(--mono);font-size:.72rem;font-weight:500;letter-spacing:.16em;
text-transform:uppercase;color:var(--cyan);margin:0 0 .9rem;display:flex;align-items:center;gap:.7em;flex-wrap:wrap}
.eyebrow::before{content:"";width:26px;height:2px;background:var(--cyan);flex:none}
.topbar{position:sticky;top:0;z-index:50;background:var(--ink);color:#fff;border-bottom:1px solid rgba(255,255,255,.1)}
.topbar .wrap{display:flex;align-items:center;gap:14px;min-height:60px;padding-block:9px}
.brand{font-family:var(--display);font-weight:800;font-size:.98rem;color:#fff;text-decoration:none;line-height:1.15}
.brand span{display:block;font-family:var(--mono);font-weight:500;font-size:.62rem;letter-spacing:.14em;
text-transform:uppercase;color:#96A2AE;margin-top:2px}
.tel-pill{margin-left:auto;background:var(--grease);color:#fff;text-decoration:none;font-family:var(--mono);
font-weight:500;font-size:.9rem;padding:11px 16px;border-radius:3px;white-space:nowrap}
.tel-pill:hover{background:#B93D15}
.crumb{font-family:var(--mono);font-size:.74rem;letter-spacing:.05em;color:var(--ink-2);padding-top:26px}
.crumb a{color:var(--ink-2)}
.crumb span{color:var(--grease);margin:0 .5em}
.hero{padding-top:clamp(22px,3vw,34px);padding-bottom:clamp(26px,4vw,40px)}
.hero h1{font-size:clamp(1.9rem,5.2vw,3.2rem);max-width:20ch;text-wrap:balance}
.hero h1 em{font-style:normal;color:var(--cyan)}
.lede{font-size:clamp(1.04rem,2vw,1.2rem);color:var(--ink-2);max-width:64ch;margin-top:1.2rem}
.cta-row{display:flex;flex-wrap:wrap;gap:12px;margin-top:1.8rem;align-items:center}
.btn{display:inline-flex;align-items:center;gap:10px;text-decoration:none;font-weight:600;font-size:1rem;
padding:14px 21px;border-radius:3px;border:1.5px solid transparent}
.btn--call{background:var(--grease);color:#fff}
.btn--call:hover{background:#B93D15}
.btn--ghost{border-color:rgba(20,23,27,.28);color:var(--ink)}
.btn--ghost:hover{background:rgba(20,23,27,.06)}
.brief{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--grease);
border-radius:3px;padding:clamp(20px,2.8vw,30px);margin-top:clamp(26px,3.5vw,40px)}
.brief h2{font-size:1.1rem;font-weight:600;margin-bottom:.8rem}
.brief>p{color:var(--ink-2);font-size:1rem;max-width:78ch}
.brief dl{margin:1.2rem 0 0;display:grid;border-top:1px solid var(--line)}
.brief dl>div{display:grid;gap:2px 20px;padding:11px 0;border-bottom:1px solid var(--line)}
@media(min-width:640px){.brief dl>div{grid-template-columns:minmax(160px,.8fr) 2.6fr;align-items:baseline}}
.brief dt{font-family:var(--mono);font-size:.71rem;letter-spacing:.11em;text-transform:uppercase;color:var(--cyan)}
.brief dd{margin:0;font-size:.97rem;color:var(--ink-2)}
.brief dd strong{color:var(--ink);font-weight:600}
.section{padding-block:var(--gap)}
.section+.section{padding-top:0}
.section__head{max-width:70ch;margin-bottom:clamp(22px,3vw,34px)}
.section__head p{margin-top:.9rem;color:var(--ink-2)}
.prose{max-width:72ch}
.prose p{color:var(--ink-2)}
.prose h3{margin:1.9em 0 .5rem;color:var(--ink)}
.tbl{display:grid;gap:1px;background:var(--line);border:1px solid var(--line);border-radius:3px;overflow:hidden}
.tbl__row{background:var(--card);padding:16px clamp(14px,2vw,22px);display:grid;gap:6px}
.tbl__k{font-family:var(--display);font-weight:600;font-size:1rem;color:var(--ink)}
.tbl__v{font-size:.95rem;color:var(--ink-2);margin:0}
@media(min-width:720px){.tbl__row{grid-template-columns:minmax(190px,.85fr) 2.3fr;align-items:baseline;gap:24px}}
.note{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--cyan);
border-radius:3px;padding:clamp(18px,2.4vw,26px);margin-top:clamp(20px,2.6vw,30px)}
.note p{margin-bottom:0;color:var(--ink-2);font-size:.97rem;max-width:76ch}
.note p+p{margin-top:.8em}
.faq details{border-bottom:1px solid var(--line);padding:4px 0}
.faq summary{list-style:none;cursor:pointer;padding:18px 40px 18px 0;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary h3{display:inline;font-family:var(--display);font-weight:600;font-size:1.04rem;line-height:1.35}
.faq summary::after{content:"+";position:absolute;right:6px;top:50%;transform:translateY(-50%);
font-family:var(--mono);font-size:1.3rem;color:var(--grease);line-height:1}
.faq details[open] summary::after{content:"\\2013"}
.faq summary:hover h3{color:var(--cyan)}
.faq .answer{padding:0 clamp(0px,4vw,44px) 20px 0;color:var(--ink-2);font-size:1rem}
.faq .answer p:last-child{margin-bottom:0}
.dark{background:var(--ink);color:#E4E9ED}
.dark h2{color:#fff}
.dark a{color:#8FC6D8}
.dark .btn--ghost{border-color:rgba(255,255,255,.34);color:#fff}
.dark .btn--ghost:hover{background:rgba(255,255,255,.1);border-color:rgba(255,255,255,.6)}
.dark .eyebrow{color:#8FC6D8}
.dark .eyebrow::before{background:#8FC6D8}
.contact-line{font-family:var(--display);font-weight:800;font-size:clamp(1.4rem,3.6vw,2rem);
letter-spacing:-.02em;text-decoration:none;color:#fff;display:inline-block;margin-bottom:.35rem}
.contact-line:hover{color:var(--grease)}
address{font-style:normal;font-size:1.03rem;line-height:1.7;color:#B7C1CA}
.next{display:grid;gap:clamp(12px,1.6vw,18px);grid-template-columns:1fr}
@media(min-width:700px){.next{grid-template-columns:1fr 1fr}}
.next a{display:block;background:var(--card);border:1px solid var(--line);border-radius:3px;
padding:20px 22px;text-decoration:none;color:var(--ink)}
.next a:hover{border-color:var(--cyan)}
.next strong{display:block;font-family:var(--display);font-weight:600;font-size:1.04rem;margin-bottom:.35rem}
.next span{font-size:.94rem;color:var(--ink-2)}
.foot{background:var(--ink);color:#8C99A5;font-size:.86rem;padding-block:36px}
.foot a{color:#C9D3DB}
.foot .updated{font-family:var(--mono);font-size:.72rem;letter-spacing:.06em;color:#69747F;margin-top:14px}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""


def business_node():
    """Fiche etablissement partagee : MEME @id que index.html (#labo)."""
    return {
        "@type": ["LocalBusiness", "ProfessionalService"],
        "@id": BASE + "#labo",
        "name": "Franck G Photographie — Labo photo et numérisation",
        "url": BASE,
        "telephone": TEL_E164,
        "email": "franckgalinie.photo@gmail.com",
        "priceRange": "€€",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "23 avenue Germain Téqui",
            "addressLocality": "Saint-Juéry",
            "postalCode": "81160",
            "addressRegion": "Tarn",
            "addressCountry": "FR",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "hasMap": MAPS,
        "sameAs": [
            "https://www.franckgphotographie.fr",
            "https://www.facebook.com/FranckGPhotographie",
            "https://www.instagram.com/franck_photographie81",
        ],
    }


def graph(pg):
    url = BASE + pg["slug"]
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": url + "#webpage",
                "url": url,
                "name": pg["title"],
                "description": pg["desc"],
                "inLanguage": "fr-FR",
                "isPartOf": {"@id": BASE + "#website"},
                "about": {"@id": url + "#service"},
                "primaryImageOfPage": {"@id": BASE + "#image"},
                "breadcrumb": {"@id": url + "#breadcrumb"},
                "datePublished": "2026-08-06",
                "dateModified": TODAY,
                "speakable": {
                    "@type": "SpeakableSpecification",
                    "cssSelector": ["#en-bref"],
                },
            },
            business_node(),
            {
                "@type": "BreadcrumbList",
                "@id": url + "#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1,
                     "name": "Numérisation VHS, Super 8 et argentique — Albi / Tarn",
                     "item": BASE},
                    {"@type": "ListItem", "position": 2, "name": pg["crumb"]},
                ],
            },
            {
                "@type": "Service",
                "@id": url + "#service",
                "name": pg["service_name"],
                "serviceType": pg["service_type"],
                "description": pg["service_desc"],
                "provider": {"@id": BASE + "#labo"},
                "areaServed": [
                    {"@type": "AdministrativeArea", "name": "Tarn (81)"},
                    {"@type": "City", "name": "Albi"},
                    {"@type": "City", "name": "Saint-Juéry"},
                ],
                "availableChannel": {
                    "@type": "ServiceChannel",
                    "serviceLocation": {"@id": BASE + "#labo"},
                    "servicePhone": TEL_E164,
                },
                "offers": {
                    "@type": "Offer", "priceCurrency": "EUR",
                    "availability": "https://schema.org/InStock",
                    "url": BASE + "#tarifs",
                },
            },
            {
                "@type": "FAQPage",
                "@id": url + "#faq",
                "isPartOf": {"@id": url + "#webpage"},
                "mainEntity": [
                    {"@type": "Question", "@id": url + "#" + q["id"], "name": q["q"],
                     "acceptedAnswer": {"@type": "Answer", "text": q["a"]}}
                    for q in pg["faq"]
                ],
            },
        ],
    }


SHELL = """<!DOCTYPE html>
<html lang="fr-FR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="fr-fr" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">

<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="author" content="Franck Galinié — Franck G Photographie">
<meta name="geo.region" content="FR-81">
<meta name="geo.placename" content="Saint-Juéry, Albi, Tarn">
<meta name="geo.position" content="{lat};{lon}">
<meta name="ICBM" content="{lat}, {lon}">
<meta name="theme-color" content="#14171B">

<meta property="og:type" content="article">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Franck G Photographie — Labo &amp; numérisation, Tarn">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Studio Franck G Photographie, numérisation à Saint-Juéry près d'Albi">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{og_title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og}">

<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="{fonts}">
<link rel="stylesheet" href="{fonts}" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="{fonts}"></noscript>

<style>{css}</style>
</head>
<body>

<a class="skip" href="#contenu">Aller au contenu</a>

<header class="topbar">
  <div class="wrap">
    <a class="brand" href="./">Franck G Photographie<span>Labo &amp; numérisation · Tarn</span></a>
    <a class="tel-pill" href="tel:{tel_e164}">{tel_a}</a>
  </div>
</header>

<main id="contenu">
<div class="wrap">
  <nav class="crumb" aria-label="Fil d'Ariane">
    <a href="./">Numérisation Tarn</a><span>/</span>{crumb}
  </nav>
</div>

<section class="hero">
  <div class="wrap">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
    <div class="cta-row">
      <a class="btn btn--call" href="tel:{tel_e164}">Appeler le {tel_a}</a>
      <a class="btn btn--ghost" href="./#infos">Adresse et horaires</a>
    </div>

    <section class="brief" id="en-bref" aria-labelledby="en-bref-t">
      <h2 id="en-bref-t">En bref</h2>
      <p>{brief_intro}</p>
      <dl>
{brief_rows}
      </dl>
    </section>
  </div>
</section>

{body}

<section class="section" id="faq" aria-labelledby="faq-t">
  <div class="wrap">
    <div class="section__head">
      <p class="eyebrow">Questions fréquentes</p>
      <h2 id="faq-t">{faq_title}</h2>
    </div>
    <div class="faq">
{faq_html}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="next-t">
  <div class="wrap">
    <div class="section__head">
      <p class="eyebrow">Autres supports</p>
      <h2 id="next-t">Les autres guides</h2>
    </div>
    <div class="next">
{next_html}
    </div>
  </div>
</section>

<section class="section dark" id="venir" aria-labelledby="venir-t">
  <div class="wrap">
    <p class="eyebrow">Passer au studio</p>
    <h2 id="venir-t">{cta_title}</h2>
    <p style="color:#A9B4BF;max-width:66ch;margin-top:.9rem">{cta_text}</p>
    <p style="margin-top:1.6rem"><a class="contact-line" href="tel:{tel_e164}">{tel_a}</a></p>
    <address>
      <strong style="color:#fff">Studio Franck G Photographie</strong><br>
      23 avenue Germain Téqui<br>
      81160 Saint-Juéry (Tarn)
    </address>
    <p style="margin-top:20px;display:flex;flex-wrap:wrap;gap:12px">
      <a class="btn btn--call" href="{maps}" target="_blank" rel="noopener">Itinéraire vers le studio</a>
      <a class="btn btn--ghost" href="{photo_num}" target="_blank" rel="noopener">Numérisation sur franckgphotographie.fr</a>
    </p>
    <p style="color:#8C99A5;font-size:.92rem;margin-top:16px">Dépôt sans rendez-vous du lundi au vendredi. Parking devant le studio, accès de plain-pied.</p>
  </div>
</section>

</main>

<footer class="foot">
  <div class="wrap">
    <p style="margin:0"><strong style="color:#fff">Franck G Photographie</strong> — Studio photo, labo et numérisation à Saint-Juéry, près d'Albi (Tarn). <a href="./">Toutes les prestations de numérisation</a> · <a href="https://www.franckgphotographie.fr" target="_blank" rel="noopener">Prestations photo</a></p>
    <p class="updated">Page mise à jour le <time datetime="{today}">{today_h}</time></p>
  </div>
</footer>

<script type="application/ld+json">
{ld}
</script>

</body>
</html>
"""

FONTS = ("https://fonts.googleapis.com/css2?family=Archivo:wght@600;800"
         "&family=IBM+Plex+Mono:wght@500&family=IBM+Plex+Sans:wght@400;600&display=swap")


def rows(pairs):
    out = []
    for k, v in pairs:
        out.append("        <div><dt>%s</dt><dd>%s</dd></div>" % (k, v))
    return "\n".join(out)


def faq_block(items):
    out = []
    for q in items:
        out.append(
            '      <details id="%s">\n'
            '        <summary><h3>%s</h3></summary>\n'
            '        <div class="answer"><p>%s</p></div>\n'
            '      </details>' % (q["id"], q["q"], q["a"])
        )
    return "\n".join(out)


def next_block(others):
    out = []
    for href, title, desc in others:
        out.append('      <a href="%s"><strong>%s</strong><span>%s</span></a>' % (href, title, desc))
    return "\n".join(out)


def build(pg, others):
    url = BASE + pg["slug"]
    html = SHELL.format(
        title=pg["title"], desc=pg["desc"], url=url, og=OG, og_title=pg["og_title"],
        lat=GEO[0], lon=GEO[1], css=CSS, fonts=FONTS,
        tel_e164=TEL_E164, tel_a=TEL_A, maps=MAPS, photo_num=PHOTO_NUM,
        crumb=pg["crumb"], eyebrow=pg["eyebrow"], h1=pg["h1"], lede=pg["lede"],
        brief_intro=pg["brief_intro"], brief_rows=rows(pg["brief"]),
        body=pg["body"], faq_title=pg["faq_title"], faq_html=faq_block(pg["faq"]),
        next_html=next_block(others),
        cta_title=pg["cta_title"], cta_text=pg["cta_text"],
        today=TODAY, today_h="12 septembre 2026",
        ld=json.dumps(graph(pg), ensure_ascii=False, indent=2),
    )
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), pg["slug"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path, len(html)
