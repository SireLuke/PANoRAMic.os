"""No post-inheritance acquisition. Two communities retain unresolved evidence."""
import json
from repair import root,judge,inspect


def build(keys,incumbent,source):
    # Setup only. Source readings predate the inheritance.
    raw=[(1<<i,p,(incumbent if i==0 else source)%p) for i,p in enumerate(keys)]
    return [(raw[0],raw[1]),(raw[0],raw[2])]


def inherit(options,incumbent,archives,keep):
    # A tied committee leaves the incumbent in place and records its tie.
    for archive in archives:
        assert judge(options,archive)==options
    state=[(incumbent,log if keep else ()) for log in archives]
    for _ in range(32):
        state=[(claim,tuple((f,p,w) for f,p,w in log)) for claim,log in state]
    return state


def reconcile(options,state):
    return judge(options,[row for claim,log in state for row in log])


def main():
    trials=0
    for obj in json.loads((root/'disputes.json').read_text()):
        keys=obj['tags'][13:16]
        opts=set(inspect(list(zip(obj['tags'][:15],obj['dispute'],strict=True))))
        for old in sorted(opts):
            true,=opts-{old}
            archives=build(keys,old,true)
            keep=inherit(opts,old,archives,True)
            assert all(claim==old for claim,log in keep)
            assert reconcile(opts,keep)=={true}
            assert reconcile(opts,inherit(opts,old,archives,False))==opts
            # Swap the two B-origin labels for a single common domain.
            collapsed=[(x,[(min(f,2),p,r) for f,p,r in log]) for x,log in keep]
            assert reconcile(opts,collapsed)==opts
            trials+=1
    print(trials,'paired communities, 32 copying rounds, no new acquisition')
    print('all endorsements wrong, local ties retained, all joint repairs correct')
    print('stripped logs or collapsed provenance leave both options feasible')


if __name__=='__main__':
    main()
