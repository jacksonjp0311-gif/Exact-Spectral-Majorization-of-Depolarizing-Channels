# Prior-art review and novelty boundary

**Search snapshot:** 2026-12-03. This is a targeted first-pass review, not a complete clearance search.

## Source-by-source findings

| Source | Verified overlap | Boundary for this package |
|---|---|---|
| Song, Wang, Tomamichel & Fang, arXiv:2609.37240v2 | Their §1 formulates the full output-majorization conjecture for 0≤p≤d²/(d²−1). The same section states that n=2 and 0≤p≤1 was already proved by Fujiwara–Hashizumé. It explains that a counterexample to the stronger spin-alignment conjecture does not automatically refute the depolarizing-output conjecture. | The current work credits the p≤1 two-use case, makes no arbitrary-n claim, and treats its n=2 p>1 proof and graph-state theorem as candidates requiring priority review. |
| Fujiwara & Hashizumé (2002), DOI 10.1016/S0375-9601(02)00735-1 | The publisher record says their tensor product of two depolarizing channels is treated through a majorization relation among output eigenvalues. Song et al. explicitly identify this as the p≤1, n=2 proof. | The present proof of p≤1 is a self-contained derivation, not a novelty claim. The original article text was not fully available in the browser snapshot; citation cross-check relies on its publisher metadata and Song et al.'s explicit attribution. |
| Song & Chen, arXiv:2603.25410 | Gives a three-qubit counterexample to the strong spin-alignment conjecture based on pairwise states not jointly compatible with one global state. Song et al. state this does not refute output majorization because that conjecture includes the compatibility constraint. | The package does not invoke the strong conjecture as proof and does not use its counterexample as a counterexample to Theorem 1 or 2. |
| Tanizawa et al., Phys. Rev. Research 5, 043260 (2023), DOI 10.1103/PhysRevResearch.5.043260 | Studies graph states under depolarizing noise by analyzing effects on stabilizer operators, with the goal of fidelity estimation. | It is direct prior art on graph-state depolarizing noise and must be credited. The inspected abstract/sections address fidelity/stabilizer calculations; they do not establish the exact majorization result proved here. Full citation and reference-chain review remains pending. |
| Van den Nest, Dehaene & De Moor, arXiv:quant-ph/0308151 / PRA 69, 022316 (2004) | The paper proves every multiqubit stabilizer state is equivalent to a graph state under local Clifford operations (Theorem 1, §III). | Because Dₚ is unitary covariant, this justifies the qubit stabilizer-state corollary. |
| Hostens, Dehaene & De Moor, arXiv:quant-ph/0408190 / PRA 71, 042315 (2005) | Their abstract covers arbitrary-dimension stabilizer/Clifford modular arithmetic; the text states the graph-state equivalence for a field configuration space and warns that composite-d stabilizer states need additional conditions. | The paper claims the stabilizer extension only for prime d (field Z_d). It does not claim all composite local dimensions. |

## Search performed

Queries targeted exact phrases and combinations of “output majorization,” “graph state,” “depolarizing channel,” “spectrum,” “Weyl,” and “syndrome,” plus direct inspection of the cited primary arXiv/APS records. The current version of the canonical article was checked as arXiv v2 (13 November 2026). The APS record for the graph-state fidelity paper reports publication on 19 December 2023.

## Clearance decision

**HOLD.** The known two-use p≤1 result is clearly prior. The candidate contributions are (i) the two-use extension across 1<p≤pmax and (ii) the arbitrary-n graph-state output-majorization theorem with the coordinatewise rearrangement lemma. The targeted search did not uncover an exact match for those statements, but a search-engine absence is not proof of novelty. Before publication, search citing papers and preprints comprehensively, inspect the full Fujiwara–Hashizumé article and the graph-state/stabilizer-noise literature, and obtain an independent specialist review.
