# Independent sampling check for ATSSC-007 on E8: random elements of W(E8); every even-order element's odd-part-killed power is an involution; test it reverses a root.
import numpy as np, itertools, random
random.seed(8)
# E8 simple roots (Bourbaki), doubled integer coords
S=[[1,-1,-1,-1,-1,-1,-1,1],[2,2,0,0,0,0,0,0],[-2,2,0,0,0,0,0,0],[0,-2,2,0,0,0,0,0],[0,0,-2,2,0,0,0,0],[0,0,0,-2,2,0,0,0],[0,0,0,0,-2,2,0,0],[0,0,0,0,0,-2,2,0]]
S=[np.array(s,dtype=np.int64) for s in S]  # doubled; (1/2)(1,-1,..,1) = alpha1 ; norm^2 doubled = 8
def refl(a):  # exact: x - 2(x.a)/(a.a) a, a.a=8 in doubled -> integer matrix
    return (np.eye(8,dtype=np.int64)*8 - 2*np.outer(a,a))//8 if False else None
# use float matrices on true coordinates
A=[s/2.0 for s in S]
M=[np.eye(8)-2*np.outer(a,a)/(a@a) for a in A]
# all 240 roots
roots=set()
for i in range(8):
    for j in range(i+1,8):
        for si in(1,-1):
            for sj in(1,-1):
                v=[0]*8;v[i]=si;v[j]=sj;roots.add(tuple(float(x) for x in v))
for signs in itertools.product((1,-1),repeat=8):
    if signs.count(-1)%2==0: roots.add(tuple(x/2 for x in signs))
R=np.array(sorted(roots)); assert len(R)==240
# confirm simple-root reflections preserve R
Rs={tuple(np.round(r,6)) for r in R}
for m in M: assert {tuple(np.round(m@r,6)) for r in R}==Rs
def order(g):
    x=g.copy();k=1
    while not np.allclose(x,np.eye(8),atol=1e-6):
        x=x@g;k+=1
        if k>200:return None
    return k
def reverses(w):
    img=np.round((R@w.T),6)
    return any(np.allclose(img[i],-R[i],atol=1e-6) for i in range(240))
cnt_even=0;bad=0;odd_bad=0;cnt_odd=0;inv_classes=set()
for _ in range(6000):
    g=np.eye(8)
    for _ in range(random.randint(5,60)): g=g@random.choice(M)
    n=order(g)
    if n is None: continue
    if n%2==1:
        cnt_odd+=1
        if n>1 and reverses(g): odd_bad+=1
        continue
    cnt_even+=1
    t=n
    while t%2==0:t//=2
    w=np.linalg.matrix_power(g,t)  # 2-part
    k=1
    while True:
        x=np.linalg.matrix_power(w,k)
        if np.allclose(x@x,np.eye(8),atol=1e-6) and not np.allclose(x,np.eye(8),atol=1e-6): inv=x;break
        k+=1
    tr=round(float(np.trace(inv)))
    inv_classes.add(tr)
    if not reverses(inv): bad+=1
print("odd-order sampled:",cnt_odd,"odd elements reversing a root:",odd_bad)
print("even-order sampled:",cnt_even,"derived involutions NOT reversing a root:",bad)
print("traces of involutions seen (8-2*dim(-1 eigenspace)):",sorted(inv_classes))
print("PASS" if bad==0 and odd_bad==0 else "FAIL")
