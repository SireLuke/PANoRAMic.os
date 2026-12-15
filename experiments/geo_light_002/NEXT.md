# GEO-LIGHT-003 — proposed shared-residue theta gate

For any lattice Lambda and beta>0, |rho|<1, define Z=sum_(x,y in Lambda) exp[-beta(||x||²+||y||²-2rho<x,y>)]. Set a=x+y, b=x-y. Inverse x=(a+b)/2, y=(a-b)/2; integrality is equivalent to a=b mod 2Lambda. Therefore

Z(beta,rho)=sum_(r in Lambda/2Lambda) Theta_r(beta(1-rho)/2) Theta_r(beta(1+rho)/2),

where Theta_r(t)=sum_(a in r+2Lambda) exp(-t||a||²). This is a bijective change of variables, not a fitted energy law. There are 2^24 residues for Leech; independent factorization without the common residue is invalid. At rho=0 the original sum is Theta_Lambda(beta)^2; reversal y -> -y swaps the transformed sectors and changes rho -> -rho.

Proposed first computational gate: construct exact integral lattice basis and mod-2 labels; verify antipodal minimal pairs give one residue each, q(r)=0; count low-norm coset coefficients and check direct ordered pair counts against sum/difference coefficients, keeping truncations consistent. Include zero vector, rho=0, negative rho, and nonmatching-residue controls. Compare degree-two Siegel theta coefficients with explicit convention and error bounds before numerical full partition claims.

FOLD-SHELL-001: define observation map before claiming a minimal decision threshold; degree 12 separates exact angular moments only, not arbitrary observations. VERA-DISCERN-002: freeze matched discrete/sphere and misleading controls, test raw evidence without supplying class labels or derived answer statistics, compare exact rule and simple baselines. Neither is run or certified in this filing.
