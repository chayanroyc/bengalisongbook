"""Print the readable text of a saved web page.   python3 -I tools/page_text.py page.html"""
import html
import re
import sys


def page_text(raw):
    raw = re.sub(r"(?is)<(script|style).*?</\1>", "", raw)
    raw = re.sub(r"(?i)<br\s*/?>|</(p|div|li|tr|h\d)>", "\n", raw)
    return re.sub(r"\s*\n\s*", "\n", html.unescape(re.sub(r"<[^>]+>", " ", raw)))


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8", errors="replace") as page:
        print(page_text(page.read()))
