"""Check one song page before it goes into the songbook.

python3 tools/check_song.py song.html lyrics.txt [quoted_source.txt ...]
lyrics.txt holds only the lyric lines, copied by script from the source page, never retyped.
Each quoted_source.txt is a book or page that the interpretations quote.
Exits with an error if a hard check fails. Quotes that are not found are listed for you to judge,
because translations of the song's own words also sit inside quotation marks.
"""
import html
import re
import sys
import unicodedata
from html.parser import HTMLParser

META = ("poet", "poet-bn", "year", "type", "raga", "tala", "line")
SECTIONS = ("The life behind the song", "Literary and philosophical reading",
            "The music, and why it suits the words", "If the poet were alive today",
            "AI’s perspective", "Sources")
VOID = {"meta", "link", "br"}


class Tags(HTMLParser):
    def __init__(self):
        super().__init__()
        self.open, self.wrong = [], []

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.open.append(tag)

    def handle_endtag(self, tag):
        if not self.open or self.open.pop() != tag:
            self.wrong.append((tag, self.getpos()))


def read(path):
    with open(path, encoding="utf-8", errors="replace") as file:
        return file.read()


def plain(markup):
    return html.unescape(re.sub(r"<[^>]+>", "", markup))


def letters(text):
    """Compare lyrics without spaces or invisible joiners, in one Unicode form."""
    return re.sub(r"\s", "", unicodedata.normalize("NFC", text).replace("\u200c", ""))


def loose(text):
    text = unicodedata.normalize("NFC", html.unescape(re.sub(r"<[^>]+>", " ", text)))
    for old, new in (("’", "'"), ("“", '"'), ("”", '"'), ("_", ""), ("--", " ")):
        text = text.replace(old, new)
    return re.sub(r"\s+", " ", text).lower()


page = read(sys.argv[1])
lyric = "".join(plain(x) for x in re.findall(r'(?s)<p class="lyric"[^>]*>(.*?)</p>', page))
lines = page.count('class="lyric"')
tags = Tags()
tags.feed(page)
checks = {
    "lyrics match the source": letters(lyric) == letters(read(sys.argv[2])),
    "every line has an interpretation": page.count('class="reading"') == lines > 0,
    "every line has a Roman version": page.count('class="roman"') == lines,
    "no em dashes": "\u2014" not in page,
    "nothing left to fill in": "[[" not in page and "TODO" not in page,
    "tags are balanced": not tags.open and not tags.wrong,
    "details for the home page": all(f'name="song-{m}"' in page for m in META),
    "all sections present": all(f"<summary>{s}</summary>" in page for s in SECTIONS),
}
for name, passed in checks.items():
    print("ok  " if passed else "FAIL", name)

sources = [loose(read(path)) for path in sys.argv[3:]]
if sources:
    for passage in re.findall(r'(?s)<p class="reading">(.*?)</p>', page):
        for quote in re.findall("“(.+?)”", plain(passage)):
            if not any(loose(quote).rstrip(".,") in source for source in sources):
                print("quote not found, please judge:", quote)
sys.exit(not all(checks.values()))
