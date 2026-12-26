#!/usr/bin/env python3
"""Writes both pages in every language from texts.py: ./build.py. English lies at the root, the others in folders."""
from html import escape
from pathlib import Path

from texts import MAIL, QUESTIONS, TEXTS

SITE = "https://rkhakov.github.io/spoloh-support/"
ROOT = Path(__file__).parent
GLOBE = '<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8"/><ellipse cx="10" cy="10" rx="3.6" ry="8"/><path d="M2.6 7h14.8M2.6 13h14.8"/></svg>'


def folder(code):
    return "" if code == "en" else f"{code}/"


def page(code, file, body, title, description, kind):
    t, up = TEXTS[code], "" if code == "en" else "../"
    path = "" if file == "index.html" else file
    logo = "logo-ru.webp" if code == "ru" else "logo.webp"
    width, height = (1200, 217) if code == "ru" else (1200, 240)
    alternates = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{SITE}{folder(c)}{path}">' for c in TEXTS)
    links = "\n".join(
        f'<li><a lang="{c}" hreflang="{c}" href="{up}{folder(c) or "./"}{path}"{" aria-current=page" if c == code else ""}>{o["name"]}</a></li>'
        for c, o in TEXTS.items())
    other = f'<a href="{"privacy.html" if kind == "support" else "./"}">{t["policy"] if kind == "support" else t["support"]}</a>'
    image = f'<img src="{up}art/{logo}" width="{width}" height="{height}" alt="{t["game"]}">'
    if kind == "policy":
        image = f'<a href="./">{image}</a>'
    contact, rest = body
    html = f"""<!DOCTYPE html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0b1330">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:image" content="{SITE}art/share.jpg">
{alternates}
<link rel="alternate" hreflang="x-default" href="{SITE}{path}">
<link rel="icon" href="{up}art/icon.png">
<link rel="apple-touch-icon" href="{up}art/icon.png">
<link rel="stylesheet" href="{up}style.css">
</head>
<body class="{kind}">
<header class="hero">
<img src="{up}art/{"support" if kind == "support" else "privacy"}.webp" alt="" fetchpriority="high">
<div class="bar column">
<details class="languages">
<summary class="glass">{GLOBE}{t["name"]}</summary>
<ul class="glass">
{links}
</ul>
</details>
</div>
<div class="title">
{image}
<h1>{t["support"] if kind == "support" else t["policy"]}</h1>
</div>
{contact}</header>
{rest}
<footer><div class="column">{other}<a href="mailto:{MAIL}">{MAIL}</a></div></footer>
</body>
</html>
"""
    out = ROOT / folder(code) / file
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")


for code, t in TEXTS.items():
    up = "" if code == "en" else "../"
    contact = f"""<section class="contact glass">
<p>{t["lead"]}</p>
<a class="button" href="mailto:{MAIL}?subject=Spoloh">{t["write"]}</a>
<a class="address" href="mailto:{MAIL}?subject=Spoloh">{MAIL}</a>
<p>{t["bug"]}</p>
</section>
"""
    cards = "\n".join(
        f'<section class="card glass"><img src="{up}art/{picture}.webp" width="400" height="400" alt="" loading="lazy"><div><h3>{t[key][0]}</h3><p>{t[key][1]}</p></div></section>'
        for picture, key in QUESTIONS)
    page(code, "index.html", (contact, f'<main class="questions column">\n<h2>{t["questions"]}</h2>\n<div class="cards">\n{cards}\n</div>\n</main>'),
         f'{t["game"]}: {t["support"]}', t["lead"], "support")
    mail = f'<a href="mailto:{MAIL}">{MAIL}</a>'
    sections = "\n".join(f"<h2>{h}</h2>\n<p>{p.format(mail=mail)}</p>" for h, p in t["sections"])
    page(code, "privacy.html", ("", f'<main><article>\n<div class="promise glass"><strong>{t["none"]}</strong>{t["none2"]}</div>\n<p>{t["date"]}</p>\n{sections}\n</article></main>'),
         f'{t["game"]}: {t["policy"]}', t["none"], "policy")
