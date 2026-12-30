"""Pack every song page into songbook.html, the one file to open.

Run from anywhere:  python3 build_songbook.py
1. Copies songbook.css, the poet's own css from poets/, and songbook.js into each song page,
   so each page also works alone. The poet is the class on the page's <html> tag.
2. Writes songbook.html: a home page with one band per poet, a page of songs for each poet,
   and every song page stored inside the file. A poet's picture comes from the song whose
   art block is marked data-wall.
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
# The home page lists the poets in this order. A new poet needs a line here.
# Ramprasad's year is disputed: about 1718 to 1723.
BORN = {"ramprasad": 1720, "atulkrishna": 1857, "tagore": 1861, "dwijendralal": 1863, "nazrul": 1899}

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
  <header class="cover"><a class="back" href="#" hidden>← All poets</a><h1 lang="bn">চয়নের গানের খাতা</h1></header>
  <main class="hall">
{poets}
  </main>
</div>
<iframe id="reader" title="Song" hidden></iframe>
<script>
{js}</script>
<script type="application/json" id="pages">{pages}</script>
<script>
const pages = JSON.parse(document.getElementById('pages').textContent);
const home = document.getElementById('home');
const poets = [...document.querySelectorAll('.poet')];
const allPoets = document.querySelector('.cover .back');
const homeTitle = document.title;
let reader = document.getElementById('reader');

// The address after # is empty (all poets), a poet, or a song. A song opens on top of its poet's page.
function show() {{
  const name = location.hash.slice(1);
  const page = pages[name];
  const poet = poets.find(p => p.dataset.poet === (page ? page.poet : name));
  const moved = poet !== poets.find(p => p.classList.contains('open'));
  for (const p of poets) {{ p.classList.toggle('open', p === poet); p.hidden = Boolean(poet) && p !== poet; }}
  home.classList.toggle('one-poet', Boolean(poet));
  allPoets.hidden = !poet;
  if (moved) scrollTo(0, 0);
  home.inert = themeButton.hidden = Boolean(page);
  document.body.classList.toggle('reading-song', Boolean(page));
  document.title = page ? page.title : poet ? poet.querySelector('h2').textContent : homeTitle;
  // A new frame each time, so that a song does not add a second step to the browser's back button.
  const frame = reader.cloneNode();
  frame.hidden = !page;
  if (page) frame.srcdoc = page.html;
  else {{ frame.removeAttribute('srcdoc'); setTheme(localStorage.getItem('songbook-theme') === 'dark' ? 'dark' : 'light'); }}
  reader.replaceWith(frame);
  reader = frame;
}}

addEventListener('hashchange', show);
addEventListener('message', event => {{
  if (event.source === reader.contentWindow && event.data === 'songbook-back') location.hash = pages[location.hash.slice(1)].poet;
}});
show();
</script>
</body>
</html>
"""

POET = """  <section class="poet {poet}" data-poet="{poet}">
    <div class="art" aria-hidden="true">{art}</div>
    <h2 lang="bn"><a href="#{poet}">{name}</a></h2>
    <p class="count">{count}</p>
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
poets = {}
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
        "id": path.stem, "poet": poet, "title": title, "html": page,
        "line": detail(page, "line"), "by": " · ".join(f for f in facts if f),
    }
    songs.append(song)
    wall = poets.setdefault(poet, {"poet": poet, "name": detail(page, "poet-bn"), "songs": []})
    art = re.search(r'id="art" data-wall>\n(.*?)\n  </div>', page, flags=re.S)
    if art:
        wall["art"] = art[1]
    wall["songs"].append(ITEM.format(**song))

pages = json.dumps({s["id"]: {k: s[k] for k in ("poet", "title", "html")} for s in songs}, ensure_ascii=False)
OUTPUT.write_text(HOME.format(
    css=CSS + "".join(POET_CSS.values()), js=JS,
    poets="\n".join(
        POET.format(items="\n".join(w["songs"]), count=f"{len(w['songs'])} song{'s' * (len(w['songs']) > 1)}",
                    **{k: w[k] for k in ("poet", "name", "art")})
        for w in sorted(poets.values(), key=lambda w: BORN[w["poet"]])),
    pages=pages.replace("<", "\\u003c"),
), encoding="utf-8")
print(f"{OUTPUT.name}: {len(songs)} songs")
