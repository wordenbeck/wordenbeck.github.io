"""Erzeugt alle HTML-Seiten aus einer Vorlage.

  index.html               Startseite (Glas-Hero mit iPhone-Karussell, Querkacheln)
  <id>/index.html          Projektseite je Projekt (Demo im iPhone bzw. Browserfenster)
  warum/index.html         Warum diese Seite als Messenger-Chat (assets/warum/)
  ueber-mich/index.html    Über mich als Match-Karte (eigene Skripte in assets/ueber-mich/)
  lebenslauf/index.html    Ausführliches Profil (Zahlen, Stationen, Stärken)
  impressum/, datenschutz/ Rechtliches (assets/recht.js)

Aufruf:  python3 _build/make-pages.py   (aus dem Portfolio-Ordner)
Inhalte stehen in content.js, Aufbau und Aussehen in assets/ – hier nur das Gerüst.
"""
from pathlib import Path
import base64
import hashlib
import html
import json
import subprocess
import time

# Versionsnummer an CSS/JS, damit Browser nach Änderungen nicht die alte Fassung aus dem Zwischenspeicher zeigen
V = time.strftime("%Y%m%d%H%M%S")

# Sicherheitsregel für den Browser (Content Security Policy): Skripte, Bilder, Schriften und Demos nur von der
# eigenen Seite. Das kleine Skript im Kopf (Hell/Dunkel) ist über seinen Fingerabdruck (Hash) freigegeben.
# Look „Bühne“ (assets/buehne.css) startet hell und merkt sich Hell/Dunkel getrennt vom ruhigen Look
THEME_JS = ("try{var h=document.documentElement,b=localStorage.getItem('look')=='buehne';if(b)h.dataset.look='buehne';"
            "h.dataset.theme=localStorage.getItem(b?'theme-buehne':'theme')||(b?'light':'dark')}catch(e){}")
CSP = ("default-src 'self'; script-src 'self' 'sha256-" +
       base64.b64encode(hashlib.sha256(THEME_JS.encode()).digest()).decode() +
       "'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; frame-src 'self'; "
       "connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'")

# Vorschau beim Teilen (LinkedIn & Co.): Diese Dienste führen kein JavaScript aus, darum stehen Text und Bild fest im HTML
SITE = "https://wordenbeck.github.io/"
DESCRIPTION = "Produkte für den eigenen Alltag und für Menschen in meinem Umfeld – gebaut von Thomas Wordenbeck."

PORTFOLIO = Path(__file__).resolve().parent.parent
IDS = ["rolle", "kalo", "mahlzeit", "human", "vuca", "punkte", "zirkus", "loch", "schleuder", "ohr"]
CSS = ["core.css", "glas-base.css", "glas-pages.css"]


def projects():
    """Titel, Kurztext und Vorschaubild je Projekt aus content.js (braucht Node; ohne Node bleiben die allgemeinen Texte)."""
    code = ("global.window={};require(process.argv[1]);const o={};for(const p of window.CONTENT.projects)"
            "o[p.id]={title:p.title,tagline:p.de.tagline,image:(p.preview.stills||[p.preview.pan])[0]};console.log(JSON.stringify(o))")
    try:
        return json.loads(subprocess.run(["node", "-e", code, str(PORTFOLIO / "content.js")], capture_output=True, text=True, check=True).stdout)
    except (OSError, subprocess.CalledProcessError) as e:
        print("Hinweis: Projekttexte fürs Teilen nicht gelesen:", e)
        return {}


INFO = projects()
TITLES = {"match": "Über mich", "chat": "Warum diese Seite", "about": "Lebenslauf", "impressum": "Impressum", "datenschutz": "Datenschutz"}


def page(kind, root, project=None, legal=None):
    info = INFO.get(project, {})
    name = info.get("title") or TITLES.get(legal or kind)
    title = f"{name} – Thomas Wordenbeck" if name else "Thomas Wordenbeck"
    description = html.escape(f"{info['tagline']}. Ein Projekt von Thomas Wordenbeck.".replace("..", ".") if info else DESCRIPTION)
    image = info.get("image", "img/ueber-mich/headshot.jpg")
    title = html.escape(title)
    match = kind == "match"
    chat = kind == "chat"
    # Match-Karte ohne glas-pages.css (Klassen wie .nums würden sich sonst überschneiden)
    css = (["core.css", "glas-base.css", "ueber-mich/ueber-mich.css"] if match else
           ["core.css", "glas-base.css", "warum/chat.css"] if chat else
           CSS + (["home.css"] if kind == "home" else []) + (["frag-mich.css"] if kind in ("home", "project") else []))
    links = "\n".join(f'<link rel="stylesheet" href="{root}assets/{c}?v={V}">' for c in css)
    js = (["ueber-mich/profil.js", "ueber-mich/match.js", "ueber-mich/weiter.js"] if match else
          ["warum/chat.js"] if chat else ["recht.js"] if legal else
          ["app.js"] + (["frag-mich.js"] if kind in ("home", "project") else []))
    links += f'\n<link rel="stylesheet" href="{root}assets/buehne.css?v={V}">'
    scripts = "\n".join(f'<script src="{root}assets/{j}?v={V}"></script>' for j in js)
    kind = "about" if match else "story" if chat else kind
    demo = (f'<script src="{root}demo-player.js?v={V}"></script>\n<script src="{root}demo-scripts.js?v={V}"></script>\n'
            if kind == "project" else "")
    pid = (f' data-project="{project}"' if project else "") + (f' data-legal="{legal}"' if legal else "")
    return f"""<!doctype html>
<html lang="de" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Thomas Wordenbeck">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:locale" content="de_DE">
<meta name="twitter:card" content="{"summary_large_image" if "spiele/" in image or "rolle" in image or "human" in image else "summary"}">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<script>{THEME_JS}</script>
<meta name="color-scheme" content="dark light">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/fonts/fonts.css?v={V}">
{links}
</head>
<body data-page="{kind}" data-root="{root}"{pid}>
<div id="app"></div>
<script src="{root}content.js?v={V}"></script>
{demo}<script src="{root}assets/core.js?v={V}"></script>
<script src="{root}assets/glas-ui.js?v={V}"></script>
{scripts}
</body>
</html>
"""


def write(rel, text):
    path = PORTFOLIO / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


write("index.html", page("home", ""))
for pid in IDS:
    write(f"{pid}/index.html", page("project", "../", pid))
write("warum/index.html", page("chat", "../"))
write("ueber-mich/index.html", page("match", "../"))
write("lebenslauf/index.html", page("about", "../"))
write("impressum/index.html", page("legal", "../", legal="impressum"))
write("datenschutz/index.html", page("legal", "../", legal="datenschutz"))
print("Seiten geschrieben:", 6 + len(IDS))
