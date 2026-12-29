"""Pack every song page into songbook.html, the one file to open.

Run from anywhere:  python3 build_songbook.py
1. Copies songbook.css, the poet's own css from poets/, and songbook.js into each song page,
   so each page also works alone. The poet is the class on the page's <html> tag.
2. Writes songbook.html: one wall per poet, with every song page stored inside the file.
   The picture on a poet's wall comes from the song whose art block is marked data-wall.
"""
import html
import json
import re
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
OUTPUT = FOLDER / "songbook.html"
CSS = (FOLDER / "songbook.css").read_text(encoding="utf-8")
POET_CSS = {p.stem: p.read_text(encoding="utf-8") for p in sorted((FOLDER / "poets").glob("*.css"))}
JS = (FOLDER / "songbook.js").read_text(encoding="utf-8")

HOME = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>চয়নের গানের খাতা</title>
<style>
{css}</style>
</head>
<body>
<div id="home">
  <header class="cover"><h1 lang="bn">চয়নের গানের খাতা</h1></header>
  <main class="hall">
{walls}
  </main>
</div>
<iframe id="reader" title="Song" hidden></iframe>
<script>
{js}</script>
<script type="application/json" id="pages">{pages}</script>
<script>
const pages = JSON.parse(document.getElementById('pages').textContent);
const home = document.getElementById('home');
const reader = document.getElementById('reader');
const homeTitle = document.title;

function show() {{
  const page = pages[location.hash.slice(1)];
  home.hidden = Boolean(page);
  themeButton.hidden = Boolean(page);
  reader.hidden = !page;
  document.title = page ? page.title : homeTitle;
  if (page) reader.srcdoc = page.html;
  else setTheme(localStorage.getItem('songbook-theme') === 'dark' ? 'dark' : 'light');
}}

addEventListener('hashchange', show);
addEventListener('message', event => {{
  if (event.source === reader.contentWindow && event.data === 'songbook-home') location.hash = '';
}});
show();
</script>
</body>
</html>
"""

WALL = """  <section class="poet {poet}">
    <div class="art" aria-hidden="true">{art}</div>
    <h2 lang="bn">{name}</h2>
    <ul>
{items}
    </ul>
  </section>"""

ITEM = """      <li><a href="#{id}"><b lang="bn">{title}</b>
        <span>{by}</span>
        <span class="gist">{line}</span></a></li>"""


def replace_block(page, tag, name, content):
    pattern = rf'(<{tag} id="{name}">\n).*?(</{tag}>)'
    page, count = re.subn(pattern, lambda m: m[1] + content + m[2], page, flags=re.S)
    if count != 1:
        raise ValueError(f"expected one {name} block, found {count}")
    return page


def detail(page, name):
    found = re.search(rf'<meta name="song-{name}" content="([^"]*)">', page)
    if not found:
        raise ValueError(f"missing song-{name}")
    return found[1]


songs = []
walls = {}
for path in sorted(FOLDER.glob("*.html")):
    if path == OUTPUT:
        continue
    page = path.read_text(encoding="utf-8")
    poet = re.search(r'<html lang="en" class="([a-z]+)">', page)[1]
    page = replace_block(page, "style", "songbook-css", CSS + POET_CSS[poet])
    page = replace_block(page, "script", "songbook-js", JS)
    path.write_text(page, encoding="utf-8")
    title = html.unescape(re.search(r"<title>(.*?)</title>", page)[1])
    facts = [detail(page, n) for n in ("year", "type", "raga", "tala")]
    song = {
        "id": path.stem, "title": title, "html": page,
        "line": detail(page, "line"), "by": " · ".join(f for f in facts if f),
    }
    songs.append(song)
    wall = walls.setdefault(poet, {"poet": poet, "name": detail(page, "poet-bn"), "songs": []})
    art = re.search(r'id="art" data-wall>\n(.*?)\n  </div>', page, flags=re.S)
    if art:
        wall["art"] = art[1]
    wall["songs"].append(ITEM.format(**song))

pages = json.dumps({s["id"]: {"title": s["title"], "html": s["html"]} for s in songs}, ensure_ascii=False)
OUTPUT.write_text(HOME.format(
    css=CSS + "".join(POET_CSS.values()), js=JS,
    walls="\n".join(WALL.format(items="\n".join(w["songs"]), **w) for _, w in sorted(walls.items())),
    pages=pages.replace("<", "\\u003c"),
), encoding="utf-8")
print(f"{OUTPUT.name}: {len(songs)} songs")
