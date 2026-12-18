# -*- coding: utf-8 -*-
"""
Génère projects/*.html, portfolio.html et la sélection de l'accueil (index.html)
à partir de _build/projects_data.py.

    python3 _build/build.py          (depuis la racine du site)

Nécessite Pillow (pip install pillow) pour lire les dimensions des images.
"""
import os, re, html
from PIL import Image
from projects_data import PROJECTS, CATEGORIES, ARCHIVES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = "assets/projects/"
SITE = "https://hilarionv.github.io/bara/"
CAT = dict(CATEGORIES)
e = html.escape


def dims(rel):
    try:
        with Image.open(os.path.join(ROOT, ASSETS, rel + ".webp")) as im:
            return im.size
    except FileNotFoundError:
        raise SystemExit(f"Image introuvable : {ASSETS}{rel}.webp")


def href(p, pre=""):
    return pre + (p.get("href") or f"projects/{p['slug']}.html")


# ---------------------------------------------------------------- shared chrome
def head(title, desc, pre, image=None, url=""):
    og = f'\n    <meta property="og:image" content="{SITE}{ASSETS}{image}.webp">' if image else ""
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{e(title)}</title>
    <meta name="description" content="{e(desc)}">
    <link rel="canonical" href="{SITE}{url}">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{e(title)}">
    <meta property="og:description" content="{e(desc)}">{og}
    <link rel="icon" href="{pre}images/Logo BARA - 1.png">
    <script>document.documentElement.classList.add('js');if(/[?&]edit\\b/.test(location.search))document.documentElement.classList.add('edit-mode');</script>
    <link rel="stylesheet" href="{pre}style.css?v=5">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,100..900;1,100..900&display=swap" rel="stylesheet">
</head>
<body>"""


def nav(pre):
    return f"""        <div class="top">
            <div class="nav-links">
                <div class="logo">
                    <a href="{pre}index.html"><img src="{pre}images/Logo BARA - 1.png" alt="BARA WRLD — accueil"></a>
                </div>
                <div class="navi">
                    <a href="{pre}index.html">ACCUEIL</a>
                    <a href="{pre}index.html#services">SERVICES</a>
                    <a href="{pre}portfolio.html" data-m>PORTFOLIO</a>
                </div>
                <div class="nav-actions">
                    <a href="https://hilarionv.github.io/PORTFOLIO/" target="_blank" rel="noopener" class="nav-hv">HV</a>
                    <a href="{pre}index.html#contact" class="nav-contact">CONTACT</a>
                </div>
            </div>
        </div>"""


def footer(pre):
    return f"""    <footer>
        <div class="footer-top">
            <div class="footer-brand">
                <img src="{pre}images/Logo BARA - 1.png" alt="Bara">
                <h3>BARA WRLD</h3>
            </div>
            <div class="footer-nav">
                <a href="{pre}index.html">ACCUEIL</a>
                <a href="{pre}index.html#services">SERVICES</a>
                <a href="{pre}portfolio.html">PORTFOLIO</a>
            </div>
            <div class="footer-hv">
                <p>DÉCOUVRIR AUSSI</p>
                <a href="https://hilarionv.github.io/PORTFOLIO/" target="_blank" rel="noopener" class="footer-hv-link">
                    <span>HV</span>
                </a>
            </div>
        </div>
        <div class="footer-copy">
            <p>© 2026 BARA WRLD — Tous droits réservés</p>
        </div>
    </footer>
    <script src="{pre}script.js?v=5"></script>
</body>
</html>
"""


# ---------------------------------------------------------------- cards
def card(p, pre, eager=False, size=None):
    cat = p.get("label") or CAT[p["cat"]]
    size = size or p["size"]
    loading = "eager" if eager else "lazy"
    if p.get("type_cover"):
        t = p["type_cover"]
        visual = (f'<div class="pf-type tone-{t["tone"]}"><span class="pf-big">{e(t["big"])}</span>'
                  f'<span class="pf-small">{e(t["small"])}</span></div>')
    else:
        w, h = dims(p["cover"] + "-card")
        visual = (f'<img src="{pre}{ASSETS}{p["cover"]}-card.webp" alt="{e(p["name"])} — {e(cat)}" '
                  f'width="{w}" height="{h}" loading="{loading}" decoding="async">')
    has_video = p["cat"] == "video" or any(x.get("kind") == "videos" for x in p.get("sections", []))
    vid = ' <span class="pf-play" aria-hidden="true">▶</span>' if has_video else ""
    cats = p["cat"] + (" video" if has_video and p["cat"] != "video" else "")
    return f"""            <a class="pf-card {size} reveal" href="{href(p, pre)}" data-cat="{cats}">
                {visual}{vid}
                <div class="pf-info">
                    <div>
                        <p>{e(cat.upper())}</p>
                        <h4>{e(p['name'])}</h4>
                    </div>
                    <span>+</span>
                </div>
            </a>"""


# ---------------------------------------------------------------- project page
def img_tag(rel, alt, pre, cls=""):
    w, h = dims(rel)
    return (f'<img src="{pre}{ASSETS}{rel}.webp" alt="{e(alt)}" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async"{(" class=" + chr(34) + cls + chr(34)) if cls else ""}>')


def section_html(s, p, pre):
    out = [f'        <section class="pj-section reveal">\n            <h2 class="pj-h2">{e(s["title"])}</h2>']
    if s["kind"] == "images":
        layout = s.get("layout", "masonry")
        if layout == "masonry" and len(s["items"]) == 1:
            layout = "single"
        cls = {"masonry": "galerie pj-gallery", "stack": "pj-stack pj-gallery", "duo": "pj-duo pj-gallery",
               "single": "pj-stack pj-single pj-gallery"}[layout]
        imgs = "\n".join(f"                {img_tag(r, p['name'] + ' — ' + s['title'], pre)}" for r in s["items"])
        out.append(f'            <div class="{cls}">\n{imgs}\n            </div>')
    elif s["kind"] == "videos":
        figs = []
        for rel, orient, cap in s["items"]:
            figs.append(f"""                <figure class="pj-video {orient}">
                    <video controls playsinline preload="none" poster="{pre}{ASSETS}{rel}-poster.webp">
                        <source src="{pre}{ASSETS}{rel}.mp4" type="video/mp4">
                    </video>
                    <figcaption>{e(cap)}</figcaption>
                </figure>""")
        n = len(s["items"])
        out.append(f'            <div class="pj-videos n{n}">\n' + "\n".join(figs) + "\n            </div>")
    if s.get("caption"):
        out.append(f'            <p class="pj-caption">{e(s["caption"])}</p>')
    out.append("        </section>")
    return "\n".join(out)


def project_page(p, prev_p, next_p):
    pre = "../"
    cat = CAT[p["cat"]]
    title = f"{p['name']} — {cat} | BARA WRLD"
    desc = f"{p['name']} : {p.get('collab', cat)}. {p.get('tagline', '')} Une réalisation BARA WRLD, studio créatif."
    style = ""  # en-tête simple, identique pour toutes les pages
    sub = f'<p class="pj-sub">{e(p["subtitle"])}</p>' if p.get("subtitle") else ""

    meta = []
    if p.get("sector"):
        meta.append(("Secteur", e(p["sector"])))
    if p.get("collab"):
        meta.append(("Collaboration", e(p["collab"])))
    if p.get("roles"):
        meta.append(("Mon rôle", "<ul>" + "".join(f"<li>{e(r)}</li>" for r in p["roles"]) + "</ul>"))
    meta_html = "\n".join(f'                <div class="pj-meta-item"><p class="pj-label">{k}</p><div>{v}</div></div>'
                          for k, v in meta)

    intro_html = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(p.get("intro", "")))  # **gras**
    intro = f'\n            <p class="pj-intro">{intro_html}</p>' if p.get("intro") else ""

    results = ""
    if p.get("results"):
        tiles = "\n".join(f'                <div class="pj-stat"><span>{e(r["value"])}</span><p>{e(r["label"])}</p></div>'
                          for r in p["results"])
        note = f'\n            <p class="pj-caption">{e(p["results_note"])}</p>' if p.get("results_note") else ""
        results = f"""        <section class="pj-results-wrap reveal">
            <h2 class="pj-h2 light">RÉSULTATS</h2>
            <div class="pj-results n{len(p['results'])}">
{tiles}
            </div>{note}
        </section>"""

    sections = "\n".join(section_html(s, p, pre) for s in p.get("sections", []))

    missing = ""
    if p.get("missing"):
        lis = "".join(f"<li>{e(m)}</li>" for m in p["missing"])
        missing = f"""        <!-- Emplacements à compléter : visibles uniquement avec ?edit à la fin de l'adresse -->
        <section class="pj-missing">
            <p class="pj-label">MÉDIAS À AJOUTER — {e(p['name'])}</p>
            <ul>{lis}</ul>
            <p>Dossier : {ASSETS}{p['slug']}/</p>
        </section>"""

    def nxt(q, label):
        return (f'<a class="pj-next-link" href="{href(q, pre)}"><p class="pj-label">{label}</p>'
                f'<h3>{e(q["name"])}</h3></a>')

    return f"""{head(title, desc, pre, p.get('cover'), f'projects/{p["slug"]}.html')}
    <header class="header-project"{style}>
{nav(pre)}
        <div class="top1">
            <div class="hero-left">
                <p class="hero-tag">{e((p.get('label') or cat).upper())}</p>
                <h1>{e(p['name'])}</h1>{sub}
                <p class="hero-desc">{e(p.get('tagline', ''))}</p>
            </div>
        </div>
    </header>

    <main class="pj">
        <a class="pj-back" href="{pre}portfolio.html">← PORTFOLIO</a>
        <section class="pj-head reveal">
            <div class="pj-meta">
{meta_html}
            </div>{intro}
        </section>

{results}
{sections}
{missing}
{feature_teaser(p, pre)}

        <nav class="pj-next" aria-label="Autres projets">
            {nxt(prev_p, '← PRÉCÉDENT')}
            <a class="pj-all" href="{pre}portfolio.html">TOUS LES PROJETS</a>
            {nxt(next_p, 'SUIVANT →')}
        </nav>

        <div class="retour">
            <a href="{pre}index.html" aria-label="Retour à l'accueil"><svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960" width="24px" fill="#FFFFFF"><path d="M240-200h120v-240h240v240h120v-360L480-740 240-560v360Zm-80 80v-480l320-240 320 240v480H520v-240h-80v240H160Zm320-350Z"/></svg></a>
        </div>
    </main>
{footer(pre)}"""


# ---------------------------------------------------------------- portfolio page
def filters():
    btns = ['<button type="button" class="pf-filter active" data-filter="all">TOUT</button>']
    btns += [f'<button type="button" class="pf-filter" data-filter="{k}">{e(v.upper())}</button>' for k, v in CATEGORIES]
    return '        <div class="pf-filters" role="group" aria-label="Filtrer par catégorie">\n            ' + \
        "\n            ".join(btns) + "\n        </div>"


def portfolio_page():
    pre = ""
    cards = "\n".join(card(p, pre, i < 4) for i, p in enumerate(PROJECTS))
    arch = "\n".join(f"            {img_tag(r, 'Archive BARA WRLD', pre)}" for r in ARCHIVES)
    desc = ("Portfolio BARA WRLD : identités visuelles, design graphique, campagnes publicitaires, "
            "community management et production audiovisuelle.")
    return f"""{head('Portfolio | BARA WRLD — Studio créatif', desc, pre, 'deds/deds-board-02', 'portfolio.html')}
    <header class="header-project">
{nav(pre)}
        <div class="top1">
            <div class="hero-left">
                <p class="hero-tag">STUDIO CRÉATIF</p>
                <h1>PORTFOLIO</h1>
                <p class="hero-desc">Branding, design graphique, communication digitale et production audiovisuelle.</p>
            </div>
        </div>
    </header>

    <main>
{feature_band(pre)}
        <section class="projets pf-section" id="projets">
            <h1>PROJETS</h1>
            <h4>Sélection de collaborations</h4>
{filters()}
            <div class="pf-grid">
{cards}
            </div>
        </section>

        <h1 style="text-align: center; color: blue; margin-top: 100px;">ARCHIVES</h1>
        <div class="galerie pj-gallery">
{arch}
        </div>

        <div class="retour">
            <a href="index.html" aria-label="Retour à l'accueil"><svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960" width="24px" fill="#FFFFFF"><path d="M240-200h120v-240h240v240h120v-360L480-740 240-560v360Zm-80 80v-480l320-240 320 240v480H520v-240h-80v240H160Zm320-350Z"/></svg></a>
        </div>
    </main>
{footer(pre)}"""


def featured():
    return next((p for p in PROJECTS if p.get("feature")), None)


def feature_band(pre):
    """Grande bande « Nouveau clip » : vidéo lisible directement."""
    p = featured()
    if not p:
        return ""
    rel, _, cap = next(x for s in p["sections"] if s["kind"] == "videos" for x in s["items"])
    return f"""    <section class="pf-feature reveal" aria-label="{e(p['name'])}">
        <div class="pf-feature-text">
            <p class="pf-feature-tag">NOUVEAU · {e(p.get('label', '').upper())}</p>
            <h2>{e(p['name'])}</h2>
            <p class="pf-feature-artist">{e(p.get('subtitle', ''))}</p>
            <p class="pf-feature-desc">{e(p.get('tagline', ''))}</p>
            <a href="{href(p, pre)}" class="hero-btn">DÉCOUVRIR LE PROJET</a>
        </div>
        <div class="pf-feature-media">
            <video controls playsinline preload="none" poster="{pre}{ASSETS}{p['cover']}.webp">
                <source src="{pre}{ASSETS}{rel}.mp4" type="video/mp4">
            </video>
        </div>
    </section>"""


def feature_teaser(p_current, pre):
    f = featured()
    if not f or f is p_current:
        return ""
    return f"""        <a class="pf-teaser reveal" href="{href(f, pre)}">
            <img src="{pre}{ASSETS}{f['cover']}-card.webp" alt="" loading="lazy" decoding="async">
            <span><small>NOUVEAU · {e(f.get('label', '').upper())}</small><strong>{e(f['name'])}</strong><em>{e(f.get('subtitle', ''))}</em></span>
            <b aria-hidden="true">▶</b>
        </a>"""


def home_selection():
    sel = sorted([p for p in PROJECTS if p.get("home")], key=lambda p: p["home"])
    return "\n".join(card(p, "", size=p.get("home_size")) for p in sel)


def main():
    os.makedirs(os.path.join(ROOT, "projects"), exist_ok=True)
    pages = [p for p in PROJECTS if not p.get("href")]
    for i, p in enumerate(pages):
        html_ = project_page(p, pages[i - 1], pages[(i + 1) % len(pages)])
        with open(os.path.join(ROOT, "projects", p["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(html_)
    with open(os.path.join(ROOT, "portfolio.html"), "w", encoding="utf-8") as f:
        f.write(portfolio_page())
    idx = os.path.join(ROOT, "index.html")
    s = open(idx, encoding="utf-8").read()
    s, n = re.subn(r"(<!-- SELECTION:START -->\n).*?(\s*<!-- SELECTION:END -->)",
                   lambda m: m.group(1) + home_selection() + m.group(2), s, flags=re.S)
    s, n2 = re.subn(r"(<!-- FEATURE:START -->\n).*?(\s*<!-- FEATURE:END -->)",
                    lambda m: m.group(1) + feature_band("") + m.group(2), s, flags=re.S)
    if n or n2:
        open(idx, "w", encoding="utf-8").write(s)
    print(f"{len(pages)} pages projets, portfolio.html, sélection accueil {'mise à jour' if n else 'NON trouvée'}")


if __name__ == "__main__":
    main()
