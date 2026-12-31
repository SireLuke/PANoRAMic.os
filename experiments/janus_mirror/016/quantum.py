"""016. Two temporally separated qubits, one logical qubit, ideal joint decoding."""
import numpy as np
from itertools import product

I=np.eye(2)
Z=np.diag([1.,-1.])
V=np.eye(4)[:,[1,2]]  # 0 -> 01, 1 -> 10
bell=np.array([1.,0,0,1])/np.sqrt(2)
B=np.outer(bell,bell)
W=np.kron(I,V)
start=W@B@W.T

def noisy(rho,c):
    out=np.zeros_like(rho)
    for a,b in product((0,1),repeat=2):
        p=(1+c if a==b else 1-c)/4
        K=np.kron(I,np.kron([I,Z][a],[I,Z][b]))
        out+=p*K@rho@K.T
    return out

def negativity(state):
    pt=state.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    return max(0.,-np.minimum(0,np.linalg.eigvalsh(pt)).sum())

def main():
    assert np.allclose(V.T@V,I)
    total=0
    print('phase memory / Bell fidelity if both arrive / negativity / flagged negativity at pair delivery 1/2')
    for k in range(101):
        c=k/100
        # Single-use Choi states of the physical wires are fully dephased.
        for wire in (0,1):
            marginal=sum(((1+c if a==b else 1-c)/4)*np.kron(I,[I,Z][(a,b)[wire]])@B@
                         np.kron(I,[I,Z][(a,b)[wire]]) for a,b in product((0,1),repeat=2))
            assert np.allclose(marginal,np.diag([.5,0,0,.5]))
        rho=noisy(start,c)
        J=W.T@rho@W
        assert np.isclose(np.trace(J),1) and np.linalg.eigvalsh(J).min()>-1e-12
        assert np.allclose(J.reshape(2,2,2,2).trace(axis1=1,axis2=3),I/2)
        f=bell@J@bell
        assert np.isclose(f,(1+c)/2) and np.isclose(negativity(J),c/2)
        for i in (1,2):
            partial=rho.reshape((2,)*6).trace(axis1=i,axis2=i+3).reshape(4,4)
            assert np.isclose(negativity(partial),0)
        if k%25==0: print(c,'%.4f %.4f %.4f'%(f,negativity(J),negativity(J)/2))
        for j in range(25):
            # On failure receiver discards partial arrivals and flags an erasure.
            s=j/24
            flag=np.diag([1.,0])
            block=s*np.kron(J,flag)+(1-s)*np.kron(np.kron(I/2,I/2),I-flag)
            pt=block.reshape(2,4,2,4).transpose(2,1,0,3).reshape(8,8)
            assert np.isclose(np.trace(block),1)
            assert np.isclose(-np.minimum(0,np.linalg.eigvalsh(pt)).sum(),s*c/2)
            total+=1
    print(total,'flagged reference-state tests')
    # Shared release delay. Both are stored after the sender stops at tick 2.
    # Each tick of storage preserves fraction 0.8 of the logical off-diagonal.
    print('deadline / release probability / flagged negativity, perfect or fading memory / no link')
    for H in (1,2,7,8,20):
        terms=[(t,p) for t,p in ((2,.25),(8,.75)) if t<=H]
        s=sum(p for _,p in terms)
        fade=sum(p*.8**(t-2) for t,p in terms)
        assert 0<=fade<=s<=1
        print(H,s,'%.6f %.6f'%(s/2,fade/2),0)

if __name__=='__main__':
    main()
