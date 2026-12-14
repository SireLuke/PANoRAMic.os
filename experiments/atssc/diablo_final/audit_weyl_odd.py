# independent check: in W(A3),W(D4),W(B3)? enumerate all subgroups' obstruction via elements: every nonidentity involution of W reverses a root
import itertools
def roots_A(n):
    R=[]
    for i in range(n+1):
        for j in range(n+1):
            if i!=j:
                v=[0]*(n+1);v[i]=1;v[j]=-1;R.append(tuple(v))
    return R
def roots_D(n):
    R=[]
    for i in range(n):
        for j in range(i+1,n):
            for a in(1,-1):
                for b in(1,-1):
                    v=[0]*n;v[i]=a;v[j]=b;R.append(tuple(v))
    return R
def refl(r,x):
    d=sum(a*a for a in r);p=sum(a*b for a,b in zip(r,x))
    return tuple(xi-2*p*ri//d if (2*p*ri)%d==0 else None for xi,ri in zip(x,r))
def group(R):
    idx={r:i for i,r in enumerate(R)}
    gens=[tuple(idx[refl(r,x)] for x in R) for r in R]
    e=tuple(range(len(R)));G={e};fr=[e]
    while fr:
        nf=[]
        for g in fr:
            for s in gens:
                h=tuple(s[g[i]] for i in range(len(R)))
                if h not in G:G.add(h);nf.append(h)
        fr=nf
    return G,idx
for name,R in(('A3',roots_A(3)),('D4',roots_D(4)),('A4',roots_A(4))):
    G,idx=group(R);neg=[idx[tuple(-a for a in r)] for r in R]
    e=tuple(range(len(R)));bad=0;inv=0
    for g in G:
        if g==e:continue
        gg=tuple(g[g[i]] for i in range(len(R)))
        if gg==e:
            inv+=1
            if not any(g[i]==neg[i] for i in range(len(R))):bad+=1
    print(name,'|W|=',len(G),'involutions',inv,'not reversing a root:',bad)
