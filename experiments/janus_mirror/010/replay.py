"""JANUS 010. Run with Python 3 and NumPy, assertions enabled."""
import numpy as np
from itertools import product
from math import pi, sin

# Evaluate the stream projection directly on a uniform periodic grid.
x,y = np.meshgrid(2*pi*np.arange(40)/40,2*pi*np.arange(40)/40)
def field(n,s,x,y):
    return (np.sqrt(2)*np.sin(n*y)+s*(np.cos(n*x)+np.cos(n*y)))/n

def fold(n,s,a):
    def evaluate(x,y):
        u,v = (y,x) if a is None else (x,2*a-y)
        return (field(n,s,x,y)-field(n,s,u,v))/2
    # spectral derivatives of the projected stream
    z = np.fft.fft2(evaluate(x,y))
    k = np.fft.fftfreq(40)*40
    return np.stack([np.fft.ifft2(1j*j*z).real for j in (k[:,None],k)])

def norm(z):
    return np.sqrt(np.sum(z*z)/x.size)

templates = [fold(n,1,0) for n in range(1,9)]
for n,s in product(range(1,9),(-1,1)):
    first = fold(n,s,0)
    assert norm(first-templates[n-1])<1e-12
    assert norm(fold(n,s,None)-fold(n,-s,None))<1e-12
    assert min(norm(first-t) for j,t in enumerate(templates,1) if j!=n)>1.41
    inferred = np.argmin([norm(first-t) for t in templates])+1
    for a in (pi/9,pi/(2*inferred)):
        half = norm(fold(n,s,a)-fold(n,-s,a))/2
        assert abs(half-abs(sin(n*a))/np.sqrt(2))<1e-12
print('16 flows checked. Worst half distances (fixed, adaptive)')
for N in (2,4,8):
    print(N,round(sin(pi/(N+1))/np.sqrt(2),8),round(1/np.sqrt(2),8))

def design(theta):
    return np.stack([np.ones_like(theta),np.cos(theta),np.sin(theta)],axis=1)

theta = 2*pi*np.arange(3)/3
H = design(theta)
assert [np.linalg.matrix_rank(design(theta[:i])) for i in (1,2,3)]==[1,2,3]
assert np.linalg.matrix_rank(design(np.zeros(3)))==1
tests = 0
for dc,v,phi in product((1,2),(0,.3,.8,1),2*pi*np.arange(24)/24):
    truth = dc*np.array([1,v*np.cos(phi),v*np.sin(phi)])
    I = dc*(1+v*np.cos(theta-phi))
    fit = np.array([I.mean(),2*I@np.cos(theta)/3,2*I@np.sin(theta)/3])
    assert np.max(abs(fit-truth))<1e-12
    tests+=1
print('Triplet recovery',tests,'/ 192. Repeated patch rank 1.')
for order in (1,2):
    I = 1+.6*np.cos(order*theta)
    assert np.allclose(I,[1.6,.7,.7])
    print('Harmonic',order,'at pi:',round(1+.6*np.cos(order*pi),2))
grid = np.linspace(0,2*pi,721)
gap = .6*abs(np.cos(grid)-np.cos(2*grid))
assert np.argmax(gap)==360 and np.isclose(max(gap),1.2)
# Check the bounded-error residual for the fourth reading at pi.
weights = np.array([-1,2,2])/3
assert np.allclose(weights@H,design(np.array([pi]))[0])
noise = np.array(list(product((-1,1),repeat=4)))
assert np.isclose(max(abs(noise[:,3]-noise[:,:3]@weights)),8/3)
print('Fourth-view residual noise factor 8/3. All 16 vertices checked.')
