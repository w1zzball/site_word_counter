from typing import Generator
from functools import reduce 
import string, sys

def words(s:str)->Generator[str,None,None]:
    #strips away surrounding punctuation
    for w in s.split():
        clean = w.strip(string.punctuation)
        if clean:
            yield clean


def dict_count(d:dict,s:str)->dict:
    d[s]=d.get(s,0)+1
    return d
try:
    f = open(sys.argv[1])
    s = f.read() 
    r=reduce(dict_count,words(s),{})
    print(r)
except:
    FileNotFoundError("can't open file")
