"""Bounded timing ambiguity for a single exterior flash with known geometry."""
from paths import trace,np

times=trace(256)[:,:,1]  # dimensionless coordinate travel times
# Nominal clock readings a+t_i*s with a=0, s=1. All readings have +/-0.01 error.
# Eliminating a leaves |s-1| <= 2*eps/(max t - min t).
eps=.01
assert times.shape==(72,4) and np.all(np.diff(times,axis=1)>16)
for n in range(1,5):
    spans=np.ptp(times[:,:n],axis=1)
    if n==1:
        assert not spans.any()
        print('Single path: scale unbounded when epoch is free')
        continue
    bound=2*eps/spans
    # Construct actual endpoint solutions. Test that a larger deviation fails.
    for sign in (-1,1):
        part=times[:,:n]
        offset=sign*bound[:,None]*part
        assert np.all(abs(offset-(offset.max(axis=1,keepdims=True)+
                                  offset.min(axis=1,keepdims=True))/2)<=eps+1e-14)
        assert np.all(np.ptp(1.001*offset,axis=1)>2*eps)
    print(n,'paths: scale half-width range %.7g to %.7g'%(bound.min(),bound.max()))
assert np.all(np.ptp(np.repeat(times[:,:1],100,axis=1),axis=1)==0)
print('100 copies of the first arrival: no additional constraint')
