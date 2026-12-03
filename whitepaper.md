# Exact Spectral Majorization of Depolarizing Channels
## Two-Site and Graph-State Input Classes

**James Paul Jackson**  
Version 1.0.0 · 3 December 2026  
Independent mathematical audit · Local review copy

![Graph-state Weyl errors are relabeled as graph-basis syndromes by Y = Z − ΓX.](media/graph-syndrome-banner.png)

### Abstract

This paper proves two exact, restricted instances of the output-majorization conjecture for the d-dimensional depolarizing channel

> Dₚ(X) = (1−p)X + (p/d)Tr(X)I, 0 ≤ p ≤ d²/(d²−1).

First, for two channel uses, every input state has output spectrum majorized by the output from a pure product input throughout the full completely-positive parameter range. The range 0≤p≤1 was already proved by Fujiwara and Hashizumé; this paper gives a self-contained proof of that range and derives the p>1 extension from a reduction-map inequality. Second, for any number of sites and any weighted graph state over Z_d with symmetric zero-diagonal adjacency Γ, independent local depolarizing noise produces a graph-basis spectrum majorized by the product of the one-site pure-output spectra. A coordinatewise rearrangement lemma gives the graph-state result and also allows distinct local noise parameters.

An integer-only exhaustive check covered 930 graph/channel cases and 35,094 leading-sum inequalities with no violations. Separate direct-matrix checks agreed with the exact syndrome counts; seeded two-site random tests and out-of-class probes found no counterexamples. These computations corroborate, but do not prove, the statements. The work does not resolve the output-majorization conjecture for arbitrary inputs and n≥3. Prior-art clearance for the graph-state theorem remains open; publication is not recommended until that review and an external proof review are complete.

### 1. Scope and notation

For a vector x, let x↓ be its entries sorted nonincreasingly and define Kₖ(x)=Σᵢ₌₁ᵏ xᵢ↓. We write x≺y when Kₖ(x)≤Kₖ(y) for every k below the common total dimension and the full sums agree. For positive semidefinite matrices this is applied to their eigenvalue vectors.

For d≥2, Dₚ is completely positive and trace preserving on the interval 0≤p≤pmax=d²/(d²−1). The one-site output from any pure state has eigenvalues

> αₚ = 1−p+p/d, βₚ = p/d (multiplicity d−1).

When p>1, βₚ≥αₚ, so “sorted one-site spectrum” means βₚ repeated d−1 times followed by αₚ. We use XᵡZᶻ Weyl operators with X|u⟩=|u+1 mod d⟩ and Z|u⟩=ωᵘ|u⟩, ω=e²πi/d.

The main result has two input classes:

1. all states on two d-dimensional sites, for the full physical p interval;
2. weighted graph states on n sites, for all n≥1, arbitrary symmetric zero-diagonal Γ over Z_d, and the full local physical interval (including site-dependent pᵢ).

It makes no assertion about arbitrary n-site inputs. In particular, the graph-state proof uses a common graph basis in which the noisy output is diagonal. Equal amplitudes alone do not establish that structure.

### 2. The two-use theorem

**Theorem 1 (two uses, full physical interval).** For every d≥2, every state ρ on Cᵈ⊗Cᵈ, and every 0≤p≤d²/(d²−1),

> λ↓((Dₚ⊗Dₚ)(ρ)) ≺ λ↓(Dₚ(|0⟩⟨0|) ⊗ Dₚ(|0⟩⟨0|)).

The right-hand side has spectrum αₚ², αₚβₚ (multiplicity 2(d−1)), and βₚ² (multiplicity (d−1)²), sorted as needed.

#### 2.1 The range 0≤p≤1

It is enough to prove the claim for a pure input P=|ψ⟩⟨ψ|, because the channel output of a mixed state is a convex combination of pure-input outputs and each Kₖ is convex. Take a Schmidt decomposition

> |ψ⟩ = Σᵢ √λᵢ |i i⟩, λᵢ≥0, Σᵢλᵢ=1.

Let P_A and P_B be the reduced states, A=P_A⊗I+I⊗P_B, u=(1−p)², c=p(1−p)/d, and β=p/d. Direct expansion gives the positive decomposition

> (Dₚ⊗Dₚ)(P) = uP + cA + β²I. (1)

For any k selected cells S in the d×d array, the sum of the corresponding eigenvalues λᵢ+λⱼ of A is

> Σ_(i,j)∈S (λᵢ+λⱼ) = Σᵣ (rᵣ+cᵣ)λᵣ,

where rᵣ and cᵣ count cells in row r and column r. Their union contains rᵣ+cᵣ−1₍(r,r)∈S₎ distinct cells, so rᵣ+cᵣ≤k+1. Maximizing over S and using Σλᵣ=1 proves Kₖ(A)≤k+1. Hence, by Ky Fan subadditivity applied to (1), for 1≤k≤2d−1,

> Kₖ((Dₚ⊗Dₚ)(P)) ≤ u + c(k+1)+β²k. (2)

For a product input P₀=|00⟩⟨00|, the eigenvalues of A₀ are 2 once, 1 with multiplicity 2(d−1), and 0 otherwise. Formula (1) then shows that the right side of (2) is exactly the product-output Kₖ. For the remaining sums, note from (1) that the output is at least β²I. The product reference has β² as its smallest eigenvalue, with multiplicity (d−1)². If k≥2d−1, then q=d²−k≤(d−1)² and the q smallest output eigenvalues sum to at least qβ², which is exactly the sum of the q smallest reference eigenvalues. Subtracting from the common trace proves Kₖ(output)≤Kₖ(reference). This includes p=0 (where β=0) and p=1 by direct substitution.

This positive-decomposition argument is an independent derivation of the already-known two-use result for 0≤p≤1. Fujiwara and Hashizumé established the two-use majorization relation as part of their depolarizing-channel capacity proof; Song et al. explicitly identify this parameter range and use as prior art.

#### 2.2 The range 1<p≤pmax

Put a=p−1, β=p/d, and t=a/β=d(p−1)/p. On the stated physical interval, 0<t≤1/d. For pure P define

> H = A−tP.

Expanding the channel gives

> (Dₚ⊗Dₚ)(P) = β²(I−tH). (3)

We prove the two operator bounds needed to compare H with the product-input operator H₀.

**Lemma 1.** H≥0.

**Proof.** In the Schmidt basis, A is diagonal with entries λᵢ+λⱼ, and |ψ⟩ lies in the range of A. On its support,

> ⟨ψ|A⁺|ψ⟩ = Σ_(i:λᵢ>0) λᵢ/(2λᵢ) = r/2 ≤ d/2,

where r is the Schmidt rank and A⁺ is the Moore–Penrose inverse. Weighted Cauchy–Schwarz therefore gives, for every v,

> |⟨ψ|v⟩|² ≤ ⟨ψ|A⁺|ψ⟩⟨v|A|v⟩ ≤ (d/2)⟨v|A|v⟩.

Since t≤1/d, ⟨v|H|v⟩=⟨v|A|v⟩−t|⟨ψ|v⟩|²≥(1/2)⟨v|A|v⟩≥0. Zero Schmidt coefficients are harmless because the argument is on range(A). ∎

**Lemma 2 (tensor-square reduction positivity on pure states).** For R(X)=Tr(X)I−X, (R⊗R)(P)≥0 for every bipartite pure state P.

**Proof.** Local-unitary covariance of R allows the same Schmidt basis. Then

> (R⊗R)(P)=I−A+P.

Every off-diagonal basis vector |ij⟩, i≠j, is an eigenvector with eigenvalue 1−λᵢ−λⱼ≥0. On the diagonal span {|ii⟩}, the matrix is diag(1−2λᵢ)+vvᵀ, with vᵢ=√λᵢ. If every λᵢ≤1/2, this is positive semidefinite immediately.

Otherwise λ₁>1/2 is unique. Set s=1−λ₁<1/2. For i>1 let f(x)=x/(1−2x); on nonnegative x,y with x+y<1/2,

> f(x+y)−f(x)−f(y)=4xy(1−x−y)/[(1−2x−2y)(1−2x)(1−2y)] ≥0.

Thus r₀=Σᵢ>1 λᵢ/(1−2λᵢ)≤f(s)=s/(1−2s). The lower-right block C=diag(1−2λᵢ)ᵢ>1+v₋v₋ᵀ is positive definite; the Sherman–Morrison identity gives v₋ᵀC⁻¹v₋=r₀/(1+r₀). Its scalar Schur complement is

> 1−λ₁−λ₁r₀/(1+r₀) = [s−(2λ₁−1)r₀]/(1+r₀) ≥0.

This proves the diagonal block is positive semidefinite and completes the proof. ∎

By Lemma 2,

> I+(1−t)P−H = I−A+P = (R⊗R)(P) ≥0,

so H≤I+(1−t)P. The comparison operator has eigenvalues 2−t once and 1 with multiplicity d²−1. Also Tr(H)=2d−t. Therefore

> Kₖ(H)≤k+1−t for 1≤k≤2d−1, and Kₖ(H)≤2d−t for k≥2d−1. (4)

For the product input, H₀=A₀−tP₀ has eigenvalues 2−t once, 1 with multiplicity 2(d−1), and 0 otherwise. Its leading sums equal the bounds in (4), including equality at k=2d−1. Thus H≺H₀. Since t>0, the map h↦1−th reverses the eigenvalue order: for every k,

> Kₖ(I−tH)=k−t[Tr(H)−K_(d²−k)(H)] ≥ k−t[Tr(H₀)−K_(d²−k)(H₀)] = Kₖ(I−tH₀).

The traces agree, so (3) proves the desired output majorization. The channel output is positive because p is in the completely-positive range. For mixed ρ, convexity of each Kₖ again extends the pure-input result. ∎

### 3. The graph-state theorem

For symmetric zero-diagonal Γ∈Z_d^{n×n}, define the graph state

> |G_Γ⟩ = d^(−n/2) Σ_(s∈Z_dⁿ) ω^[Σ_(i<j) Γᵢⱼ sᵢsⱼ] |s⟩,

and its graph basis |G_y⟩=Zʸ|G_Γ⟩, y∈Z_dⁿ. The basis is orthonormal because its overlaps reduce to the character sum d^(−n)Σ_sω^[(y−y′)·s].

**Theorem 2 (all weighted graph states, all n and physical p).** Let each site i undergo D_(pᵢ), where 0≤pᵢ≤d²/(d²−1). For every symmetric zero-diagonal Γ over Z_d, the output from |G_Γ⟩ has eigenvalue vector majorized by

> ⊗ᵢ (α_(pᵢ), β_(pᵢ), …, β_(pᵢ)),

where each local vector is sorted nonincreasingly before taking the tensor product. The same conclusion holds for every state locally unitary equivalent to |G_Γ⟩.

#### 3.1 Error-syndrome spectrum

The Weyl probabilities of Dₚ are q(0,0)=1−p+p/d² and q(x,z)=p/d² otherwise. Their sum is one and each is nonnegative exactly on the completely-positive interval. A Weyl error XˣZᶻ sends |G_Γ⟩, up to an irrelevant global phase, to |G_(z−Γx)⟩. This follows by shifting s to s−x in the graph-state amplitude; symmetry of Γ makes the linear phase −s·Γx. Thus the noisy state is diagonal in the graph basis, with spectrum the law of

> Y = Z−ΓX mod d,

where the local Weyl error pairs (Xᵢ,Zᵢ) are independent with law qᵢ.

Conditioned on X=x, the Zᵢ are independent. The conditional local vector μ_(i,xᵢ) is the normalized z-profile qᵢ(xᵢ,z); the conditional law of Yᵢ is a cyclic shift (permutation) of μ_(i,xᵢ). If P(Xᵢ=xᵢ)=0, omit that conditional term. This handles pᵢ=0 without conditioning on a null event.

#### 3.2 Coordinate-rearrangement lemma and proof

**Lemma 3 (aligned rearrangement).** Let μ_a be finite nonnegative vectors, let c_a≥0, and let π_a be coordinate permutations. Then

> Σ_a c_a π_a μ_a ≺ Σ_a c_a μ_a↓.

The right side is already nonincreasing coordinatewise. For each k, Ky Fan subadditivity gives Kₖ(Σc_aπ_aμ_a)≤Σc_aKₖ(μ_a); the latter equals Kₖ(Σc_aμ_a↓) because each sorted vector and their sum are nonincreasing. The full sums coincide.

Apply the lemma to each one-coordinate fiber of the output law. Before the i-th rearrangement, the vector is a nonnegative sum of product terms

> v(y)=Σ_x c_x Π_j v_(j,x)(y_j), c_x=Π_j P(Xⱼ=xⱼ),

where every v_(j,x) is a permutation of μ_(j,xⱼ). Fix y_except_i. The fiber over y_i is a nonnegative weighted sum of permutations of μ_(i,xᵢ); its weights include the fixed values of all other factors and so are nonnegative even when graph shifts couple the coordinates. Lemma 3 says this fiber is majorized by the aligned sum with each μ_(i,xᵢ)↓. Taking the direct sum over all fixed y_except_i preserves majorization. The replacement leaves the expression as a sum of product terms, so the same argument applies to the next coordinate. After all coordinates have been rearranged, independence of the Xᵢ factors the result as

> Πᵢ [Σ_(xᵢ) P(Xᵢ=xᵢ) μ_(i,xᵢ)↓]. (5)

It remains to compute the one-site average. For a homogeneous parameter p, let m=p/d² and w₀₀=1−p+p/d². The marginal mass P(X=0)=αₚ and P(X=x≠0)=βₚ. Given X=0, the z-vector has one entry proportional to w₀₀ and d−1 entries proportional to m; given X≠0 it is uniform. Sorting the X=0 vector and averaging over X gives the multiset with one entry αₚ and d−1 entries βₚ. In particular, for p>1 the order swaps and at p=pmax the zero-symbol probability in μ₀ may vanish, but (5) remains valid by omitting zero-probability terms and sorting the nonnegative vector. The same calculation applies independently at each heterogeneous site pᵢ. Thus (5) is exactly the product pure-output spectrum, proving the theorem. ∎

#### 3.3 Corollaries and boundaries

- **Local-unitary covariance:** Dₚ(U X U†)=U Dₚ(X)U†, so local-unitary changes of graph-state representative preserve output spectra.
- **Qubit stabilizer states:** every multiqubit stabilizer state is local-Clifford equivalent to a graph state; therefore the theorem covers the full qubit stabilizer-state class. For prime local dimension, the field-based stabilizer-to-graph equivalence of Hostens, Dehaene and De Moor gives the corresponding prime-dimensional corollary. This paper does not extend that claim to all composite d; the cited source explicitly warns that the composite-d case needs extra conditions.
- **Mixtures:** convex mixtures of states from the proven class still satisfy the same spectral majorization bound, since each Kₖ is convex and the reference spectrum is fixed.
- **Tensor products:** tensor products of independently proven graph-state instances satisfy the product-reference bound; equivalently they are disjoint-union graph instances (with their own local parameters).
- **No arbitrary flat-phase extension:** the proof requires a common graph basis that diagonalizes the Weyl-noise output. Random equal-amplitude phase states are not thereby covered. Their finite numerical probes below are not a proof.

### 4. Independent verification

#### 4.1 Preregistered exact enumeration

Before execution, `verification/preregistration.md` fixed all graph dimensions, parameter values, integer weights, case totals, and decision rules. The verifier enumerated every symmetric zero-diagonal adjacency in the preregistered sizes, every site-wise Weyl error string, and all leading sums using Python integers only. For p=m/b, each one-site Weyl probability has common denominator d²b; the identity numerator is w₀₀=d²b−(d²−1)m, and all other numerators equal m. The product reference has local integer weights w₀₀+(d−1)m at zero and dm at each nonzero label.

| Local dimension and sites | Graphs | Channel/graph cases | Partial sums | Violations |
|---|---:|---:|---:|---:|
| (2,4) | 64 | 384 | 6,144 | 0 |
| (3,3) | 27 | 162 | 4,374 | 0 |
| (4,3) | 64 | 384 | 24,576 | 0 |
| **Total** | **155** | **930** | **35,094** | **0** |

The minimum exact integer margin was 0 (13,006 of the inequalities were equalities). Raw case-by-case cumulative masses and margins are stored in `data/exact_graph_inequalities.csv`; the reproducible summary is `data/graph_enumeration_summary.json`. This finite check does not replace the arbitrary-n proof.

#### 4.2 Matrix and falsification checks

The independent small-matrix implementation built graph states, applied the Weyl mixture as density matrices, diagonalized the output, and compared the matrix spectrum to the exact syndrome-count spectrum for four selected cases. Maximum discrepancies ranged from 1.1×10⁻¹⁶ to 7.8×10⁻¹⁶. A distinct heterogeneous case (d=3,n=2,p=(0.2,1.1)) also passed the product-reference check. Separate probes checked H≥0, (R⊗R)(P)≥0, and I+(1−t)P−H≥0 on 144 rank-full and rank-deficient Schmidt vectors for d=2,3,4 and three p>1 values per vector.

For two sites, 96 seeded complex-Gaussian pure inputs across d=2,3,4 and p∈{0,1/4,1,pmax} passed every Ky Fan comparison; worst absolute trace error was below 5×10⁻¹⁶. The numerical tolerance was 10⁻¹⁰. Small negative eigenvalues of magnitude below 4×10⁻¹⁶ at p=0 are floating-point roundoff; analytic outputs and exact cases remain positive semidefinite.

As deliberate out-of-class probes, 48 random flat-phase states and 48 Haar-random pure three-qubit states over p∈{1/4,0.6,1,4/3} produced no violation (96 probes total). This does **not** prove the arbitrary-input n≥3 conjecture; it only records the finite probes. No numerical counterexample to the stated restricted theorems was found.

### 5. Prior art and novelty boundary

Song, Wang, Tomamichel and Fang formulate the all-n output-majorization conjecture over the same physical p interval. Their November 2026 v2 states that the 0≤p≤1, n=2 case was proved by Fujiwara and Hashizumé, and that a stronger spin-alignment conjecture counterexample does not refute the output-majorization conjecture because of an additional compatibility constraint. Accordingly, this paper explicitly credits the p≤1 two-use theorem and does not present it as new.

The proved extension here is the two-use p>1 portion, using H=A−tP and positivity of (R⊗R)(P), plus an arbitrary-n weighted-graph-state theorem over Z_d and the coordinatewise aligned-rearrangement proof. Tanizawa et al. previously studied graph-state depolarizing noise through stabilizer effects and fidelity estimation; this package credits that overlap and does not claim the graph-noise spectrum itself as new. The graph-basis error labeling and stabilizer/Weyl reductions are standard structure. The precise restricted majorization statement and rearrangement argument require further literature clearance before priority can be assigned.

| Gate | Status | Reason |
|---|---|---|
| Mathematical derivations in this paper | **PASS** | Both proofs are supplied in full; boundary and zero-probability cases are addressed. Independent referee review is still desirable. |
| Exact arithmetic enumeration | **PASS** | 930 cases; 35,094 inequalities; zero violations; integer receipts included. |
| Direct matrix / numerical checks | **PASS** | Selected syndrome spectra match density-matrix spectra; random two-use and heterogeneous checks pass at declared tolerance. |
| Generalization falsification probes | **PASS (bounded)** | No counterexample found in preregistered finite probes; no arbitrary-n conclusion follows. |
| Prior-art / novelty clearance | **HOLD** | Search is not an exhaustive citation-chain or database review; exact graph-majorization overlap remains to be checked. |
| Full output-majorization conjecture | **NOT CLAIMED** | Arbitrary inputs for n≥3 remain outside the proven classes. |

### 6. Limitations and publication recommendation

1. The paper resolves neither arbitrary entangled inputs for n≥3 nor the full Song–Wang–Tomamichel–Fang conjecture.
2. The graph theorem applies to graph-basis states and their local-unitary equivalents. It does not follow from flat amplitudes alone.
3. The p≤1, two-use case is prior work; only its independent presentation here is new to this package.
4. Numerical enumeration is finite and cannot establish the theorems. The analytic proofs carry that burden.
5. The two-use p>1 extension and graph-state majorization result should be checked against more of the primary citation network before a priority claim.
6. No claim is made about quantum computing speedup, communication advantage, or a physical law.

**Publication recommendation: HOLD for external review.** The mathematical package is suitable for a proof-focused review draft, not yet for a novelty claim or public preprint. Obtain an independent quantum-information proof review and complete the graph-state prior-art search before publication.

### 7. Reproduction and provenance

From the package root, run:

```powershell
python -m pip install -r requirements.txt
python scripts/run_verification.py
python -m unittest discover -s tests -v
python scripts/build_docs.py
```

The exact enumerator uses only the Python standard library. Matrix checks and document generation use NumPy, Matplotlib, python-docx, and ReportLab. `verification/verification_report.md` records the actual execution status. `SHA256SUMS.txt` covers every package file except itself and the ZIP; the ZIP hash is reported in the release receipt at the workspace level. No network, remote repository, or remote publication is required to reproduce the finite checks.

### References

1. Z. Song, X. Wang, M. Tomamichel, and K. Fang, “Approximate majorization and high-order capacity of quantum depolarizing channels,” arXiv:2609.37240v2 (13 Nov 2026), especially §1. https://arxiv.org/html/2609.37240v2
2. A. Fujiwara and T. Hashizumé, “Additivity of the capacity of depolarizing channels,” *Physics Letters A* 299(5–6), 469–475 (2002). DOI: 10.1016/S0375-9601(02)00735-1.
3. Z. Song and L. Chen, “A counterexample to the strong spin alignment conjecture,” arXiv:2603.25410 (2026). https://arxiv.org/abs/2603.25410
4. T. Tanizawa, Y. Takeuchi, S. Yamashika, R. Yoshii, and S. Tsuchiya, “Fidelity-estimation method for graph states with depolarizing noise,” *Physical Review Research* 5, 043260 (2023). DOI: 10.1103/PhysRevResearch.5.043260.
5. M. Van den Nest, J. Dehaene, and B. De Moor, “Graphical description of the action of local Clifford transformations on graph states,” *Physical Review A* 69, 022316 (2004). DOI: 10.1103/PhysRevA.69.022316; arXiv:quant-ph/0308151.
6. E. Hostens, J. Dehaene, and B. De Moor, “Stabilizer states and Clifford operations for systems of arbitrary dimensions and modular arithmetic,” *Physical Review A* 71, 042315 (2005). DOI: 10.1103/PhysRevA.71.042315; arXiv:quant-ph/0408190.
7. A. W. Marshall, I. Olkin, and B. C. Arnold, *Inequalities: Theory of Majorization and Its Applications*, 2nd ed., Springer, 2011. The coordinate-alignment lemma used here is also proved directly above.
