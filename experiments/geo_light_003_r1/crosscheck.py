"""Independent arithmetic counts and exact integer coordinate regression controls."""
import json,re
from math import comb
from pathlib import Path
from sympy import Matrix
p=Path(__file__).parent
A=Matrix([list(map(int,re.findall(r'-?\d+',s))) for s in (p/'basis.h').read_text().splitlines()[1:-1]])
H=8*A.inv(); G=H.T*H/8
assert all(x.q==1 for x in H) and abs(H.det())==8**12
assert G.det()==1 and all(x.q==1 for x in G) and all(G[i,i]%2==0 for i in range(24))
words=set();g=sum(1<<i for i in (0,1,5,6,7,9,11))
for m in range(4096):
 w=0
 for j in range(12):
  if m>>j&1:w^=g<<j
 words.add(w|((w.bit_count()%2)<<23))
assert len(words)==4096

def member(x):
 if all(t%2==0 for t in x):return sum(x)%8==0 and sum(1<<i for i,t in enumerate(x) if t%4==2) in words
 if all(t%2 for t in x):return sum(x)%8==4 and sum(1<<i for i,t in enumerate(x) if t%4==3) in words
 return False

def exact(x):return all(t%8==0 for t in A*Matrix(x))
assert all(member(list(H[:,j])) for j in range(24))
# Explicit regression: mixed signs and five simultaneous positive shifts
# when a Golay sign flip reverses the -3 entries. Literal constant shifts
# on the sign-flipped baseline are NOT the same actual vectors.
reg=[]
for k3,k5 in [(1,0),(3,0),(5,0),(0,1),(2,1),(2,0),(0,0)]:
 for w in [0,(1<<24)-1,g|((g.bit_count()%2)<<23)]:
  x=[(-3 if i<k3 else 5 if i<k3+k5 else 1)*(-1 if w>>i&1 else 1) for i in range(24)]
  raw=[(-1 if w>>i&1 else 1)+(-4 if i<k3 else 4 if i<k3+k5 else 0) for i in range(24)]
  norm=sum(t*t for t in x);ok=member(x)
  assert norm==24+8*k3+24*k5 and ok==exact(x)==bool((k3+k5)%2)
  reg.append({'k3':k3,'k5':k5,'codeword':w,'actual_scaled_norm':norm,'literal_unflipped_shift_scaled_norm':sum(t*t for t in raw),'member':ok,'vector':x})
# Magnitude-pattern counts times Golay sign orbit sizes, or half of all
# possible signs for even patterns containing a coordinate = 2 mod 4.
odd=[24*4096,(comb(24,3)+24)*4096,(comb(24,5)+24*comb(23,2))*4096]
even=[comb(24,2)*4+759*128,759*16*256+2576*2048,48+comb(24,4)*16+759*comb(16,2)*512+759*8*128+2576*12*4096+759*32768]
r=json.loads((p/'results.json').read_text()); assert r['odd_counts']==odd and r['even_counts']==even
assert [a+b for a,b in zip(even,odd)]==r['shell_counts']
assert r['candidate_checks']-r['membership_rejections']==sum(r['shell_counts'])
assert r['odd_categories_k5_0_k3_0_to_5']==[0,24*4096,0,comb(24,3)*4096,0,comb(24,5)*4096]
assert r['odd_categories_k5_1_k3_0_to_5']==[24*4096,0,24*comb(23,2)*4096,0,0,0]
print(json.dumps({'basis_even_unimodular':True,'basis_columns_coordinate_membership':24,'analytic_even_counts':even,'analytic_odd_counts':odd,'explicit_signed_vector_regressions':reg},indent=2,sort_keys=True))
