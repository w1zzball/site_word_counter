from typing import Generator
from functools import reduce
import string


def word_gen1(s:str)->Generator[str,None,None]:
    left=0
    while left <len(s):
        right = s.find(" ",left)
        if right == -1:
            yield s[left:]
            break
        yield s[left:right]
        left = right + 1

def word_gen2(s:str)->Generator[str,None,None]:
    for w in s.split():
        yield w if w.find("'")==-1 else w[:w.find("'")]

def word_gen3(s:str)->Generator[str,None,None]:
    #strips away surrounding punctuation
    for w in s.split():
        clean = w.strip(string.punctuation)
        if clean:
            yield clean

def word_gen4(s:str)->Generator[str,None,None]:
    #strips surrounding punctuation and removes content after apostrophe
    for w in s.split():
        clean = w.strip(string.punctuation)
        if clean:
            yield clean if clean.find("'")==-1 else clean[:clean.find("'")]

f = open('test.txt',newline='')
s = f.read() 
# s = "the cat sat on the the mat's"
def dict_count(d:dict,s:str)->dict:
    d[s]=d.get(s,0)+1
    return d

# r=reduce(dict_count,word_gen(s),{})
r=reduce(dict_count,word_gen4(s),{})
print(r)
