from typing import Generator, Iterable
from functools import reduce 
import string, sys

def words(s:str)->Generator[str,None,None]:
    #strip away surrounding punctuation
    for w in s.split():
        clean = w.strip(string.punctuation)
        if clean:
            yield clean


def dict_count(d:dict,s:str)->dict:
    d[s]=d.get(s,0)+1
    return d

def stream_count(f:str)->dict[str,int]:
    return reduce(dict_count,words(f),{})

try:
    f = open(sys.argv[1])
    s = f.read() 
    r=stream_count(s)
    print(r)
except:
    print("ERROR OPENING FILE")
