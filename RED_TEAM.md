# Independent claim audit

## Mathematical result

- The force and action use the exact v40.5/V3.7 C19 two-field action. The new χ-phase force covariance includes the directed area interaction and the direct χ spring.
- The occupied seed is the same `seed` used by the Goldstone project. `occupied_seed_relative_equilibrium` derives its full native force balance from `homogeneous_forces` and `polarized_vector_force`; it is not an equilibrium hypothesis added to the final theorem.
- The matter and χ phase tangents are nonzero and have disjoint angular support on this seed. `two_gapless_branch_directions_distinct` proves the two existing finite-pitch branches have different limiting χ-to-matter angular ratios.
- The exact-history tangent theorems and finite-pitch branch theorem remain imported from the pinned Goldstone project. The final certificate combines them on the same seed and action; force covariance alone does not imply the branch theorem.

## Claim boundaries

- The derivative shown is the complete native force defect **along the phase orbit**. This is a directional zero-response statement; a general Frechet Hessian theorem is not proved.
- The occupied background is prepared. Its selection from generic initial data, nonlinear stability, and a quantum Goldstone particle are not proved.
- The gapless limit uses growing periodic native boxes. No fixed measured-scale continuum limit is claimed.
- Neither the native phase generator nor Noether charge is identified with electric charge.
- No physical unit conversion, measured coupling, or observer clock/ruler is inferred.

## Verification and release status

- The original complete owner library and compiled axiom audit passed under the historical Lean 4.36.0 environment at 32fd24f03a6d7f28519200edf4e77b717ceea8fa. The aligned Lean 4.37.0 exact signed source fe1d43e2005c407f2e54014bd55f69c2c051907f passed the [hosted proof and compiled owner audit](https://github.com/gpartin/LeanWardIdentityDerivation/actions/runs/52988856483) with WARD_IDENTITY_AUDIT_PASS. The audited final certificate depends only on Lean's standard `propext`, `Classical.choice`, and `Quot.sound` axioms.
- Search of the owner Lean sources finds no `sorry`, `admit`, `axiom`, or `unsafe` declarations. The owner modules produce no Lean warnings; inherited Noether modules emit pre-existing unused-variable warnings.
- The owner library contains 669 Lean source lines, below the stated 1,000-line standalone LeanPool project gate. A reviewed addition to the existing Goldstone project could meet the aggregate threshold; that port has not been attempted.
- The compatibility release preserves the Lean proof statements while aligning the dependency closure. The [published preprint](https://doi.org/10.5281/zenodo.25838761) reports this precise owner result. No LeanPool submission, acceptance, or peer review is claimed.
