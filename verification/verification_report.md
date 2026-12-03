# Verification report

**Run date:** 2026-12-03  
**Protocol:** `preregistration.md` (frozen before execution)  
**Runtime:** Python 3.12.10, NumPy 2.5.4, Windows 11 x64

## Gate results

| Validation gate | Result | Evidence |
|---|---|---|
| Two-use analytic derivation, 0≤p≤1 | **PASS** | Positive channel expansion, weighted-grid Ky Fan estimate, and bottom-spectrum bound in §2.1 of `whitepaper.md`; credits Fujiwara–Hashizumé prior theorem. |
| Two-use analytic derivation, 1<p≤pmax | **PASS** | Cauchy–Schwarz lower bound H≥0; direct Schur-complement proof of (R⊗R)(P)≥0; affine reversal in §2.2. |
| Graph-state analytic derivation | **PASS** | Weyl-syndrome identity, fiber rearrangement, direct-sum majorization, and independent-site factorization in §3. |
| Exhaustive integer enumeration | **PASS** | 930 cases, 35,094 inequalities, 0 violations, 13,006 equalities; min integer margin 0. Raw receipts: `data/exact_graph_inequalities.csv`. |
| Direct graph density matrices | **PASS** | Four selected cases; syndrome/matrix spectral maximum discrepancy ≤7.8×10⁻¹⁶; heterogeneous p case also passes. |
| Random two-site pure inputs | **PASS** | 96 seeded trials; all Ky Fan margins ≥−7.7×10⁻¹⁶; trace errors ≤4.5×10⁻¹⁶. |
| p>1 operator inequalities | **PASS** | 144 Schmidt-spectrum checks, including rank-deficient cases, for H, the tensor-square reduction image, and the Loewner upper gap. |
| Out-of-class probes | **PASS, bounded** | 48 random flat-phase and 48 Haar three-qubit probes (96 total); no violations. This does not extend the theorem. |
| Prior-art clearance | **HOLD** | The known p≤1 two-use theorem is credited. Exact graph-state majorization priority needs broader citation-chain searching and expert review. |
| Full conjecture for arbitrary n-site states | **Not claimed** | The graph-state proof has a common graph-basis eigenstructure; it does not cover arbitrary inputs. |

## Commands executed

```powershell
python scripts/run_verification.py
python -m unittest discover -s tests -v
python scripts/build_docs.py
```

## Material limitations / remaining review

- The proofs have not been mechanically formalized. This report does not label them machine-checked.
- The paper's graph-state novelty boundary remains **HOLD**. A targeted source search found earlier graph-state depolarizing-noise and stabilizer-spectrum work, but the exact majorization assertion has not been cleared through a complete citation graph.
- Floating-point checks use tolerance 10⁻¹⁰ and are corroborative only. The finite exact enumeration uses integer arithmetic but only the preregistered dimensions.
- No full arbitrary-input, n≥3 result is claimed. No computational or communication speedup is claimed.

The publication recommendation is **HOLD for human review**, specifically an external proof review and a completed graph-state prior-art search.
