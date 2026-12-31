"""JANUS 006 · symbolic identities and a deterministic numerical sweep."""
import json, math
import sympy as S

def check(ok, name):
    if not ok:
        raise ArithmeticError(name)

def zero(expr, name):
    check(S.cancel(expr) == 0, name)

def symbolic():
    # z=tanh(k(x-d)), dx=k(1-z²) d/dz, dt=-4k² dx on this pulse.
    z,k=S.symbols('z k')
    f=2*k**2*(1-z**2)
    dx=lambda g:k*(1-z**2)*S.diff(g,z)
    zero(-4*k**2*dx(f)+6*f*dx(f)+dx(dx(dx(f))), 'KdV')
    # R(x,t)=u(-x,t) obeys R_t=+6 R R_x + R_xxx
    E,O,Ex,Ox,E3,O3=S.symbols('E O Ex Ox E3 O3')
    ut=-6*(E+O)*(Ex+Ox)-E3-O3
    rt=6*(E-O)*(Ex-Ox)+E3-O3
    zero((ut+rt)/2+6*(E*Ox+O*Ex)+O3,'even evolution')
    zero((ut-rt)/2+6*(E*Ex+O*Ox)+E3,'odd evolution')
    # p=tanh(kx), b=tanh(kd), normalized by peak height.
    p,b,s,w=S.symbols('p b s w')
    right=1-((p-b)/(1-p*b))**2
    left=1-((p+b)/(1+p*b))**2
    avg=(1-w)*(1-s)*(1+s*w)/(1-s*w)**2
    zero((right+left)/2-avg.subs({w:b*b,s:p*p}), 'even profile')
    zero((right-left)/2-2*p*b*(1-p*p)*(1-b*b)/(1-p*p*b*b)**2,'odd profile')
    zero(S.diff(avg,s)-(1-w)*(3*w-1-w*(3-w)*s)/(1-s*w)**3,'peak count')
    # Folding the reciprocal square root, cosh(kh ± kd) from exponentials.
    a,m=S.symbols('a m',positive=True) # exp(kh), exp(kd)
    ch=lambda q:(q+1/q)/2
    sh=lambda q:(q-1/q)/2
    plus,minus=ch(a/m),ch(a*m)
    zero((plus+minus)/(2*ch(m))-ch(a),'recover scale')
    zero((minus-plus)/(2*ch(m)*sh(a))-sh(m)/ch(m),'recover side')
    zero((ch(a*m)/ch(m)-ch(a))/sh(a)-sh(m)/ch(m),'later reading')

def sech2(x):
    return 1/math.cosh(x)**2

def run():
    symbolic()
    n=0
    worst=[0.0]*4
    cases={'one':0,'two':0}
    bcrit=math.atanh(1/math.sqrt(3))
    for k in (.5,.75,1,1.25,1.5,2):
        for j in range(-40,41):
            d=j/(10*k)
            for h in (.35,.8,1.25):
                for gain in (.5,1.,2.):
                    def u(x,dt=0):
                        return gain*2*k*k*sech2(k*(x-d-4*k*k*dt))
                    def E(x,dt=0):
                        return (u(x,dt)+u(-x,dt))/2
                    def O(x):
                        return (u(x)-u(-x))/2
                    for x in (0.,h,-h,2*h):
                        check(abs(E(x)+O(x)-u(x))<1e-13,'reconstruct')
                        check(abs(E(x)-E(-x))+abs(O(x)+O(-x))==0,'parity')
                        check(abs(E(x)-E(x,-d/(2*k*k)))<1e-13,'same folded frame')
                    w=math.tanh(k*d)**2
                    two=w>1/3
                    cases['two' if two else 'one']+=1
                    peak=math.atanh(math.sqrt((3*w-1)/(w*(3-w))))/k if two else 0.
                    check(all(E(peak)+1e-11>=E(i/(10*k)) for i in range(56)),'peak')
                    if two: check(E(peak)>E(0),'split')
                    # A calibrated scale factor in the pulse is not required.
                    L,Z,R=[1/math.sqrt(u(x)) for x in (-h,0,h)]
                    K=math.acosh((L+R)/(2*Z))/h
                    B=(L-R)/(2*Z*math.sinh(K*h))
                    signed=math.atanh(B)/K
                    G=math.cosh(K*signed)**2/(2*K*K*Z*Z)
                    # A second folded center ratio at known later time fixes sign.
                    dt=.15
                    ratio=math.sqrt(u(0)/u(0,dt))
                    beta=4*K**3*dt
                    B2=(ratio-math.cosh(beta))/math.sinh(beta)
                    timed=math.atanh(B2)/K
                    for i,(got,want) in enumerate([(K,k),(signed,d),(G,gain),(timed,d)]):
                        worst[i]=max(worst[i],abs(got-want))
                    check((u(h)>u(-h))==(d>0),'side bit')
                    n+=1
    check(n==4374 and max(worst)<1e-8,'sweep tolerance')
    # Fold of an off-center pulse is not by itself a KdV evolution.
    # At x=0, E_x and E_xxx vanish. E_t=16 k^5 sech²(kd) tanh(-kd).
    check(abs(16*sech2(1)*math.tanh(-1))>1,'residual at k=d=1')
    # k=1, d=±1, later center at lag 1/4. Closed error boundary.
    late=[2.,2*sech2(2)]
    eps=(late[0]-late[1])/2
    mid=sum(late)/2
    check(all(abs(abs(v-mid)-eps)<1e-14 for v in late),'midpoint')
    return dict(witness=dict(fold_center=2*sech2(1),later=late,threshold=eps),symbolic='PASS',cases=n,peak_counts=cases,critical_k_abs_d=bcrit,
                critical_k3_abs_time_from_crossing=bcrit/4,
                max_abs_errors=dict(zip(('k','signed_d','gain','timed_d'),worst)),
                tolerance=1e-8)
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
