# Proof audit checklist

## Two-site, 0≤p≤1

- [x] Expand Dₚ⊗Dₚ on a pure state into uP+cA+β²I, with all coefficients nonnegative.
- [x] In the Schmidt basis, write A as the d×d grid of entries λᵢ+λⱼ.
- [x] For any k selected entries, row/column incidence at coordinate r is at most k+1; therefore Kₖ(A)≤k+1.
- [x] Ky Fan subadditivity gives the exact product-reference bound through k=2d−1.
- [x] For higher sums, the β²I floor gives the required lower bound on the smallest (d²−k) output eigenvalues. This tail step is necessary; trace one alone would be insufficient.
- [x] Mixed inputs follow by convexity of every Kₖ.

## Two-site, 1<p≤pmax

- [x] t=d(p−1)/p satisfies 0<t≤1/d.
- [x] Cauchy–Schwarz on range(A) yields H=A−tP≥A/2≥0, including rank-deficient Schmidt vectors.
- [x] The identity I−A+P=(R⊗R)(P) is checked in Schmidt coordinates.
- [x] Off-diagonal eigenvalues are nonnegative; the only possible negative diagonal coefficient is handled with a one-dimensional Schur complement.
- [x] Superadditivity of x/(1−2x) is verified algebraically on sums below 1/2.
- [x] H≤I+(1−t)P gives the first 2d−1 Ky Fan bounds; positivity plus trace gives the remaining ones.
- [x] Reversing the affine map I−tH reverses majorization because t>0; channel positivity supplies nonnegative output spectra.

## Graph states

- [x] Graph-basis orthogonality follows from finite character orthogonality; no field inverse is used.
- [x] Weyl action yields y=z−Γx modulo d up to a global phase.
- [x] Condition on X and handle zero-probability X values by omitting them.
- [x] The aligned rearrangement lemma follows from Ky Fan subadditivity and coordinatewise monotonicity of sorted vectors.
- [x] Each coordinate fiber is a nonnegative weighted sum of local permutations; weights may depend on the other coordinates but remain nonnegative.
- [x] Direct-sum majorization preserves the replacement, and the expression remains a sum of product terms after each coordinate step.
- [x] Independence of the Xᵢ gives the final tensor product; local averages are checked at p=0, p=1, p>1, and p=pmax.
- [x] Prime-dimensional stabilizer extension is limited to field-based equivalence; no unrestricted composite-d claim is made.
