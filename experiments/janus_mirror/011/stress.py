"""Additional experiments for the 24 station model. All IDs start at zero."""
from survey import C, design, pilot, np

def take(degree, shift=0):
    phi = np.deg2rad(60*(np.arange(24)[:,None]%2) + 120*np.arange(3) + shift)
    tangent = (np.cos(phi)[:,:,None]*pilot['east'][:,None]
               + np.sin(phi)[:,:,None]*pilot['north'][:,None])
    rays = np.cos(np.pi/12)*pilot['centers'][:,None] + np.sin(np.pi/12)*tangent
    H = pilot['design'](rays,degree).reshape(24,3,-1)
    if shift==0:
        assert np.allclose(H,design(degree))
    return (C@H[:,:,1:]).reshape(48,-1)

def info(A):
    s = np.linalg.svd(A,compute_uv=False)
    rank = int((s>1e-9).sum())
    return rank, ('unresolved' if rank<A.shape[1] else f'{s[0]/s[-1]:.3f}')

def main():
    assert np.allclose(C@C.T,np.eye(2)) and np.allclose(C@np.ones(3),0)
    print('Degree, target, (rank, condition) for one exposure, +30, +60')
    for l in range(4,9):
        A = take(l)
        data = [info(A)]+[info(np.vstack([A,take(l,d)])) for d in (30,60)]
        print(l, A.shape[1], *data)
        assert [k for k,_ in data]=={4:[24]*3,5:[35]*3,6:[48]*3,
                                    7:[48,63,63],8:[48,80,78]}[l]

    # Degree six can reproduce all observations of a pure degree-seven mode.
    H, R = take(7), take(7,60)
    A, B = H[:,:48], H[:,48:]
    D, E = R[:,:48], R[:,48:]
    fake = np.linalg.solve(A,B)
    audit = E-D@fake
    print('Degree-seven order-zero mode fit as degree six')
    print('False coefficient norm %.6f, training residual %.3g, second residual %.6f' %
          (np.linalg.norm(fake[:,7]),np.linalg.norm(B[:,7]-A@fake[:,7]),
           np.linalg.norm(audit[:,7])))
    assert np.linalg.norm(B-A@fake)<1e-10
    assert np.linalg.matrix_rank(audit,tol=1e-9)==15

    # Pick stations using geometry alone. Score the full, unwhitened system.
    # Grow a set by maximizing its smallest nonzero singular value at target rank.
    chosen = []
    for count in range(1,9):
        def score(j):
            X = np.vstack([H,R.reshape(24,2,63)[chosen+[j]].reshape(-1,63)])
            return round(np.linalg.svd(X,compute_uv=False)[-1],9)
        chosen.append(max((j for j in range(24) if j not in chosen),key=score))
    X = np.vstack([H,R.reshape(24,2,63)[chosen].reshape(-1,63)])
    print('Eight rechecked stations', chosen, info(X))
    assert info(X)[0]==63
    assert 48+2*7<63
    def stack(ids):
        return np.vstack([H,R.reshape(24,2,63)[ids].reshape(-1,63)])
    def least(ids):
        return round(np.linalg.svd(stack(ids),compute_uv=False)[-1],9)
    # Local swaps improve the least singular value. No optimality claim.
    while True:
        candidates = [sorted((set(chosen)-{i}) | {j}) for i in chosen
                      for j in range(24) if j not in chosen]
        better = max(candidates,key=least)
        if least(better)<=least(chosen):
            break
        chosen = better
    X = stack(chosen)
    print('Swapped eight',chosen,info(X))
    for count in (8,12,16,24):
        while len(chosen)<count:
            chosen.append(max((j for j in range(24) if j not in chosen),
                              key=lambda j: least(chosen+[j])))
        Z = stack(chosen)
        u,s,v = np.linalg.svd(Z,full_matrices=False)
        error = np.linalg.lstsq(Z,u[:,-1]*.001,rcond=None)[0]
        assert abs(np.linalg.norm(error)-.001/s[-1])<1e-12
        print('Rechecked %d, condition %.3f, worst gain %.6f' %
              (count,s[0]/s[-1],1/s[-1]))
    # Differential gain converts even a constant into a spurious shape.
    M = design(4)
    F = (C@M[:,:,1:]).reshape(48,24)
    base = np.ones((24,3))*100
    pattern = M[:,:,1]/np.max(abs(M[:,:,1]))
    measured = (1+0.01*pattern)*base
    contrasts = (measured@C.T).ravel()
    bias = np.linalg.lstsq(F,contrasts,rcond=None)[0]
    print('False shape RMS %.6f, residual %.3g' %
          (np.linalg.norm(bias),np.linalg.norm(F@bias-contrasts)))
    assert np.linalg.norm(F@bias-contrasts)<1e-10 and np.linalg.norm(bias)>.5
    assert np.linalg.norm((measured/(1+.01*pattern))@C.T)<1e-10

    # Recover from independent additive offsets per station per exposure.
    rng = np.random.default_rng(11)
    truth = rng.standard_normal(63)
    y = X@truth
    drift = np.repeat(rng.standard_normal(32),3).reshape(32,3)
    raw = y.reshape(32,2)@C+drift
    recovered = np.linalg.lstsq(X,(raw@C.T).ravel(),rcond=None)[0]
    assert np.linalg.norm(recovered-truth)<1e-10

if __name__=='__main__':
    main()
