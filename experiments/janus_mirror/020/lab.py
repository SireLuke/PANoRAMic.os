"""Embed exact region vertices as rounded display coordinates for the offline lab."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
from regions import ABC,region

def table():
    out = {}
    for e in (90,95,99,100):
        out[e] = {}
        for n in (1,2,3):
            for ids in combinations(range(3),n):
                p = region([ABC[i] for i in ids],F(e,100))
                out[e][''.join('ABC'[i] for i in ids)] = [[round(float(x),10),round(float(y),10)] for x,y in p]
    return json.dumps(out,separators=(',',':'))

if __name__=='__main__':
    src = Path(__file__).with_name('lab.html.in').read_text()
    assert src.count('REGION_TABLE')==1
    Path(__file__).with_name('Janus-020.html').write_text(src.replace('REGION_TABLE',table()))
