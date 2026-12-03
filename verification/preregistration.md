# Preregistered verification plan

**Frozen before execution:** 2026-12-03 (America/New_York)

## Primary falsification targets

1. For two uses of the d-dimensional depolarizing channel, every pure-input output spectrum over the complete completely-positive range 0 ≤ p ≤ d²/(d²−1) is majorized by the product-input output spectrum. Mixed inputs follow only if the pure-input claim is established and the Ky Fan characterization is applied to convex mixtures.
2. For every weighted graph state over Z_d with symmetric zero-diagonal adjacency, the output spectrum under independent local depolarizing channels is majorized by the product of the sorted one-site pure-output spectra. The graph-basis error-syndrome distribution is the object compared.
3. The integer enumeration has no violations in the specified exhaustive finite family. Any negative integer margin is a falsification receipt and stops the claimed PASS for the corresponding theorem or implementation.

## Fixed finite enumeration

- Dimension/site pairs: (d,n) = (2,4), (3,3), (4,3).
- Enumerate every symmetric zero-diagonal adjacency by its independent upper-triangle entries in Z_d: counts 64, 27, and 64.
- Parameter grid: p ∈ {0, 1/4, 1/2, 3/4, 1, d²/(d²−1)}.
- Exact common-denominator Weyl weights for p=m/b: identity numerator w₀₀=d²b−(d²−1)m, every other Weyl numerator m, total d²b.
- For each graph/channel pair, enumerate all n-site Weyl error strings; map errors to Y=Z−ΓX modulo d; accumulate integer masses.
- Compare all k=1,…,dⁿ decreasing partial sums against the product target with one-site integer weights w₀₀+(d−1)m at zero and dm at each nonzero symbol.
- Required totals: 930 graph/channel cases and 35,094 partial-sum inequalities; expected zero violations. The totals are preregistered, not inferred from the run.

## Independent numerical checks

- Direct density-matrix diagonalization for selected graph states at interior and endpoint channel parameters, compared against the syndrome-count spectrum.
- Seeded random pure two-site inputs for d=2,3,4 at p=0, 1/4, 1, and pmax, checking positivity, trace, and every Ky Fan inequality against the product reference.
- Probe nonlinear flat-phase inputs outside the graph-state class. These are falsification probes only; passing them will not be promoted to a theorem.

## Decision rules

- **PASS:** proof derivation is complete and internally checked; exact enumeration reports all preregistered cases/inequalities with no violations; independent numerical checks agree within declared floating-point tolerances.
- **HOLD:** prior-art clearance, external proof review, or a proposed extension remains incomplete. HOLD is not evidence against the proved restricted statements.
- **FAIL:** a counterexample or proof gap invalidates a claimed statement, or a reproducibility check fails and remains unresolved.
- No code, tolerance, parameter grid, or case count is changed after observing the primary enumeration. Any later change must be recorded as a new versioned protocol.
