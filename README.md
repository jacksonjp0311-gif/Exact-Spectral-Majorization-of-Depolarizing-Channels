> **Public research preprint (v1.0.0):** mathematical derivations and finite checks are available for independent review. Specialist proof review and worldwide priority clearance remain pending. This does not solve the unrestricted conjecture.

# Exact Spectral Majorization of Depolarizing Channels

**Two-Site and Graph-State Input Classes**  
James Paul Jackson · v1.0.0 · Local research package

> Two exact slices of a broader open question: all inputs for two channel uses, and graph-state inputs for any number of sites.

![Graph-state Weyl errors map to graph-basis syndrome labels.](media/graph-syndrome-banner.png)

## What is proved

For the d-dimensional depolarizing channel

> Dₚ(X)=(1−p)X+(p/d)Tr(X)I, 0≤p≤d²/(d²−1),

the paper proves:

1. **Two uses:** every input state on Cᵈ⊗Cᵈ has output spectrum majorized by the output from a pure product input over the full physical p range. The 0≤p≤1 theorem was previously proved by Fujiwara and Hashizumé and is explicitly credited. This package gives a self-contained proof and derives the p>1 extension.
2. **Graph states:** for every n and every symmetric zero-diagonal weighted adjacency Γ over Z_d, the noisy graph-state output spectrum is majorized by the product of the one-site pure-output spectra. The proof uses the exact syndrome law Y=Z−ΓX and a coordinatewise aligned-rearrangement lemma. It also covers site-dependent local parameters pᵢ.

The paper does **not** prove the conjecture for arbitrary n-site inputs. It does not infer an arbitrary flat-phase theorem from equal amplitudes.

## Independent checks

- Exact integer enumeration: **930 graph/channel cases**, **35,094 cumulative inequalities**, **zero violations**, across (d,n)=(2,4),(3,3),(4,3).
- Direct matrix/syndrome comparisons: 4 graph cases; maximum spectral discrepancy <8×10⁻¹⁶.
- Reduction-map / p>1 operator probes: 144 Schmidt-spectrum checks, including rank-deficient vectors.
- Random two-site matrix checks: 96 seeded pure inputs across d=2,3,4 and p=0,1/4,1,pmax.
- Heterogeneous graph check: d=3, n=2, p=(0.2,1.1).
- Out-of-class flat-phase and Haar probes: no counterexample found in 96+96 finite trials; these probes are not proofs.

Numerical checks corroborate the derivations; the proof is analytic. See `verification/verification_report.md` and the raw data under `data/`.

## Directory

```text
README.md                         This overview and reproduction guide
whitepaper.md                     Full paper and derivations
whitepaper.pdf / whitepaper.docx  Publication-style reading copies
references.bib                    Bibliographic records
src/majorization_audit/            Exact and numerical implementations
scripts/run_verification.py        Recreates data and validation summary
scripts/build_docs.py               Rebuilds PDF and DOCX from the source
tests/test_audit.py                 Unit and full finite-enumeration tests
verification/preregistration.md     Frozen parameter grid and pass rules
verification/verification_report.md Status, results, gaps, and review gates
data/exact_graph_inequalities.csv  Raw integer receipts, one row per inequality
data/*_checks.json                 Direct matrix and falsification receipts
media/graph-syndrome-banner.png    Original vector diagram for this package
SHA256SUMS.txt                     Package integrity manifest
```

## Reproduce

Python 3.12 is the verified runtime. From this folder:

```powershell
python -m pip install -r requirements.txt
python scripts/run_verification.py
python -m unittest discover -s tests -v
python scripts/build_docs.py
```

The exact enumeration uses Python integers and the standard library. NumPy is used for direct matrix checks. Matplotlib, python-docx, and ReportLab are used only to build the banner and document formats.

## Research status

| Gate | Status |
|---|---|
| Mathematical derivations (restricted theorems) | **PASS** |
| Exact finite arithmetic enumeration | **PASS** |
| Independent small-matrix checks | **PASS** |
| Generalization probes | **PASS, bounded only** |
| Prior-art and novelty clearance | **HOLD** |
| Full arbitrary-input conjecture | **Not claimed** |

**Publication recommendation: HOLD for external proof review and complete prior-art clearance.** The 0≤p≤1 two-use case is known. The p>1 two-use derivation and exact arbitrary-n graph-state theorem are the candidate contributions, subject to citation-chain review. No claim is made about quantum-computing speedup, a communication advantage, or a new physical law.

## Provenance

The preregistration was frozen before the exhaustive run. No remote repository was created or changed, and this package is a local review copy. The external article links and complete reference list are in `whitepaper.md` and `references.bib`.
