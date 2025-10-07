import urllib.request
from bs4 import BeautifulSoup
from typing import Generator
from functools import reduce
from sys import argv
import string
import matplotlib.pyplot as plt


def get_words(s: str) -> Generator[str, None, None]:
    # strip away surrounding punctuation
    for w in s.split():
        clean = w.strip(string.punctuation).lower()
        if clean:
            yield clean


def dict_count(d: dict, s: str) -> dict:
    r = d
    r[s] = r.get(s, 0) + 1
    return r


def stream_count(f: str) -> dict[str, int]:
    return reduce(dict_count, get_words(f), {})


def dict_filter(d: dict[str, int], n: int):
    res = {}
    for w in d:
        if d[w] > n:
            res[w] = d[w]
    return res


try:
    if len(argv) > 1:
        site_url = argv[1]
    else:
        site_url = input("enter site url: ")
    body = urllib.request.urlopen(site_url).read().decode("utf-8")
    soup = BeautifulSoup(body, "html.parser")
    site_text = soup.get_text()
    word_count = stream_count(site_text)
    word_count = dict_filter(word_count, 4)
    words = list(word_count.keys())
    counts = list(word_count.values())
    print(counts)
    plt.bar(words, counts)
    plt.xticks(rotation=90)
    plt.xlabel("Frequency")
    plt.ylabel("Word")
    plt.title(f"Word frequency for {site_url}")
    plt.show()
except:
    print("error opening site")
