"""Replay the archived exceptions with a separate polynomial basis and test one extra visit."""
from collections import Counter
import mpmath as mp
from stress import take
from survey import ROOT, np

def independent_matrix():
    # Reconstruct from coordinates with 70 digits. Eliminate z^2 and the constant.
    mp.mp.dps = 70
    a = 1+mp.sqrt(2)
    r = mp.pi/12
    rows = []
    for i in range(24):
        x,y,z = [(1 if (i//3)&(4>>j) else -1)*(a if i%3==j else 1)
                 /mp.sqrt(a*a+2) for j in range(3)]
        h = mp.sqrt(x*x+y*y)
        triad = []
        for k in range(3):
            f = (i%2+2*k)*mp.pi/3
            u,v,w = [mp.cos(r)*p+mp.sin(r)*(mp.cos(f)*e+mp.sin(f)*n)
                     for p,e,n in [(x,-y/h,-x*z/h),(y,x/h,-y*z/h),(z,0,h)]]
            triad.append([u**b*v**c*w**d for d in (0,1) for b in range(5-d)
                          for c in range(5-d-b) if b+c+d])
        rows.extend([[p-q for p,q in zip(t,triad[0])] for t in triad[1:]])
    return rows

def eliminate(rows):
    # Column sweep with row pivoting. This is high precision, not interval arithmetic.
    j = 0
    for col in range(24):
        i = max(range(j,len(rows)),key=lambda k:abs(rows[k][col]))
        if abs(rows[i][col])<mp.mpf('1e-48'):
            continue
        rows[i],rows[j] = rows[j],rows[i]
        for k in range(j+1,len(rows)):
            f = rows[k][col]/rows[j][col]
            for m in range(col+1,24):
                rows[k][m] -= f*rows[j][m]
        j += 1
    return j

def main():
    cases = [list(map(int,line.split()[1:])) for line in (ROOT/'census.txt').read_text().splitlines()
             if line.startswith('Exception')]
    assert len(set(map(tuple,cases)))==52
    counts = Counter(tuple(sum(i%3==j for i in ids) for j in range(3)) for ids in cases)
    print('Dominant-axis counts',dict(counts))
    assert counts=={(6,6,0):52}
    rows = independent_matrix()
    ranks = Counter(eliminate([rows[2*i+j][:] for i in ids for j in range(2)]) for ids in cases)
    print('70-digit ranks',dict(ranks))
    assert ranks=={22:52}
    A = take(4).reshape(24,2,24)
    for roll in [30,60]:
        R = take(4,roll).reshape(24,2,24)
        wins, quality, floors = [], [], []
        for ids in cases:
            base = A[ids].reshape(-1,24)
            sv = [np.linalg.svd(np.vstack([base,R[i]]),compute_uv=False)[-1] for i in ids]
            wins.append(int(np.sum(np.array(sv)>1e-9)))
            quality.append(max(sv))
            floors.append(min(sv))
        assert min(wins)==12
        print('Smallest repaired sigma %.8g'%min(floors))
        print('Roll',roll,'successful choices per case',sorted(Counter(wins).items()),
              'worst best sigma %.8g'%min(quality))

if __name__=='__main__':
    main()
