"""Export two redesigned schedules and a worked input for the reader."""
from fractions import Fraction as F
from pathlib import Path
import json
import nine
import ten
from reader import report

ROOT = Path(__file__).resolve().parent


def encode(rows):
    return json.dumps(rows,separators=(',',':'))+'\n'


def main():
    rows = ten.design()
    (ROOT/'ten.json').write_text(encode(rows))
    (ROOT/'nine.json').write_text(encode(nine.design()))
    measurements = []
    # Approximate display model with all six effect types and X=2.
    for t,r in enumerate(rows):
        reading = []
        for i,(p,q) in enumerate(zip(r['line'],r['site'])):
            y = 17*t + F(i,3)-F(p,5)+r['sign']*F(q,7)
            if i==q==0:
                y += 3+2*r['sign']
            y += F((7*t+5*i)%11-5,50)
            if t==7:
                y = F(900-11*i)
            reading.append(y)
        measurements.append(reading)
    text = ''.join(','.join(map(str,r))+'\n' for r in measurements)
    (ROOT/'example.csv').write_text(text)
    print(report(measurements,F(1,10)))


if __name__=='__main__':
    main()
