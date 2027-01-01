"""Fresh windows after observing the tie sensitivity in the first four."""
from mpmath import mp
from scale import adaptive,grid,changes

class Sampler:
    def __init__(self,start):
        self.start=start
        self.cache={}
    def __getitem__(self,i):
        if i not in self.cache:
            with mp.workdps(28):
                z=mp.siegelz(self.start+mp.mpf(60)*i/384)
                assert abs(z)>mp.mpf('1e-12')
                self.cache[i]=z
        return self.cache[i]

def run():
    for start in (10060,10120,10180,10240):
        with mp.workdps(28):
            v=Sampler(start)
            ref=mp.nzeros(start+60)-mp.nzeros(start)
            a=adaptive(v,96,False)
            ca=changes(v,a)
            assert len(v.cache)==97
            cu=changes(v,grid(96))
            assert all(x<=ref and (ref-x)%2==0 for x in (ca,cu))
            print(start,'reference',ref,'uniform',cu,'adaptive',ca,'shared',194-len(v.cache),flush=True)

if __name__=='__main__':
    run()
