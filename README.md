# Classical phase Ward identities for the C19 action

This Lean project studies the **exact v40.5/V3.7 two-field action** with its directed area interaction and full-vector chi spring. It imports the published Noether and Goldstone formalizations at fixed commits. The new result is covariance of the **complete native Psi-chi force under independent global phase rotations**, specialized to the *same occupied rotating background* used in the Goldstone proof.

The key native theorem is `C19Ward.occupied_seed_full_force_zero_modes`. Both occupied phase curves have nonzero tangents, yet the complete rotating-frame force defect has zero derivative along each curve. `C19Ward.occupied_seed_relative_equilibrium` checks the force balance from the exact action; it is not an assumed equilibrium. `C19Ward.occupied_seed_ward_and_branches` records that these statements and the two previously proved finite-pitch gapless branches share the same seed.

This is a **classical finite-lattice result**. It does not derive a quantum Goldstone particle, prove that the occupied background is dynamically selected, or establish fixed-physical-scale continuum convergence. The finite-pitch branch theorem comes from `LeanGoldstoneDerivation`; phase symmetry and force covariance alone do not prove that spectral theorem.

## Reproduce

The project uses Lean 4.36.0 and exact dependency commits in `lakefile.toml` and `lake-manifest.json`.

```sh
lake exe cache get
python3 verify.py
```

The verification script builds the complete library and audits the principal theorem dependencies. For local C19Workspace builds, run its cache preflight first and pass `--packages=.lake/package-overrides.json` to `verify.py`.

See [DERIVATION.md](DERIVATION.md) for the stage map, assumptions, and red-team findings.
