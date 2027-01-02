# Classical phase Ward identities for the C19 action

This Lean project studies the **exact v40.5/V3.7 two-field action** with its directed area interaction and full-vector chi spring. It imports the published Noether and Goldstone formalizations at fixed commits. The principal result is covariance of the **complete native Psi-chi force under independent global unit phase rotations** on arbitrary native vector layers, with no equilibrium or spectral hypothesis. Its occupied-seed applications specialize this identity to the *same occupied rotating background* used in the Goldstone proof.

The occupied-seed theorem is `C19Ward.occupied_seed_full_force_zero_modes`. Both occupied phase curves have nonzero tangents, yet the complete rotating-frame force defect has zero derivative along each curve. `C19Ward.occupied_seed_relative_equilibrium` checks the force balance from the exact action; it is not an assumed equilibrium. `C19Ward.two_gapless_branch_directions_distinct` shows that the two previously proved gapless branches approach different field-phase mixtures. `C19Ward.occupied_classical_ward_goldstone_certificate` gathers the compatible force, exact-history, and branch statements on the same seed.

This is a **classical finite-lattice result**. It does not derive a quantum Goldstone particle, prove that the occupied background is dynamically selected, establish fixed-physical-scale continuum convergence, or formalize a full Frechet Hessian identity. The finite-pitch branch theorem comes from `LeanGoldstoneDerivation`; phase symmetry and force covariance alone do not prove that spectral theorem.

The local research extension proves the exact two-phase rotation group law,
zero complete force defect along arbitrary paths on the two-phase equilibrium
orbit, and finite-phase independence on the occupied seed. Both phases can be
recovered separately from its nonzero matter and χ coordinates. This extends
the released infinitesimal statement without changing the action or the
published preprint's claims. It also proves that the complete action is
constant along the same two-angle paths for arbitrary native states and
velocities, using the pinned Noether action theorem.

## LeanPool acceptance and reuse

The accepted [LeanPool PR #1823](https://github.com/LeanPool/lean-pool/pull/1823)
merged on January 1, 2027, and registers the main result [`C19Ward.full_force_two_phase_ward`](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19WardIdentity/TwoPhaseWard.lean)
in its [project card](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-ward-identity.yaml) and exercises that theorem in its challenge/submission pair.
For every native lattice and vector layer, two complex phase factors with
unit norm-squared rotate the full native force in exactly the same way as
the original fields. The new substrate (chi) force argument checks local
and transported responses, extending the existing native matter-phase
force covariance. No occupied equilibrium is required by this force theorem.

The action-angle invariance `C19Ward.action_angle_invariant` and the first
two-angle Ward identities `C19Ward.action_two_angle_first_ward` are supporting
consequences of the existing pooled Noether theorem
[`LeanNoether.substrateC19Lagrangian_phase_invariant`](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GlobalPhaseNoether).
They are not claimed as independent new action symmetry results.
The separately imported Goldstone spectral theorem still supplies the
finite-pitch branches; force covariance does not establish them on its own.

The accepted project is pinned to merge `e17b20495593b6877267a3fdd9856c17959b4e30`
from final reviewed head `895b9e2340e015bb8d4fcd530e8a45a0c504b0c8`, derived
from unchanged owner proof source `f49a071383f3e1624d65a6c0f62f0aa3fb6af53b`.
The reviewer scope repair and subsequent direct theorem wrapper changed no
production proof modules. This is a classical global phase-force identity,
not a quantum Ward–Takahashi identity, physical electron, local gauge field,
or claim of experimental validation. The earlier published preprint's
immutable proof snapshot and claims remain unchanged.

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

[Support independent mathematical research](https://emergentphysicslab.com/sponsor)
