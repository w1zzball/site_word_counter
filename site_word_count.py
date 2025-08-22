import urllib.request
from bs4 import BeautifulSoup
from typing import Generator
from functools import reduce 
from sys import argv
import string
import matplotlib.pyplot as plt

def get_words(s:str)->Generator[str,None,None]:
    #strip away surrounding punctuation
    for w in s.split():
        clean = w.strip(string.punctuation)
        if clean:
            yield clean


def dict_count(d:dict,s:str)->dict:
    d[s]=d.get(s,0)+1
    return d

def stream_count(f:str)->dict[str,int]:
    return reduce(dict_count,get_words(f),{})

try:
    if(len(argv)>1):
        site_url = argv[1]
    else:
        site_url =input("enter site url: ") 
    body = urllib.request.urlopen(site_url).read().decode('utf-8')
    soup = BeautifulSoup(body,'html.parser')
    site_text = soup.get_text()
    word_count = stream_count(site_text)
    words = list(word_count.keys())
    counts = list(word_count.values())
    print(counts)
    plt.plot(words,counts)
    plt.show()
except:
    print("ERROR OPENING SITE")


 
