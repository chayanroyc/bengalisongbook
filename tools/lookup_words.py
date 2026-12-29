"""Look up Bengali words in the Samsad Bengali-English Dictionary.

python3 tools/lookup_words.py আঁখি দুয়ার বিরহ
Give the plain dictionary form (বিরহ, not বিরহে). "none" means that the word is not a headword.
"""
import html
import re
import sys
import urllib.parse
import urllib.request

URL = "https://dsal.uchicago.edu/cgi-bin/app/biswas-bengali_query.py?"


def lookup(word):
    # The dictionary stores ড় and য় as single letters, so try that spelling first.
    single = word.replace("\u09a1\u09bc", "\u09dc").replace("\u09af\u09bc", "\u09df")
    for spelling in dict.fromkeys([single, word]):
        query = urllib.parse.urlencode({"qs": spelling, "searchhws": "yes"})
        request = urllib.request.Request(URL + query, headers={"User-Agent": "Mozilla/5.0"})
        text = urllib.request.urlopen(request, timeout=30).read().decode()
        text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text)))
        start = text.find("( p.")
        if start > 0:
            return text[start:].split("Search Form")[0].strip()[:600]
    return "none"


for word in sys.argv[1:]:
    print(f"= {word}: {lookup(word)}")
