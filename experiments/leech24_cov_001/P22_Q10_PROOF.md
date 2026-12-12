# P22-Q10 · From endpoint sums to physical lifts

All arithmetic except signed dots and counts is binary. This is an answer-aware derivation for the pinned ordered geometry. The coordinating Codex session supplied the filtration and endpoint ideas to the Cloud run. The finite geometry checks below are part of the proof. No ambient rank or extracted kernel enters it. In particular the lower right block E here denotes BC adjacency, not the perturbation.

## Completeness on the entire function space

Use the Q7 transversal. B is an even negative-sign pattern on an octad with first bit zero and last given by parity. C at special slot l has physical negative bits s=g+e_l, where g belongs to the extended Golay code G and g_0=[l=0]. Put z=g+[l=0]1, so z runs over the same shortened space z_0=0 in every slot. Its dimension is 11. Physical bits 1 through 11 are affine coordinates with common linear parts (verified in start.py). The 759 octads form the weight-eight supports. The generator gives a self-dual code of minimum distance eight containing the all-ones word. Distinct octads intersect in at most four points, and 759 times choose(8,5) equals choose(24,5). Consequently the numbers through fixed sets of sizes 1 through 5 are 253,77,21,5,1. These identities also follow by counting extensions of a fixed subset to a five-set.

Filter BC functions by F_d = (B degree at most d, C degree at most d+1), from d=-1 through 10 with negative degrees zero and squarefree ANF throughout. F_10 is everything. Summation over m bits extracts the full degree-m coefficient.

* The same-octad block sums seven translations (six of the last seven signs toggle). It is identity on each graded piece, squares to identity by characteristic two, and fixes affine functions since each variable toggles six times. Between distinct octads at most four relative bits occur, so the total joint degree is at most four. Summing over six input bits lowers degree by at least two.
* On an octad the C signs have parity [l in O] by self-duality. Relative B/C signs therefore obey a fixed parity and are determined by seven affine forms jointly in both arguments. Any test on them has total degree at most seven. From C to B the degree bound after summation is d+1+7-11=d-3. From B to C the admissible relative patterns are all negative when l is outside, or all negative except one positive nonspecial entry when l is inside (weighted mismatch gives dot −16). For pattern r the contribution is [s_first=r_first] f(s+r), using the free B bits. This has degree at most d+1. Its degree d+1 part is common across slots since both pattern counts are odd and the linear parts agree.
* C to C uses translation convolutions in z. For identical slots the dot is 32 minus twice the difference weight with the special bit weighted nine. For distinct slots it is 16 minus twice the difference weight with the two special bits weighted −3. The difference here is of the underlying g words. Thus between slot zero and another the sole shift in z is zero (g difference all ones), and within zero there is none. For positive i on the diagonal the shifts are complements of octads through 0 avoiding i (176). For distinct positive i,j they are complements of octads through 0,i,j (21). This follows from the Golay weights 0,8,12,16,24, also forced by double evenness, distance and complementation. Hence the top action at every degree is K=I+J with J all ones and K²=I. In fact through degree two the action is exactly K pointwise. First and mixed second shift moments vanish. For diagonal shifts the counts away from fixed positions are 176−56 and 176−112+16. For off-diagonal shifts they are 21−5 and 21−10+1. Fixed positions are constant, with diagonal multiplicity even and off-diagonal fixed bits zero.

On the graded piece the block matrix is [I,0; H,K] with H repeated across slots. JH=0, so its square is identity, including at the ends where some spaces vanish. Thus E²+I lowers filtration. Globally E^32=I since 16 descents suffice. On F_2 four descents suffice, so E^8=I there. Each column of Dᵗ belongs to F_2 by the two endpoint sign test. Set T_ext=E^7 Dᵗ. Then E T_ext=Dᵗ and D T_ext=0 by sums of degrees at most four on six bits and five on eleven. Substituting y=T_ext x+y' on both sides of the symmetric form gives diag(A,E). In particular the full kernel is exactly (x,T_ext x) for x in ker A. No numerical E rank assumption is needed.

## Endpoint solution

For i<j let f_ij be the flip bit of this edge and b the actual second sign bit. Use 0 for positive. Let p_i^s sum incident entries with bit s. Opposite incidence counts the orthogonal sibling at j, which must be removed. The row equation is p_i^(1+f)+p_j^(1+b)+x_sibling=0. Exchanging siblings gives

    x_ij,b = p_i^(1+f_ij) + p_j^b = r_i + f_ij t_i + r_j + (1+b) t_j,
    r_i = p_i^1,    t_i = p_i^0 + p_i^1.

**P23 correction.** The frozen Q10 text printed b t_j in the last term. Since p_j^0 = r_j + t_j and p_j^1 = r_j, the coefficient is 1+b. This agrees with the archived start.py index 2*j+b. For a B sign match the edge has b=1+s_j, giving the s_j t_j term below. The archived ZIP retains the original text for provenance. See the [Lean sibling equation](../../lean/GossetOrthoplex/P23/Endpoint.lean).

The pair sum is t_j. Summing at each vertex gives (1+i)t_i = sum_{j>i} t_j, equivalent by backward substitution to t_2k=t_(2k+1). The negative incidence equation is

    (1+i)r_i = sum_{j<i} r_j + h_i,    h_i = sum_{flipped neighbors j} t_j.

Even i followed by odd i+1 forces h_i=h_(i+1). Conversely when this holds set r=v+h. Then v_0=0, v_1=v_2, v_3=v_4, ..., v_21=v_22 and v_23 is free, by the same prefix recurrence. Both incidence equations now hold, making the parametrization injective as p is recovered by incidence. For center c omit o=1 if c=0 and o=0 otherwise. The star has h_o=0, h_c=t_c+t_o and h_leaf=t_c. Centers 0 and 1 impose nothing further. Center 2 forces t_2=t_0=0 from pairs 01 and 23. This proves dimensions 24,24,24,22. Our physical parameter order is twelve t pairs followed by twelve v groups (including singleton 23). Missing parameters are padded by zero.

## Retained octads and the intrinsic missing direction

A crossing pair changes adjacency exactly at absolute dot 16. All A rows meet such a crossing edge, B survives iff its octad avoids c, and C survives iff its special slot is o. For B this follows by choosing the leaf sign, for C by whether a star endpoint has magnitude three. For A a star edge meets the excluded edge and every nonstar edge meets a star edge in one vertex.

On octad O the B source Dᵗx is

    sum_{i<j in O} (s_i+f_ij)(r_i+f_ij t_i+r_j+s_j t_j).

For original and flipped words with the same allowed parameters their difference on all B is affine (quadratics cancel). E inversion leaves this B difference unchanged, by the affine diagonal action and the zero C-to-B block in F_2. On retained octads it is zero. Indeed h is constant on leaves, and if the omitted endpoint occurs it is first with fixed positive sign. This proves equality of B restrictions for the common parameters.

For a word zero on retained B, the B source quadratic must vanish there. In sorted positions 1..8 the last bit contributes only linearly since it multiplies its own parity sum. Among positions 2..7 each pair has coefficient t at the later index. Positions 3..7 cover exactly coordinates 3..22 for each center. Even positions in zero-based indexing 2,4,6 alone cover this set (exhaustive octad check in formula.py). Pairing kills all t except possibly t_0=t_1. The original source for this remaining t alone is zero because only edge 01 contributes and its first sign cannot match. For a flip with this parameter only, the change is confined to edges from o to leaves, with B source zero since either o is first or both early coordinates are present and six leaves cancel.

Thus on retained octads only the affine v part remains. Its coefficient at zero-based position a=1..6 is the sum over later b of v_(O[a])+v_(O[b]). Descending from coordinate 22 to 3, choose a=2,4 or 6. There are oddly many later entries, already equal to v_23. This forces v_3 through v_23 equal. Conversely the vector J* with v_i=1 for all i>0 has original source zero (only edges through 0). The vector H* with v_1=v_2=1 alone has original B source [012 contained in O](s_1+s_2), by counting later endpoints outside the pair. Both therefore vanish on retained B. These two vectors and the allowed first t pair exhaust its annihilator.

The original B rank is 21. The flipped B rank is 21 at centers 0,1 and 20 at 2. At 2 projection to the flipped B signatures deletes exactly the t_2 functional on this span (t_0 already vanishes). Consequently the original image of flipped B relations is exactly the line generated by q(x)=t_2(x)=t_3(x), the sum of the two signed incidence sums at vertex 2. This defines q without a basis or a collision search. It is nonzero by the B rank difference. The reverse B image is zero. The stored relation gives a concrete representative.

## Slot calculation and the star law

Here is an explicit calculation of the C restrictions. It uses only degree at most two on C for the differences below and for H*, J* and the first t pair. For these inputs the B solution is the affine B source itself. Add its B-to-C transfer to the direct C source and apply K, i.e. sum all slots except the output slot at fixed z. Indeed there is no feedback to B, and K is its own inverse in these degrees.

For clarity, on any O through 0 the B-to-C transfer at slot zero vanishes (the required positive relative entry cannot be special). At positive slot l outside O it vanishes as well. At positive l in O the unique admissible positive relative entry is at 0. Thus for j>0 in O the substituted B bit is z_j+1+[l=j].

For original H* the direct C source is zero at slot 0, z_l+1 at l=1,2 and z_1+z_2 at each of the 21 later slots. This follows from the edges joining {1,2} to later vertices, since edges starting at 0 contribute nothing. Summing all positive slots gives zero. Its B source on each octad through 012 transfers in the seven positive occupied slots to z_1+z_2+[l=1 or 2]. There are 21 such octads. The output at 0 is therefore z_1+z_2. To get output at 1 instead, remove the slot-1 direct and transfer contributions and include the zero slot, giving z_1. Original J* and the first t pair have zero direct and transferred source.

Now take flipped minus original at matched parameters. For the first t pair alone at centers 0,1 the only changed contributing edges are o to leaves, as above. The direct C contributions at the leaves are s_o=z_o and sum to zero, with 22 contributions also cancelling at o. Hence this parameter is invisible on R. For the remaining parameters h=0 and t_c=0. The star changes the first sign match to its complement. For each leaf j the difference in B source is

    [c,j in O] (a_j + t_j s_j),    a_j=v_c+v_j.

On C it is the same expression without octad incidence, supported at slots c and j. For j<c the sign term is zero since both t values there vanish. These formulas follow by summing over the two choices of actual second sign, exactly one of which matches when the first sign matches.

**Centers 1 and 2.** In the direct C sum over positive slots the constants cancel per edge and the remaining sum is sum_j t_j=0 by pairing. For each octad through 0,c,j the transfer summed over positive slots gives a_j+t_j z_j by the seven substitutions above. There are 21 such octads. For octads through c,j avoiding 0, write m for the least occupied coordinate. Among the eight inside slots, the ordered choices of special and positive relative position cancel in swapped pairs since the B pattern is z+1+e_l+e_k on O in either order. The 15 positive outside slots give z_m(a_j+t_j(z_j+1)). The multiplicity at each m is even. At c=1 all 56 have m=1. At c=2 when j=1 all 56 have m=1, otherwise 16 have m=1 and 40 have m=2 by the design counts. Thus the entire retained difference is

    Δ = v_c + v_23 + sum_{j>=2} t_j z_j.

Here v_1=v_2 and each nonsingleton v group cancels in the full sum. In particular H* adds one and J* adds zero. This forces the shared flipped trace 1+s_1+s_2, against original s_1+s_2, without fitting a parity.

**Center 0.** The direct sum now excludes slot 1 and includes slot 0. At 0 the physical leaf sign is z_j+1, identical to its value at j, so both edge contributions cancel. All relevant octads contain 0. Of those through 0,j the 56 avoiding 1 have identical seven-term sums per edge and cancel. The 21 containing 1 leave six substitutions after dropping slot 1, contributing t_j each. Again sum_j t_j=0. Hence Δ=0 on the entire retained domain for every matched parameter. The two restrictions coincide, including the exceptional common trace z_1=1+s_1. The change of omitted coordinate explains the exception.

Evaluation at a C row lies in the span of retained B evaluations exactly when it vanishes on their common annihilator (finite double annihilator). The traces just proved are nonzero, so their zero sets decide every classification. Minimum affine representations are also checked exhaustively. On the 23 nonfixed coordinates the difference space is shortened Golay, with dual distance at least seven by puncturing. Thus a support of size at most two cannot tie a distinct equally short support. Physical bit 0 is always zero.

## Directional maps, quotient and explicit physical lifts

Use c=1 or 2 and denote original and flipped restrictions by X,Y. The label is zero on B and L(g)=g+g_0 e_0 on retained C, where g_0=1 and z_j=g_j+1 for positive j. L is injective on G. The following twelve tests on G form coordinates:

    b(g) = (g_0, g_1+g_2, g_4+g_5, g_6+g_7, ..., g_22+g_23).

This last small code fact is a finite certificate: formula.py checks bijectivity on the generated code and decoder.json gives the twelve inverse images under L, verifying their XOR on all 4096 words. The tests use precisely the constant and H* traces and all t pairs available at both centers after discarding the invisible first pair. No lane solve selects them.

Write d_i for the 24-bit decoded images of the unit test vectors. For an explicit simultaneous 24-column lift give original H* coefficient d_0+d_1 and flipped H* coefficient d_0. On **both** sides give t_(2i)=t_(2i+1) coefficient d_i for i=2..11. Set every other parameter zero and extend by the endpoint and E formulas. The B restrictions cancel. The C sum is d_0 + d_1(s_1+s_2) plus the ten decoded paired differences by the star law, exactly L(g). This gives all physical columns including the zero column. Independently, analyze.py also solves the combined retained equations in endpoint coordinates.

The joint B rank is 21 by projection. Among joint linear combinations vanishing on B the C functions span exactly the 12 label functions. For the upper bound, match the common parameters first. At c=2 a residual original t_2 cannot occur in a B cancellation because q detects it. Subtract matched pairs, leaving separate B annihilators. Their traces and the matched differences are all linear in g by the star law. The lower bound follows from the lifts and the fact the affine slice g_0=1 spans G. Thus joint rank is 33. Individual ranks are B ranks plus one, namely X=22, Y=22 or 21. At zero both are 22 and joint rank is 22 by equality.

For a relation w annihilating Y, send its X syndrome to the XOR of its labels. This is well-defined because the lifts kill every joint relation. The same applies in reverse. Forward syndrome dimension is joint rank minus Y rank, 11 or 12. Reverse dimension is 11. A choice of C terms can be completed by B terms to annihilate Y exactly when the XOR of the flipped traces vanishes, by the one-dimensional restriction and double annihilator. The C labels span L(G) and B labels vanish. Consequently forward image is L(G intersect ker(g_0+g_1+g_2)), reverse image L(G intersect ker(g_1+g_2)). The two checks are independent by the test coordinates. Each dimension is 11, intersection 10 and sum 12. Only center-2 forward has a kernel, of dimension one. It contains the intrinsic B direction q, hence is exactly that line. Thus D12 modulo that line is isomorphic to the forward image. This also proves B factorization modulo q. At zero both obstruction spaces vanish. Labels do not factor there since adjoining labels raises joint rank to 33. No center-zero label lift is asserted.
