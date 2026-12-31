"""Post-census cubic constructions and a changed-radius check."""
from geometry import paired,pilot, np, permutations, product
from survey import C

def extra():
    # Four fixed lateral coordinates. Two crossed vertical planes.
    for axis in (0,1):
        for bit in (0,1):
            ids = tuple(i for i in range(24) if i%3!=axis and (i//3>>(2-axis))&1==bit)
            yield ids,axis
    for parity in (0,1):
        ids = tuple(i for i in range(24) if i%3!=2 and
                    (((i//3>>2)^(i//3>>1)^(i%3))&1)==parity)
        yield ids,2

def check_cube():
    for radius in (10,15,20):
        rays=pilot['frame'](radius,60)
        centers=pilot['centers']
        for ids,axis in extra():
            P=centers[list(ids)]
            V=rays[list(ids)]
            if axis<2:
                # Triple-angle polynomial along one coordinate.
                c=P[0,axis]
                assert np.allclose(P[:,axis],c)
                r=np.deg2rad(radius)
                u=(V[:,:,axis]-np.cos(r)*c)/(np.sin(r)*np.sqrt(1-c*c))
                y=4*u**3-3*u
            else:
                # In local horizontal coordinates each center lies on u=0 or v=0.
                e=P[0,:2]/np.linalg.norm(P[0,:2])
                f=np.array([-e[1],e[0]])
                assert np.allclose((P[:,:2]@e)*(P[:,:2]@f),0)
                z=V[:,:,2]
                M=np.stack([z,z**3,(V[:,:,:2]@e)*(V[:,:,:2]@f)],axis=-1)
                _,_,vh=np.linalg.svd(C@M[0],full_matrices=True)
                y=M@vh[-1]
            assert abs(y@C.T).max()<1e-11
            H=pilot['design'](V,3).reshape(8,3,16)[:,:,1:]
            assert np.linalg.matrix_rank((C@H).reshape(16,15),tol=1e-9)==14
        print('Six additional cubic witnesses checked at radius',radius)
    assert len({ids for ids,_ in extra()}-paired(4))==6

if __name__=='__main__':
    check_cube()
