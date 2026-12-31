"""Apply the original 1e-6 excision-shift criterion on the entire common grid."""
from verify import evolve, build, TemporaryDirectory, np, R
with TemporaryDirectory() as td:
    e=build(td)
    previous=None
    for n in (500,1000,2000,4000):
        diff=abs(evolve(e,n)-evolve(e,n,lower=.30))
        peaks=diff.max(axis=(0,1,2))
        if previous is not None:
            assert np.all(peaks<previous)
        previous=peaks
        print(n,peaks,'full threshold',bool(max(peaks)<1e-6),
              'r>=0.5 %.3g'%diff[:,R>=.5].max(),flush=True)
    assert max(peaks)<1e-6
