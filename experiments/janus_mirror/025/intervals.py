"""Integer intervals. I(a,b) means [a/2**160, b/2**160]."""
from math import isqrt, factorial
from fractions import Fraction as F
from functools import lru_cache

P=160
S=1<<P


def up(a,b):
    return -((-a)//b)


class I:
    __slots__='l','h'

    def __init__(self,l,h):
        assert type(l)==type(h)==int and l<=h
        self.l,self.h=l,h

    def __add__(self,x):
        x=q(x)
        return I(self.l+x.l,self.h+x.h)

    __radd__=__add__

    def __neg__(self):
        return I(-self.h,-self.l)

    def __sub__(self,x):
        return self+-q(x)

    def __rsub__(self,x):
        return -self+x

    def __mul__(self,x):
        if type(x)==int:
            return I(self.l*x,self.h*x) if x>=0 else I(self.h*x,self.l*x)
        x=q(x)
        v=(self.l*x.l,self.l*x.h,self.h*x.l,self.h*x.h)
        return I(min(v)>>P,-((-max(v))>>P))

    __rmul__=__mul__

    def __truediv__(self,x):
        if type(x)==int and x>0:
            return I(self.l//x,up(self.h,x))
        x=q(x)
        if x.h<0:
            return (-self)/(-x)
        assert x.l>0
        return self*I(S*S//x.h,up(S*S,x.l))

    def __rtruediv__(self,x):
        return q(x)/self

    def widen(self,x):
        return I(self.l-x,self.h+x)

    def mag(self):
        return max(abs(self.l),abs(self.h))

    def mid(self):
        return (self.l+self.h)//2

    def square(self):
        a,b=self.l**2,self.h**2
        return I(0 if self.l<=0<=self.h else min(a,b)//S,up(max(a,b),S))


def q(x):
    if isinstance(x,I):
        return x
    if type(x)==int:
        return I(S*x,S*x)
    assert isinstance(x,F)
    return I((S*x.numerator)//x.denominator,up(S*x.numerator,x.denominator))


class C:
    __slots__='r','i'

    def __init__(self,r,i=0):
        self.r,self.i=q(r),q(i)

    def __add__(self,z):
        if isinstance(z,C):
            return C(self.r+z.r,self.i+z.i)
        return C(self.r+z,self.i)

    __radd__=__add__

    def __mul__(self,z):
        if isinstance(z,C):
            return C(self.r*z.r-self.i*z.i,self.r*z.i+self.i*z.r)
        return C(self.r*z,self.i*z)

    __rmul__=__mul__

    def inv(self):
        d=self.r.square()+self.i.square()
        return C(self.r/d,-self.i/d)

    def widen(self,n):
        return C(self.r.widen(n),self.i.widen(n))

    def point(self):
        # Complex center is strictly within 2^-110 in modulus.
        a,b=self.r.mid(),self.i.mid()
        assert (self.r.h-self.r.l)+(self.i.h-self.i.l)<(S>>110)
        return a,b


def odd(x,alternating):
    # 56 terms. Remainder at most (1/3)^113/(1-1/9).
    x=q(x)
    assert x.mag()*3<=S+4
    y=x.square()*(-1 if alternating else 1)
    value=q(0)
    for k in reversed(range(56)):
        value=value*y+q(1)/(2*k+1)
    assert 2*S*pow(S+4,113)<pow(3*S,113)
    return (x*value).widen(1)


PI=odd(F(1,5),True)*16-odd(F(1,239),True)*4
LN2=odd(F(1,3),False)*2


def log(x):
    x=q(x)
    assert x.l>0
    def at(n):
        k=n.bit_length()-1
        return odd(F(n-2**k,n+2**k),False)*2+LN2*(k-P)
    return I(at(x.l).l,at(x.h).h)


LOGPI=log(PI)


@lru_cache(None)
def logn(n):
    return log(n)


def cis(x):
    # Reduce by a chosen integer multiple of pi/2. Check the reduced range.
    k=(4*x.mid()+PI.mid())//(2*PI.mid())
    u=x-PI*k/2
    assert u.mag()<S and factorial(43)>S
    y=-u.square()
    a=b=q(1)
    for j in range(21,0,-1):
        a=1+a*y/((2*j)*(2*j-1))
        b=1+b*y/((2*j)*(2*j+1))
    a,b=a.widen(1),(b*u).widen(1)
    return (C(a,b),C(-b,a),C(-a,-b),C(b,-a))[k%4]


def root(n):
    a=isqrt(n*S*S)
    return I(a,a+1)


def bernoulli(n):
    b=[]
    from math import comb
    for k in range(n+1):
        b.append(F(1) if k==0 else -sum(comb(k+1,j)*b[j] for j in range(k))/(k+1))
    return b


B=bernoulli(44)
assert B[2]==F(1,6) and B[12]==F(-691,2730)


def theta(t):
    # DLMF 5.11.1, k=1..7, first omitted term with sec^16 <= 256.
    t=q(t)
    assert t.l>=10*S
    x,y=q(1)/4,t/2
    phase=PI/2-odd(x/y,True)
    base=(x-q(1)/2)*phase+y*(log(x.square()+y.square())-2*LOGPI)/2-y
    w=C(x,y).inv()
    v=w
    for k in range(1,8):
        base=base+v.i*q(B[2*k]/(2*k*(2*k-1)))
        v=v*w*w
    err=256*abs(B[16])/(16*15*F(y.l,S)**15)
    return base.widen(q(err).h)
