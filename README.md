# Classical phase Ward identities for the C19 action

This Lean project studies the **exact v40.5/V3.7 two-field action** with its directed area interaction and full-vector chi spring. It imports the published Noether and Goldstone formalizations at fixed commits. The new result is covariance of the **complete native Psi-chi force under independent global phase rotations**, specialized to the *same occupied rotating background* used in the Goldstone proof.

The key native theorem is `C19Ward.occupied_seed_full_force_zero_modes`. Both occupied phase curves have nonzero tangents, yet the complete rotating-frame force defect has zero derivative along each curve. `C19Ward.occupied_seed_relative_equilibrium` checks the force balance from the exact action; it is not an assumed equilibrium. `C19Ward.two_gapless_branch_directions_distinct` shows that the two previously proved gapless branches approach different field-phase mixtures. `C19Ward.occupied_classical_ward_goldstone_certificate` gathers the compatible force, exact-history, and branch statements on the same seed.

This is a **classical finite-lattice result**. It does not derive a quantum Goldstone particle, prove that the occupied background is dynamically selected, establish fixed-physical-scale continuum convergence, or formalize a full Frechet Hessian identity. The finite-pitch branch theorem comes from `LeanGoldstoneDerivation`; phase symmetry and force covariance alone do not prove that spectral theorem.

The local research extension proves the exact two-phase rotation group law,
zero complete force defect along arbitrary paths on the two-phase equilibrium
orbit, and finite-phase independence on the occupied seed. Both phases can be
recovered separately from its nonzero matter and χ coordinates. This extends
the released infinitesimal statement without changing the action or the
published preprint's claims. It also proves that the complete action is
constant along the same two-angle paths for arbitrary native states and
velocities, using the pinned Noether action theorem.

## Reproduce

The verified release uses Lean 4.37.0 and exact dependency commits in `lakefile.toml` and `lake-manifest.json`.

```sh
lake exe cache get
python3 verify.py
```

The verification script builds the complete library and audits the principal theorem dependencies. For local C19Workspace builds, use its registered shared-version research preflight and reviewed shared package overrides. Do not fetch a separate Mathlib cache or install a separate toolchain. The fresh checkout command above is for independent hosted or standalone reproduction.

See [DERIVATION.md](DERIVATION.md) for the stage map, assumptions, and red-team findings.

## Research preprint

- [Published v1.0](https://doi.org/10.5281/zenodo.25838761) and [concept DOI](https://doi.org/10.5281/zenodo.25838760).
- [Manuscript archive](paper/README.md); [exact verified proof](https://github.com/gpartin/LeanWardIdentityDerivation/tree/fe1d43e2005c407f2e54014bd55f69c2c051907f) and [successful Lean 4.37.0 owner audit](https://github.com/gpartin/LeanWardIdentityDerivation/actions/runs/52988856483).
- Owner-verified classical result, not LeanPool acceptance, peer review, or experimental confirmation.
